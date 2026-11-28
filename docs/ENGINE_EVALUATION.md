# Engine Evaluation

## Provisional lead

Godot 4.7.2 leads the first prototype because its Compatibility renderer targets older Android and web devices, with Mobile and Forward+ paths for higher tiers. The final selection remains gated by physical-device benchmarks. See [ENGINE_DECISION.md](ENGINE_DECISION.md).

## Candidates

- Godot
- Unity
- Unreal Engine
- Browser-first runtime

## Evaluation criteria

| Criterion | Evidence to collect |
|---|---|
| Target platforms | Android, desktop, browser, distribution path; low-tier device coverage |
| Molecular rendering | Atom/bond count, instancing, shaders, large assemblies, camera interaction |
| Structure import | mmCIF/PDB parsing, biological assemblies, chain/residue metadata |
| Simulation | Deterministic updates, event scheduling, numerical stability, replay |
| Content tooling | Data-driven scenarios, localization, modding, asset pipeline |
| Accessibility | Input flexibility, captions, UI scaling, reduced motion |
| Build and QA | Headless tests, CI, export reliability, reproducible artifacts |
| Performance | p50/p95 frame time, memory, startup time, thermal behavior, device coverage and renderer fallback |
| Licensing | Runtime distribution, editor seats, asset and plugin terms |
| Team workflow | Language fit, debugging, documentation, specialist availability |

## Prototype method

Build the same small membrane scene and compact factory cell in the top two candidates. Load one source-linked protein structure, animate one conformational cycle, expose three simulation parameters, and replay a deterministic scenario. Build a factory cell with buffers, transport, processing, power and inspection; measure throughput, bottlenecks and deterministic replay. Benchmark Compatibility and Mobile renderer paths on representative low-tier Android devices. Record results in a decision record before selecting the production engine.
