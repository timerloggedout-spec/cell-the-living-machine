---
name: blender-production
description: Build, inspect, optimize, validate and export project-owned 3D assets through the pinned DCC-MCP Blender adapter. Use for Blender scene authoring, molecular visualization, industrial/factory environments, animation, rendering, glTF/USD export and mobile asset derivatives.
license: Apache-2.0
metadata:
  version: "1.0.0"
  author: CELL: THE LIVING MACHINE
  tags:
    - blender
    - dcc-mcp
    - 3d-assets
    - scientific-visualization
    - mobile-optimization
---

# Blender Production

## Purpose
Use Blender as the high-fidelity source authoring environment for scientific, biological, industrial and game-ready 3D assets. Use the DCC-MCP typed-tool adapter as the primary agent interface.

## Pinned adapter
- dcc-mcp-blender v0.2.30
- Source commit: 5a9d7d489ebf0d6af5c5e3166453eeee5a7fce66
- Profile: tools/blender-mcp/manifest.yaml
- Setup: tools/blender-mcp/README.md

## Preflight
1. Confirm Blender is installed and the DCC-MCP adapter is enabled.
2. Run dcc-mcp-cli list and confirm a live Blender session.
3. Discover the relevant typed tool using dcc-mcp-cli search --query "<task>" --dcc-type blender.
4. Read the tool contract using dcc-mcp-cli describe <tool-slug>.
5. Confirm the active project workspace and approved asset roots.
6. Inspect the scene and current source asset before authoring.

## Authoring workflow
1. Identify the asset role, scale, source evidence, target platforms and visual requirements.
2. Preserve a source .blend scene and use a dedicated output revision for changes.
3. Make bounded edits through typed DCC-MCP operations.
4. Render a preview after each coherent authoring phase.
5. Inspect composition, scale, transforms, materials, animation and visual readability.
6. Export glTF/GLB for real-time assets and USD for scene composition/digital-twin workflows.
7. Generate LODs, baked lighting, atlas textures and compressed mobile derivatives.
8. Run tools/blender-mcp/validate_assets.py through Blender background mode.
9. Attach source revision, output checksums, preview and validation report to the PR.

## Scientific assets
Preserve source accession, entity/chain identifiers, organism, construct, method, resolution/confidence, coordinate revision and evidence class. Distinguish experimentally determined structures from computational predictions and educational/gameplay representations. Molecular Nodes is a candidate structure-aware Blender extension.

## Industrial assets
Preserve dimensions, units, materials, tolerances, assembly interfaces, machine clearances, safety envelope and fabrication constraints. Create simplified mobile variants and high-fidelity studio variants from the same versioned source.

## Security and rights
Use loopback-local MCP sessions and typed tools. Scope file access to the active project. Review imported scripts, scene files, textures, add-ons and third-party assets before use. Record creator, canonical source, license, attribution, derivative rights and commercial scope. External publication and fabrication handoff require review.

## Completion evidence
A Blender task is complete when the editable source scene, approved exports, mobile derivatives, asset manifest, preview render and validation report are linked to the same source revision and checksum lineage.
