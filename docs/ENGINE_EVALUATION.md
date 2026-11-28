# Engine Evaluation

## Candidates

- Godot
- Unity
- Unreal Engine
- Browser-first runtime

## Evaluation criteria

| Criterion | Evidence to collect |
|---|---|
| Target platforms | Android, desktop, browser, distribution path |
| Molecular rendering | Atom/bond count, instancing, shaders, large assemblies, camera interaction |
| Structure import | mmCIF/PDB parsing, biological assemblies, chain/residue metadata |
| Simulation | Deterministic updates, event scheduling, numerical stability, replay |
| Content tooling | Data-driven scenarios, localization, modding, asset pipeline |
| Accessibility | Input flexibility, captions, UI scaling, reduced motion |
| Build and QA | Headless tests, CI, export reliability, reproducible artifacts |
| Performance | Frame time, memory, startup time, device coverage |
| Licensing | Runtime distribution, editor seats, asset and plugin terms |
| Team workflow | Language fit, debugging, documentation, specialist availability |

## Prototype method

Build the same small membrane scene in the top two candidates. Load one source-linked protein structure, animate one conformational cycle, expose three simulation parameters, and replay a deterministic scenario. Record results in a decision record before selecting the production engine.
