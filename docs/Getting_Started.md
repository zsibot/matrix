# Getting started with MATRiX 1.6.0

[README](../README.md) · [简体中文](Getting_Started_CN.md)

[Watch the first-time Linux installation and launch walkthrough on Bilibili](https://www.bilibili.com/video/BV1vj4J67EPv/).

## 1. Download and launch

Follow the [download guide](Release_Download.md) to download and extract the Linux x86_64 Base. Open a terminal in the extracted `MATRiX_v1.6.0` directory in a Linux desktop session with a Vulkan driver.

```bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim" -Windowed -ResX=1280 -ResY=720
```

The simulator opens the setup screen. [Enable online patches](Release_Download.md#online-patches) once to get startup notifications for program updates. For upgrades from 1.5.x, install the 1.6.0 Base first.

## 2. Choose a robot and install a map

The default robot is `xgb` with built-in motion control.

On the setup screen, open **Resource center → Check for updates**. Select `House2World` under **Available**, click **Download selected**, then follow **Download tasks**. When installation finishes, return to setup and select the map. Keep the same `-UserDir` on later launches.

Use **Updates** for installed maps. See [Map DLCs](Map_DLC.md) for command-line and offline installation.

## 3. Enable sensors and receive data

No sensors are active in the default configuration. In setup, load and apply `config_default.json` for IMU, odometry, GPS, RGB, depth and Airy, or choose another preset. Complete setup and enter a map to start publishing. [Sensor presets](Sensor_Schemes.md)

The bundled Python tools can receive Zenoh data once the simulation is running. Run them from the extracted Base directory.

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r Tools/requirements.txt
python3 Tools/zenoh_topic_monitor.py --key 'rt/**'
python3 Tools/zenoh_sensor_receiver.py --key 'rt/**'
```

## 4. Repeat an experiment or use your own scene

Save a launch profile with the map package and bundle name to enter a specific map directly. To load your own MJCF scene, use `CustomWorld` and the `-CustomScene` argument. [Command-line and custom-scene tutorial](Map_Startup.md)

For remote or automated sessions with a suitable GPU, the Linux launcher accepts `-vulkan -RenderOffScreen`. Keep the launch profile and DLC consistent when reproducing a run. [Motion control](Motion_Control.md) · [Python tools](../Tools/README.md) · [LiDAR-camera projection](Lidar_Camera_Projection.md)
