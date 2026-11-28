# CELL: THE LIVING MACHINE

**Project ID:** `project:cell-the-living-machine`  
**Product:** Science, engineering and real-world creation platform  
**Repository:** `timerloggedout-spec/cell-the-living-machine`  
**Current branch:** `main`

## Vision

Explore, engineer, automate, manufacture, protect and understand living and physical systems. The product connects molecular biology, cellular simulation, industrial automation, engineering design, digital twins, robotics, fabrication and professional production pathways.

A player can start with an intuitive exploration, build mechanistic understanding, design a system, simulate it, validate the result, and develop a reviewed path toward a physical prototype or professional service.

## Modes

| Mode | Player experience | Outputs |
|---|---|---|
| Exploration | Discover systems, inspect components and experiment freely | Observations, hypotheses, maps |
| Arcade / Challenge | Solve focused tasks with clear constraints and replay | Tested solutions and performance traces |
| Engineering Studio | Design components, circuits, machines and biological systems | Versioned designs, schematics and simulations |
| Factory / Automation | Build production lines, logistics, control loops and quality checks | Process graphs and optimized production plans |
| Research Lab | Investigate evidence and compare hypotheses | Research dossiers and reproducible experiments |
| Simulation / Digital Twin | Test designs against biological or physical models | Scenario reports and validation evidence |
| Collaboration | Share designs, join teams and review contributions | Shared workspaces and contribution lineage |
| Production / Marketplace | Route reviewed concepts to fabrication and professional services | Quote-ready production packages |

All modes share one central player identity and creator portfolio. Knowledge access is ubiquitous; explanatory lenses and challenge profiles adjust presentation and scenario structure independently.

## Two first vertical slices

**Biological membrane:** one cell membrane with the sodium-potassium pump, aquaporin and ATP synthase. Gameplay links molecular mechanisms to transport, gradients, energy and membrane behavior.

**Industrial factory cell:** input storage, transport, processing machine, power, sensor and output inspection. Gameplay teaches throughput, work-in-progress, bottlenecks, energy, yield and downtime. The player exports a versioned factory graph and bill of materials.

Both slices use the same project graph, player profile, design contracts, visual pipeline and independent QA.

## Reference simulation and contracts

The engine-neutral factory-cell reference kernel is implemented in [simulation/reference/factory_cell.py](simulation/reference/factory_cell.py). Its deterministic test suite is in [tests/test_factory_cell.py](tests/test_factory_cell.py), and [Reference Simulation Tests](.github/workflows/reference-simulation-tests.yml) runs on pull requests and main-branch pushes. The project also defines [the shared player profile](schemas/player-profile.schema.json), [engineering design artifact](schemas/design-artifact.schema.json) and [bill of materials](schemas/bill-of-materials.schema.json) contracts. The reference kernel supplies reproducible behavior for the future interactive engine implementation.

## Engineering-to-making

The platform connects discovery and design to simulation, review, prototyping, fabrication, inspection and publication. External providers may support 3D printing, CNC, laser cutting, PCB fabrication, robotics, metrology and licensed specialist services. Paid services and external submissions require explicit user approval. Biological laboratory pathways use licensed professional and applicable biosafety/ethics review.

Our internal equipment registry models shared laboratories and automation assets across projects and grants, including reservations, qualifications, calibration, maintenance, cost allocation and audit lineage.

## Shared player profile

One stable player identity spans every game type and mode. Each game retains its own save data and progression while the central profile manages identity, accessibility preferences, portfolio, skills, teams, consent and cross-game discovery. Private project and equipment access remain separately authorized.

## Visual production and hardware

Blender is the high-fidelity authoring, scientific visualization, animation and offline-rendering tool. DCC-MCP Blender is the preferred typed-tool candidate, with a reviewed local setup and asset-validation pipeline. OpenUSD and glTF provide interchange paths.

Low-tier Android and browser delivery are first-class targets. The project compares Compatibility/Mobile rendering paths on physical devices and scales geometry, materials, texture, effects and simulation detail by device capability. High-fidelity desktop and studio rendering remain available as separate tiers.

## Learning and credentials

Project-linked pathways include AMD AI Academy and ROCm certification, AMD GPUOpen, NVIDIA Deep Learning Institute, OpenUSD, Omniverse, Isaac/Physical AI and GPU programming. Vendor-issued credentials retain their official issuer and verification status; game achievements remain separate.

## Research and control

- [Research Astute repository target](https://github.com/Research-Astute/molecular-biology-research): private reusable scientific research store; provisioning workflow is merged and awaiting its verified Actions receipt.
- [Termux MonoRepo](https://github.com/timerloggedout-spec/termux-monorepo): project profile, development lanes, tool profiles, workflows, QA and orchestration.
- [Search Astutely](https://github.com/search-astute-ly): search aggregation and result lineage; scientific endpoint verification remains active.
- Scientific databases remain canonical upstream authorities.

See [Project Control](docs/PROJECT_CONTROL.md), [Architecture](docs/ARCHITECTURE.md), [Engine Evaluation](docs/ENGINE_DECISION.md), [Engineering and Making](docs/platform/ENGINEERING_AND_MAKE.md), [Player Profile](docs/platform/PLAYER_PROFILE_PLATFORM.md), [Hardware and Rendering](docs/platform/HARDWARE_AND_RENDERING.md), [Blender MCP Pipeline](docs/platform/VISUAL_PIPELINE_AND_BLENDER_MCP.md), [Blender MCP setup](tools/blender-mcp/README.md), [Blender Production Skill](.agents/skills/blender-production/SKILL.md), and [Academy Pathways](docs/platform/ACADEMY_AND_CERTIFICATION_PATHWAYS.md).

## Public development and licensing

The product repository is public and developed in the open. The owner-authorized GitHub Actions promotion completed successfully in [run 46112664857](https://github.com/timerloggedout-spec/termux-monorepo/actions/runs/46112664857). The distribution license remains a separate decision; public visibility alone grants no additional reuse rights. Third-party science data, assets and media retain their own attribution and terms.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Use focused pull requests, source-linked scientific claims, asset provenance, deterministic scenario tests and independent QA.
