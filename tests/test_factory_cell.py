import unittest

from simulation.reference.factory_cell import FactoryCell, FactoryConfig, Workpiece


class FactoryCellTests(unittest.TestCase):
    def make_items(self, count: int):
        return [Workpiece(f"part-{index}") for index in range(count)]

    def test_transport_respects_capacity_and_buffer(self):
        cell = FactoryCell(FactoryConfig(
            transport_capacity_per_tick=3,
            transport_buffer_capacity=2,
            processing_ticks=4,
        ))
        cell.load(self.make_items(5))
        result = cell.step(power_units=10)
        self.assertEqual(result["transported"], 2)
        self.assertEqual(len(cell.transport_queue), 1)
        self.assertEqual(len(cell.input_queue), 3)
        self.assertEqual(cell.work_in_progress, 5)

    def test_processing_and_yield_metrics(self):
        cell = FactoryCell(FactoryConfig(
            transport_capacity_per_tick=2,
            transport_buffer_capacity=3,
            processing_ticks=1,
            quality_threshold=80,
        ))
        cell.load([
            Workpiece("good", quality_score=95),
            Workpiece("reject", quality_score=40),
        ])
        cell.step(power_units=10)
        cell.step(power_units=10)
        metrics = cell.metrics()
        self.assertEqual(metrics["processed_total"], 2)
        self.assertEqual(metrics["output_total"], 1)
        self.assertEqual(metrics["rejected_total"], 1)
        self.assertEqual(metrics["yield_ratio"], 0.5)

    def test_power_shortage_records_downtime(self):
        cell = FactoryCell()
        cell.load([Workpiece("part-a")])
        result = cell.step(power_units=0)
        self.assertEqual(result["transported"], 0)
        self.assertEqual(cell.metrics()["downtime_ticks"], 1)
        self.assertEqual(cell.work_in_progress, 1)
        self.assertEqual(cell.metrics()["bottleneck"], "power")

    def test_replay_is_deterministic(self):
        config = FactoryConfig(transport_capacity_per_tick=2, processing_ticks=2)
        actions = [12, 12, 12, 12, 12, 12]
        snapshots = []
        for _ in range(2):
            cell = FactoryCell(config)
            cell.load(self.make_items(4))
            for power in actions:
                cell.step(power)
            snapshots.append(cell.snapshot())
        self.assertEqual(snapshots[0], snapshots[1])

    def test_duplicate_item_ids_are_rejected(self):
        cell = FactoryCell()
        with self.assertRaises(ValueError):
            cell.load([Workpiece("same"), Workpiece("same")])

    def test_negative_power_is_rejected(self):
        cell = FactoryCell()
        with self.assertRaises(ValueError):
            cell.step(power_units=-1)


if __name__ == "__main__":
    unittest.main()
