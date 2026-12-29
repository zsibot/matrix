# Map DLCs for MATRiX 1.6.0

[README](../README.md) · [简体中文](Map_DLC_CN.md) · [Command-line map startup and XML scenes](Map_Startup.md)

The Linux Base supports [35 optional maps](MapDataTable_opensource.json). Each entry pairs the map ID (`map`) with a filename stem (`mapbag`). For example, `House2World` uses `House2WorldBundle.pak`.

## Download and update in the simulator

1. Start the [Linux Base](Release_Download.md) with `./UeSim.sh -vulkan -UserDir="$PWD/UeSim"`. On the setup screen, open **Resource center → Check for updates**. No account or server address is needed.
2. Choose a map under **Available** and click **Download selected**. Check progress or retry failed transfers under **Download tasks**.
3. Return to setup after installation and select the map. Keep the same user directory. Use **Updates** for newer revisions of installed maps. If a map is already loaded, follow any restart prompt.

Online installations live under `UeSim/Saved/Packages/map/<ID>/<revision>/`. Map updates and Base releases are separate. Follow the [release notes](Release_Notes.md) when the client announces a new Base.

## Optional command-line updates

Close the simulator. 1.6.0 R2 and [Patch 2 or later](Release_Download.md#online-patches) include `Tools/online_maps.py`. With the original 1.6.0 archive, you can also save [online_maps.py](../Tools/online_maps.py) in its `Tools/` directory. Run the following commands from the installation root using Python 3.10 or later.

~~~bash
python3 -I Tools/online_maps.py --check
python3 -I Tools/online_maps.py House2World
python3 -I Tools/online_maps.py --updates --verify --dry-run
python3 -I Tools/online_maps.py --updates --verify
~~~

The first command lists compatible online maps and checks the Base version. The second installs one map. The last two preview and then apply updates or repairs to registered maps, checking SHA-256. Rerun the same command to resume an interrupted download. To reuse a matching PAK with the live catalogue, run `python3 -I Tools/online_maps.py --from-dir ./DLC House2World`.

## Bundled downloader and offline installer

The bundled downloader uses the release snapshot. It saves files to `DLC/`. The next command installs the selected PAK in the offline map directory. Close the simulator before running these commands from the installation root.

~~~bash
./download_maps.sh --list
./download_maps.sh House2World &&
  python3 -I Tools/install_local_dlc.py --from-dir ./DLC House2World &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

## Reuse existing maps

Replace the sample path with the directory holding the PAK. The installer works offline and checks the Base fingerprint, file size and SHA-256. Keep the same `-UserDir` when launching again.

~~~bash
python3 -I Tools/install_local_dlc.py --list
python3 -I Tools/install_local_dlc.py --from-dir /path/to/old/UeSim/Saved/DLCs House2World &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

The installer copies compatible open-source maps to `UeSim/Saved/DLCs/` and updates `UeSim/Saved/MapLists/`. The catalogue includes updated revisions of HospitalWorld, ResidenceWorld, EarthquakeHospitalWorld and EarthquakeResidenceWorld. If a file fails verification, download the matching revision of that map.

For a custom MJCF scene, use CustomWorld. See the [tutorial](Map_Startup.md). The 3DGSWorld template requires an external scan to render your own scene.
