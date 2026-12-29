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

**MATRiX 1.6.0 for Linux x86_64** · Shipping · 6.59 GB Base · 35 optional maps · [Release notes](docs/Release_Notes.md)

**[Download the Linux archive](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz)** · [Resume and verify SHA-256](docs/Release_Download.md) · [Download or reuse maps](docs/Map_DLC.md)

Already on 1.6.0? [Enable online patches](#online-patches) once to keep your maps and avoid another 6.59 GB download.

The Base and 35 maps are available without signing in. For a new installation or an upgrade from 1.5.x, extract 1.6.0 into a new directory.

<details>
<summary>BOS archive address and SHA-256</summary>

~~~text
https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz
SHA-256  4efbb5f844171e3870fda615240c3d90b6e56a41e27ddebe614f2ad724348223
~~~

</details>

**[Video tutorial · First-time MATRiX setup on a fresh Linux system (Bilibili)](https://www.bilibili.com/video/BV1vj4J67EPv/)**

On a Linux desktop with Vulkan, open a terminal in the directory containing the verified archive.

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0
~~~

### Online patches

Close the simulator. In the directory containing `UeSim.sh`, run this once to install **Patch 2** and enable startup checks. The download is about 19 MB for an unpatched installation. You’ll need `wget`, `zstd` and system Python 3.10+ with `cryptography`.

~~~bash
wget -O matrix-setup-1.6.0.sh https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/update_latest.sh &&
  printf '%s  %s\n' 'b1dfa41d3318abc5fd7cfab73961114c1f8777bfb3f49b4532b1aceaf1fff6d8' 'matrix-setup-1.6.0.sh' | sha256sum -c - &&
  bash matrix-setup-1.6.0.sh
~~~

On later launches, **Update now** (立即更新) installs the signed patch and restarts the simulator. Choose **Later** (暂不更新) to continue to setup. You can also run `./update_latest.sh --check` to preview changes and `./update_latest.sh` to install them after closing the simulator. [Offline installation, verification and rollback](docs/Release_Download.md#online-patches)

### Launch and choose a map

~~~bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

On the setup screen, open **Resource center → Check for updates**. Select `House2World` under **Available**, click **Download selected**, then follow **Download tasks**. When installation finishes, return to setup and select the map. Keep the same `-UserDir` on later launches.

The default robot is `xgb` with built-in motion control. Apply `config_default.json` or another sensor preset before collecting data.

[First-run guide](docs/Getting_Started.md) · [Resume a download](docs/Release_Download.md#download-and-resume) · [Release metadata](docs/releases/v1.6.0.json)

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
