# Blender MCP Toolchain

This project pins DCC-MCP Blender as the primary typed-tool integration candidate.

## Pinned profile

- Adapter: dcc-mcp-blender v0.2.30
- Source commit: 5a9d7d489ebf0d6af5c5e3166453eeee5a7fce66
- Release: https://github.com/dcc-mcp/dcc-mcp-blender/releases/tag/v0.2.30
- PyPI package: dcc-mcp-blender==0.2.30
- Wheel SHA-256: 2b0b3cd491e139fd7c01cd7859bb8155a7e7115e05c76b1f306db0856f285d4e
- Upstream Blender CI targets: 4.5 LTS and 5.2
- Profile: manifest.yaml

The release is pinned as the project candidate. A developer workstation still needs a local Blender installation, adapter enablement and a live-session verification.

## Codex setup

The upstream DCC-MCP project publishes an agent plugin and skill integration:

```bash
codex plugin marketplace add dcc-mcp/dcc-mcp-agent-plugins
codex plugin add dcc-mcp@dcc-mcp
```

Start Blender, enable the DCC-MCP Blender adapter, and check the live session:

```bash
dcc-mcp-cli list
```

The result must include a live session with dcc_type=blender. Discover tools through the typed catalog:

```bash
dcc-mcp-cli search --query "inspect current Blender scene" --dcc-type blender
dcc-mcp-cli describe <tool-slug>
dcc-mcp-cli call <tool-slug> --json '{}'
```

Use describe before call. Keep the Blender session local to the workstation and the active project workspace.

## Workflow

1. Start from a versioned Blender source scene.
2. Inspect scene state and project context.
3. Make one bounded modeling, materials, rigging or lighting change.
4. Render a preview and inspect it visually.
5. Run geometry, transform, material, animation and export validation.
6. Save the editable blend file.
7. Export GLB/glTF or USD as required.
8. Generate a build manifest with source IDs, tool version, checksums and validation output.
9. Produce mobile derivatives with LODs, baked lighting and compressed textures.
10. Attach the preview, validation report and artifact hashes to the pull request.

## Security

DCC-MCP Blender is a third-party adapter. The project uses typed tools and local sessions by default. Keep endpoints bound to loopback unless the adapter's authentication and transport security have been reviewed for the exact release. Scope asset paths to the active project workspace. Review scripts, downloaded models, textures and extensions before execution or ingestion.

MCP for Blender remains a secondary candidate. Its upstream README describes a socket server without authentication or encryption and arbitrary Python execution. Use localhost binding and safe mode when evaluating it.

## CI validation

The repository includes .github/workflows/blender-asset-validation.yml and tools/blender-mcp/validate_assets.py. The workflow uses a self-hosted runner labeled blender with Blender installed. It validates editable source scenes when Blender assets change and supports manual workflow dispatch. Register a trusted workstation or studio runner with the blender label before using this lane.

## Current connection status

The repository profile and setup guide are committed. A live Blender MCP endpoint is a developer-workstation integration step; this ChatGPT session currently has no connected Blender MCP server.
