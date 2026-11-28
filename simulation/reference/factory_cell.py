"""Deterministic, engine-neutral reference model for the industrial factory-cell slice.

The reference kernel defines reproducible state transitions for transport, processing,
power use, quality inspection, throughput, work-in-progress and downtime.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from typing import Deque, Iterable


@dataclass(frozen=True)
class Workpiece:
    item_id: str
    quality_score: int = 100
    material: str = "prototype_polymer"

    def __post_init__(self) -> None:
        if not self.item_id:
            raise ValueError("item_id must be non-empty")
        if not 0 <= self.quality_score <= 100:
            raise ValueError("quality_score must be between 0 and 100")


@dataclass(frozen=True)
class FactoryConfig:
    transport_capacity_per_tick: int = 2
    transport_buffer_capacity: int = 4
    processing_ticks: int = 2
    transport_energy_per_item: int = 1
    processing_energy_per_tick: int = 2
    quality_threshold: int = 80

    def __post_init__(self) -> None:
        if self.transport_capacity_per_tick < 1:
            raise ValueError("transport_capacity_per_tick must be positive")
        if self.transport_buffer_capacity < 1:
            raise ValueError("transport_buffer_capacity must be positive")
        if self.processing_ticks < 1:
            raise ValueError("processing_ticks must be positive")
        if self.transport_energy_per_item < 0:
            raise ValueError("transport_energy_per_item must be non-negative")
        if self.processing_energy_per_tick < 0:
            raise ValueError("processing_energy_per_tick must be non-negative")
        if not 0 <= self.quality_threshold <= 100:
            raise ValueError("quality_threshold must be between 0 and 100")


@dataclass
class FactoryCell:
    config: FactoryConfig = field(default_factory=FactoryConfig)
    tick: int = 0
    input_queue: Deque[Workpiece] = field(default_factory=deque)
    transport_queue: Deque[Workpiece] = field(default_factory=deque)
    processor_item: Workpiece | None = None
    processor_ticks_remaining: int = 0
    passed_items: list[Workpiece] = field(default_factory=list)
    rejected_items: list[Workpiece] = field(default_factory=list)
    total_input: int = 0
    total_processed: int = 0
    energy_consumed: int = 0
    downtime_ticks: int = 0
    power_starved: bool = False

    def load(self, items: Iterable[Workpiece]) -> None:
        incoming = list(items)
        known = {
            item.item_id
            for item in (
                list(self.input_queue)
                + list(self.transport_queue)
                + self.passed_items
                + self.rejected_items
                + ([self.processor_item] if self.processor_item else [])
            )
        }
        ids = [item.item_id for item in incoming]
        if len(ids) != len(set(ids)) or known.intersection(ids):
            raise ValueError("workpiece IDs must be unique within the factory cell")
        self.input_queue.extend(incoming)
        self.total_input += len(incoming)

    def step(self, power_units: int) -> dict:
        if power_units < 0:
            raise ValueError("power_units must be non-negative")

        remaining_power = power_units
        self.power_starved = False
        moved = 0
        processed_this_tick = 0

        while (
            self.input_queue
            and len(self.transport_queue) < self.config.transport_buffer_capacity
            and moved < self.config.transport_capacity_per_tick
        ):
            cost = self.config.transport_energy_per_item
            if cost > remaining_power:
                break
            self.transport_queue.append(self.input_queue.popleft())
            remaining_power -= cost
            self.energy_consumed += cost
            moved += 1

        if self.processor_item is None and self.transport_queue:
            self.processor_item = self.transport_queue.popleft()
            self.processor_ticks_remaining = self.config.processing_ticks

        if self.processor_item is not None:
            cost = self.config.processing_energy_per_tick
            if cost <= remaining_power:
                remaining_power -= cost
                self.energy_consumed += cost
                self.processor_ticks_remaining -= 1
                if self.processor_ticks_remaining == 0:
                    item = self.processor_item
                    if item.quality_score >= self.config.quality_threshold:
                        self.passed_items.append(item)
                    else:
                        self.rejected_items.append(item)
                    self.total_processed += 1
                    processed_this_tick = 1
                    self.processor_item = None
            else:
                self.power_starved = True
                self.downtime_ticks += 1
        elif self.work_in_progress > 0 and moved == 0:
            self.power_starved = True
            self.downtime_ticks += 1

        self.tick += 1
        return {
            "tick": self.tick,
            "transported": moved,
            "processed": processed_this_tick,
            "power_remaining": remaining_power,
            "metrics": self.metrics(),
            "sensors": self.sensors(power_available=remaining_power > 0),
        }

    @property
    def work_in_progress(self) -> int:
        return (
            len(self.input_queue)
            + len(self.transport_queue)
            + (1 if self.processor_item is not None else 0)
        )

    def bottleneck(self) -> str:
        if self.power_starved:
            return "power"
        if self.processor_item is not None or self.transport_queue:
            return "processing"
        if self.input_queue:
            if len(self.transport_queue) >= self.config.transport_buffer_capacity:
                return "transport_buffer"
            return "transport"
        return "none"

    def metrics(self) -> dict:
        return {
            "tick": self.tick,
            "input_total": self.total_input,
            "processed_total": self.total_processed,
            "output_total": len(self.passed_items),
            "rejected_total": len(self.rejected_items),
            "work_in_progress": self.work_in_progress,
            "energy_consumed": self.energy_consumed,
            "downtime_ticks": self.downtime_ticks,
            "power_starved": self.power_starved,
            "throughput_per_tick": (
                len(self.passed_items) / self.tick if self.tick else 0.0
            ),
            "yield_ratio": (
                len(self.passed_items) / self.total_processed
                if self.total_processed
                else 1.0
            ),
            "bottleneck": self.bottleneck(),
        }

    def sensors(self, power_available: bool) -> dict:
        return {
            "input_backlog": len(self.input_queue),
            "transport_backlog": len(self.transport_queue),
            "processor_busy": self.processor_item is not None,
            "power_available": power_available,
            "quality_yield": self.metrics()["yield_ratio"],
        }

    def snapshot(self) -> dict:
        return {
            "tick": self.tick,
            "input_queue": [item.item_id for item in self.input_queue],
            "transport_queue": [item.item_id for item in self.transport_queue],
            "processor_item": (
                self.processor_item.item_id if self.processor_item else None
            ),
            "processor_ticks_remaining": self.processor_ticks_remaining,
            "power_starved": self.power_starved,
            "passed_items": [item.item_id for item in self.passed_items],
            "rejected_items": [item.item_id for item in self.rejected_items],
            "metrics": self.metrics(),
        }
