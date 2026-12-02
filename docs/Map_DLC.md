# Map DLCs for MATRiX 1.5.0

[README](../README.md) · [简体中文](Map_DLC_CN.md) · [Command-line map startup and XML scenes](Map_Startup.md)

The Linux Shipping Base and its 31 maps are separate downloads. Resource Center reads the BOS map index. The bundled offline installer uses the Base fingerprint, file size and SHA-256 to check that a downloaded `.pak` belongs to this release.

[BOS resource index](http://39.96.31.125:18080/bos/matrix/v2/opensource/Linux/index.json) · [BOS release manifest](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/release.json) · [31 map names and their bundle IDs](MapDataTable_opensource.json)

## Install in Resource Center

Launch the simulator and open Resource Center. Choose a map, download it, then select it when it is ready. Start the simulator with the same `-UserDir` on later runs if you changed the saved-data directory.

## Download from BOS and install offline

Close the simulator and run these commands from the extracted 1.5.0 Base directory. This example installs `CustomWorld` and `House4World`.

```bash
mkdir -p DLC
bos='http://39.96.31.125:18080/bos/matrix/1.5.0/Linux'
curl -fL -C - -o DLC/CustomWorldBundle.pak "$bos/CustomWorldBundle.pak" &&
  curl -fL -C - -o DLC/House4WorldBundle.pak "$bos/House4WorldBundle.pak" &&
  python3 Tools/install_local_dlc.py --from-dir ./DLC CustomWorld House4World &&
  ./UeSim.sh -UserDir="$PWD/UeSim"
```

For a different map, use its `mapbag` field in the [map table](MapDataTable_opensource.json) as the bundle filename without `.pak`, and pass the corresponding `map` ID to the installer. The installer writes files to `UeSim/Saved/DLCs/` and the local catalogue to `UeSim/Saved/MapLists/`. The explicit `-UserDir` makes Linux Shipping read that directory on startup.

For a repeatable experiment, create a launch profile and start the map with `-UeSimConfig`. Use `CustomWorld` when loading your own MJCF scene. [Tutorial and example](Map_Startup.md)
