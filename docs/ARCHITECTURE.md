# Architecture

## System boundaries

### A — Game product repository

Owns the playable product: shared player profile integration, biological and industrial simulation runtime, game-specific content, creator tools, assets, builds, tests and releases.

### B — Termux MonoRepo control plane

Owns the stable project identity, project-scope profile, developer lanes, specialist contexts, tool profiles, CI, QA routing, and cross-repository integration contracts.

### C — Research and scientific evidence network

- Research Astute stores reusable research references and curated knowledge artifacts after rights review.
- Search Astutely coordinates discovery runs, normalized search results, deduplication, source snapshots, and query lineage.
- Scientific databases remain the authoritative upstream sources for structures, sequences, annotations, interactions, pathways, reactions, and literature.

## Integration contract

Use `project:cell-the-living-machine` as the stable project identity. Cross-repository records carry canonical URLs, upstream accessions, release/version identifiers, retrieval timestamps, attribution, terms, and checksums.

Use versioned manifests and API adapters for synchronization. Local symlinks may expose a convenient developer workspace; repository boundaries remain independent.

## Runtime layers

1. **Content graph** — biological entities, relationships, source records, and evidence classes.
2. **Scientific data adapters** — retrieve and normalize upstream records.
3. **Simulation kernel** — deterministic biological and physical state transitions, parameters, constraints and event scheduling.
4. **Engineering systems** — CAD/CAE-linked concepts, factory automation, logistics, robotics, production planning, digital twins and quality systems.
5. **Player identity** — one portable player profile across game types, modes, projects and creator portfolio.
6. **Scenario engine** — objectives, perturbations, resources, uncertainty, and replay.
7. **Molecular visualization** — structures, conformational states, interactions, and annotations.
8. **Lens presentation** — Field, Mechanism, Quantitative, Structural, and Research views.
9. **Accessibility layer** — captions, text equivalents, motion controls, input flexibility, and information-density controls.
10. **Provenance and QA** — claim traceability, asset rights, deterministic fixtures, science review, and independent verification.

## Engine decision

Godot 4.7.2 is the provisional prototype lead. Compatibility is the low-tier Android/browser baseline; Mobile is the higher-tier mobile path; Forward+ is the desktop studio path. Unity 6 + URP, Unreal 5 and browser runtime remain comparison candidates. Final selection follows physical-device benchmarks and the engine decision record in [docs/ENGINE_DECISION.md](ENGINE_DECISION.md).

## First vertical slice

Parallel slices: one cell membrane with three mechanisms, and one compact automated factory cell. The factory-cell reference kernel and tests are implemented; both interactive 3D slices use deterministic replay, source-linked explanations, a shared player identity and versioned design artifacts.
