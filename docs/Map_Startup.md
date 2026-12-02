# Launch maps from the command line and load your own scene

[中文](Map_Startup_CN.md) · [Maps and DLC](Map_DLC.md)

These steps apply to MATRiX 1.5.0 Linux Shipping. Run the commands from the distribution root. `-UeSimConfig` selects a launch profile. `startup.map` and `startup.map_bundle` select the map. Use `CustomWorld` to load a MuJoCo MJCF scene.

## 1. Install the maps and create launch profiles

Place the matching `House4WorldBundle.pak` and `CustomWorldBundle.pak` files in `DLC/`, or replace `./DLC` with the directory that holds them.

```bash
python3 Tools/install_local_dlc.py --list
python3 Tools/install_local_dlc.py --from-dir ./DLC House4World CustomWorld
```

Read the package names from the bundled map catalogue and create profiles from the default configuration. Add another map ID to the first line to create a profile for it.

```bash
python3 - House4World CustomWorld <<'PY'
import json
import sys
from pathlib import Path

catalogue = json.loads(Path("docs/MapDataTable_opensource.json").read_bytes())
maps = {row["map"]: row for row in catalogue["rows"]}
for map_id in sys.argv[1:]:
    if map_id not in maps:
        raise SystemExit(f"Unknown map: {map_id}. Use Tools/install_local_dlc.py --list.")
    row = maps[map_id]
    config = json.loads(Path("UeSim/Content/model/config/config.json").read_bytes())
    config["startup"] = {
        "version": 1,
        "auto_start": True,
        "map": row["map_package"],
        "map_bundle": row["mapbag"],
        "network": {"mode": 0},
    }
    path = Path(f"launch-{map_id}.json")
    path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(path)
PY
```

Rerunning the command recreates the selected `launch-*.json` files. To use an existing robot or sensor configuration, change the source JSON path in the snippet to that full configuration file.

## 2. Start an existing map

```bash
./UeSim.sh -UserDir="$PWD/UeSim" -UeSimConfig="$PWD/launch-House4World.json"
```

`-UserDir="$PWD/UeSim"` makes the runtime read maps and their catalogue from the `UeSim/Saved/` directory used by the offline installer. `auto_start: true` skips setup and `network.mode: 0` selects single-player mode. Look up the exact map and bundle names in `docs/MapDataTable_opensource.json`.

![House4World started from the command line with the default XGB robot](map-startup/house4-command.jpg)

## 3. Load a textured scene in CustomWorld

The [example XML](map-startup/example-yard.xml) describes an industrial training yard. Use the copy in the [BOS Base archive](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz), together with its sibling `textures/` folder. The concrete, brick and treadplate use 2K photographed base-color textures. MuJoCo geometry provides collisions while Unreal renders the materials, light and shadows. See [texture credits](map-startup/README.md).

```bash
./UeSim.sh -UserDir="$PWD/UeSim" \
  -UeSimConfig="$PWD/launch-CustomWorld.json" \
  -CustomScene="$PWD/docs/map-startup/example-yard.xml" \
  -Windowed -ResX=1280 -ResY=720
```

The `Scene example-yard.xml loaded` message confirms that scene objects have been built. Look at the brickwork, treadplate and concrete in daylight and the shadows cast by the robot and obstacles.

![The textured industrial training yard loaded in CustomWorld](map-startup/example-yard-loaded.jpg)

With `-CustomScene` omitted, `CustomWorld` opens the empty map and shows the import prompt below. Exit and restart with the argument above to load the specified XML.

![The empty CustomWorld with the prompt to drop a MuJoCo scene XML](map-startup/customworld-empty.jpg)

## 4. Use your own scene

1. Copy the example and its `textures/` folder into a new directory. Change positions or dimensions in `worldbody`. Keep a collidable floor at `z=0` and leave room around the robot's spawn.
2. To replace a texture, save your base-color image as PNG and set its relative path in `asset/texture`. Reference the texture from a `material` and the material from a `geom`. Keep the XML with its textures, meshes, and `include` files when sharing it.
3. Set `-CustomScene` to the absolute path of your XML. Keep the quotes when the path contains spaces.

```bash
./UeSim.sh -UserDir="$PWD/UeSim" \
  -UeSimConfig="$PWD/launch-CustomWorld.json" \
  -CustomScene="$HOME/My Scenes/my-yard.xml"
```

`pos` uses `x y z` coordinates in metres. Box `size` gives half-extents, so `0.44 0.36 0.12` produces a box measuring `0.88 × 0.72 × 0.24 m`. `texrepeat` controls tiling, and `roughness` and `metallic` control how the surface responds to Unreal lighting. MATRiX maps 2D textures per face on boxes, including the vertical faces of the brick walls. See the [MuJoCo MJCF reference](https://mujoco.readthedocs.io/en/stable/XMLreference.html#body-geom).

If the map does not start, check `-UserDir`, the DLC version, `map` and `map_bundle`. If CustomWorld opens but the scene fails, check the XML's `<mujoco>` root, asset paths and geometry in `worldbody`.
