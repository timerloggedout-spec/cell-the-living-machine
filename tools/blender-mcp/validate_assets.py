from pathlib import Path
import math
import bpy

ROOT = Path(__file__).resolve().parents[2]
ASSET_ROOT = ROOT / "assets" / "3d"
blend_files = sorted(ASSET_ROOT.rglob("*.blend")) if ASSET_ROOT.exists() else []

if not blend_files:
    print("No Blender source scenes are registered yet; asset validation is ready.")
    raise SystemExit(0)

failures = []
for path in blend_files:
    print(f"VALIDATING {path.relative_to(ROOT)}")
    try:
        bpy.ops.wm.open_mainfile(filepath=str(path))
        scene = bpy.context.scene
        if scene is None:
            failures.append(f"{path}: active scene is missing")
            continue
        if not scene.objects:
            failures.append(f"{path}: scene contains no objects")
        for obj in scene.objects:
            if any(not math.isfinite(float(v)) for v in (*obj.location, *obj.rotation_euler, *obj.scale)):
                failures.append(f"{path}: {obj.name} has non-finite transforms")
            if obj.type == "MESH" and obj.data is None:
                failures.append(f"{path}: mesh {obj.name} has no mesh datablock")
            for material in getattr(obj.data, "materials", []) if obj.data else []:
                if material is None:
                    failures.append(f"{path}: {obj.name} has an empty material slot")
        if scene.render.resolution_x < 1 or scene.render.resolution_y < 1:
            failures.append(f"{path}: render resolution is invalid")
    except Exception as exc:
        failures.append(f"{path}: Blender could not open or inspect scene: {exc}")

if failures:
    for failure in failures:
        print(f"ERROR: {failure}")
    raise SystemExit(1)

print(f"PASS: {len(blend_files)} Blender source scene(s) validated.")
