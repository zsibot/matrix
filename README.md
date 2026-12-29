<div align="center">

**English** · [简体中文](docs/README_CN.md)

# MATRiX

**High-fidelity robot simulation with Unreal Engine rendering and MuJoCo physics.**

**[Download MATRiX for Linux](#quick-start "Jump to the Linux x86_64 downloads and setup instructions")** · [Why MATRiX](#why-matrix) · [Simulation demos](#simulation-demos) · [Documentation](#documentation)

</div>

> [!TIP]
> **[Try MATRiX Flash in your browser ↗](https://matrix-flash.genisomai.com/ "Open the web simulator without downloading the Linux package")** · No installation required. Sign in with a mainland China mobile number.
>
> The web version uses MuJoCo via WebAssembly and renders with WebGPU. Build scenes, interact with objects, and test built-in or custom robot controllers.

<p align="center">
  <img src="demo_gif/Forest.png" alt="A quadruped robot on a forest trail in MATRiX for Linux" width="800"/><br/>
  <sub>MATRiX for Linux · Forest scene rendered with Unreal Engine</sub>
</p>

## Quick start

> [!IMPORTANT]
> **If you can’t download maps in an older version of MATRiX, [upgrade to the latest release](https://github.com/zsibot/matrix/releases/latest).** Some online features in older versions stopped working after we migrated our cloud services.

**MATRiX 1.6.0 R2 for Linux x86_64** · Shipping · 6.59 GB Base · 35 optional maps · [Release notes](docs/Release_Notes.md)

**[Download the Linux archive](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz)** · [Resume and verify SHA-256](docs/Release_Download.md) · [Download or reuse maps](docs/Map_DLC.md)

**New installation** · R2 includes cumulative Patch 3 and the updater. Extract the archive and launch the simulator. No setup script is needed.

**Already on 1.6.0?** [Update in place](#online-patches) to keep your maps and settings and skip the full download.

<details>
<summary>BOS archive address and SHA-256</summary>

~~~text
https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz
SHA-256  ea99d9c7595708127f36f3576a94f59e82310e139712a74da0e94e9740153d9a
~~~

</details>

**[Video tutorial · First-time MATRiX setup on a fresh Linux system (Bilibili)](https://www.bilibili.com/video/BV1vj4J67EPv/)**

### Launch and choose a map

Use a Linux desktop with Vulkan. The updater needs system Python 3.10 or later, `cryptography` and `zstd`. On Ubuntu, install `python3-cryptography`, `zstd` and `ca-certificates`.

Download and verify the archive in an empty directory, then run the following commands. If you use 1.5.x, [install R2 separately](docs/Release_Download.md#upgrade-from-15x).

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0 &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

On the setup screen, open **Resource center → Check for updates**. Select `House2World` under **Available**, click **Download selected**, then follow **Download tasks**. When installation finishes, return to setup and select the map. Keep the same `-UserDir` on later launches.

The default robot is `xgb` with built-in motion control. Apply `config_default.json` or another sensor preset before collecting data.

[First-run guide](docs/Getting_Started.md) · [Resume a download](docs/Release_Download.md#download-and-resume) · [Release metadata](docs/releases/v1.6.0.json)

### Online patches

The simulator checks for updates at startup. If you are up to date, it opens setup directly. When a patch is available, choose **Update now** (立即更新) to verify, install and restart, or **Later** (暂不更新) to continue to setup.

If your installation already contains `update_latest.sh`, just launch it. Only the original 1.6.0 archive needs [one-time setup](docs/Release_Download.md#online-patches). After closing the simulator, you can also run `./update_latest.sh --check` to preview changes or `./update_latest.sh` to install them.

## Why MATRiX

MATRiX brings robot models, virtual sensors, and motion control into one simulation. Load a MuJoCo MJCF/XML robot, configure its sensors, and stream ROS 2-compatible data over Zenoh to perception, navigation, and control tools. The core simulator runs independently of ROS 2.

| Capability | What it enables |
|---|---|
| **Realistic environments and contact physics** | Unreal Engine renders materials, lighting, and camera views. MuJoCo models robot dynamics, terrain contact, and collisions for perception and locomotion tests in the same scene. |
| **Robot models loaded at runtime** | Import MJCF/XML and configure the initial pose, sensors, topics, and control mode through JSON. Reuse the same runtime as you switch robots and experiment configurations. |
| **High-rate physics and flexible motion control** | The dedicated MuJoCo worker targets 500 Hz. Built-in motion control is available for supported robots. An external controller can use a shared-memory simulated hardware interface. [Motion control](docs/Motion_Control.md) |
| **Calibrated, synchronized perception** | Use RGB, semantic, infrared, GPU depth, panoramic and fisheye cameras alongside LiDAR, IMU, GPS, and odometry. Configure lens calibration and distortion, camera–LiDAR capture timing, and LiDAR scan timing and motion distortion. [Sensor presets](docs/Sensor_Schemes.md) |
| **ROS 2-compatible data over Zenoh** | Publish CDR-encoded messages such as compressed images and `PointCloud2` with configurable topics and shared simulation timestamps. The simulator runs standalone and can connect to ROS 2 through an optional bridge. |
| **Expandable scenes and remote viewing** | Install city, indoor, and outdoor maps on demand, including a Gaussian-splatting scene. Load your own MJCF environment with geometry, collisions, and textures. Pixel Streaming 2 can display a running simulation in a browser. [Map gallery](docs/Robots_and_Maps.md#map-previews) · [Custom scenes](docs/Map_Startup.md) · [Pixel Streaming](docs/pixelstreaming_tutorial.md) |
| **Tools for debugging and repeatable tests** | Monitor topics, inspect sensor output, project point clouds and bounding boxes, record and replay data, and test gimbal and motion-control interfaces. [Python tools](Tools/README.md) |

MATRiX is used for perception, SLAM and sensor fusion, synthetic-data collection, and motion-control development. Reusable launch profiles and Vulkan offscreen rendering support controller regression and repeatable multi-scene experiments.

## Simulation demos

<p align="center">
  <img src="demo_gif/demo.gif" alt="MATRiX footage showing robot selection and simulation in different scenes" width="640"/><br/>
  <sub>Platform demo · Robot selection and simulation across environments</sub>
</p>

<table>
  <tr>
    <td align="center">
      <img src="demo_gif/Town10.gif" alt="A quadruped moves down a Town10 city street" width="360"/><br/>
      <sub>Town10 · Robot locomotion on city streets</sub>
    </td>
    <td align="center">
      <img src="demo_gif/Venice.gif" alt="Venice simulation with RGB, depth, and point-cloud views" width="360"/><br/>
      <sub>Venice · RGB, depth, and point-cloud visualization</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="demo_gif/whmap.gif" alt="A robot moves through a warehouse with strong sunlight and shadows" width="360"/><br/>
      <sub>Warehouse · Indoor lighting and shadows</sub>
    </td>
    <td align="center">
      <img src="demo_gif/Yardmap.gif" alt="A quadruped moves near courtyard steps" width="360"/><br/>
      <sub>Courtyard · Locomotion near steps</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="demo_gif/rviz2.png" alt="RViz displays simulated camera images and a 3D point cloud" width="360"/><br/>
      <sub>RViz · Camera and LiDAR data</sub>
    </td>
    <td align="center">
      <img src="docs/map-startup/example-yard-loaded.jpg" alt="A robot in a CustomWorld scene with textured brick, concrete, and steel" width="360"/><br/>
      <sub>CustomWorld · An imported MJCF scene with materials and collisions</sub>
    </td>
  </tr>
</table>

## Documentation

| Topic | English | 中文 |
|---|---|---|
| Downloads and checksums | [BOS download guide](docs/Release_Download.md) | [下载与校验](docs/Release_Download_CN.md) |
| Setup and first run | [Getting started](docs/Getting_Started.md) | [快速上手](docs/Getting_Started_CN.md) |
| Robots and maps | [Robots and maps](docs/Robots_and_Maps.md) | [机器人与地图](docs/Robots_and_Maps_CN.md) |
| Map DLC and custom scenes | [Map DLC](docs/Map_DLC.md) · [CLI and XML](docs/Map_Startup.md) | [地图 DLC](docs/Map_DLC_CN.md) · [命令行与 XML](docs/Map_Startup_CN.md) |
| Sensors and motion control | [Sensor presets](docs/Sensor_Schemes.md) · [Motion control](docs/Motion_Control.md) | [传感器方案](docs/Sensor_Schemes_CN.md) · [运控](docs/Motion_Control_CN.md) |
| Tools and support | [Python tool index](Tools/README.md) | [工具指南](docs/Python_Tools_CN.md) · [常见问题](docs/FAQ_CN.md) |

This repository contains the public documentation, examples and companion tools. The Linux simulator, Engine and robot models are distributed in the BOS Base archive.

## Community

<img src="demo_gif/wechat.png" alt="GENISOM AI WeChat assistant QR code" width="180"/>

Scan to add XinQi Robo and mention MATRiX for simulation support. See [contributing](CONTRIBUTING.md) and [security reporting](SECURITY.md) for repository issues.

## Acknowledgements

MATRiX builds on [MuJoCo-Unreal-Engine-Plugin](https://github.com/oneclicklabs/MuJoCo-Unreal-Engine-Plugin), [MuJoCo](https://github.com/google-deepmind/mujoco), [Unreal Engine](https://github.com/EpicGames/UnrealEngine) and [CARLA](https://carla.org/).
