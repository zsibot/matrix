# Getting started with MATRiX 1.5.0

[README](../README.md) · [简体中文](Getting_Started_CN.md)

[Watch the first-time Linux installation and launch walkthrough on Bilibili](https://www.bilibili.com/video/BV1vj4J67EPv/).

## 1. Download and launch

Follow the [download guide](Release_Download.md) to download and extract the Linux x86_64 Base. Open a terminal in the extracted `MATRiX_v1.5.0` directory in a Linux desktop session with a Vulkan driver.

```bash
./UeSim.sh -Windowed -ResX=1280 -ResY=720
```

Setup opens immediately. Update checks run in the background and display a small notice when an update is available.

## 2. Choose a robot and install a map

The default robot is `xgb` and built-in motion control is enabled. Download a map in Resource Center or install a compatible `.pak` from BOS with the bundled tool. [Map DLCs](Map_DLC.md)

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
