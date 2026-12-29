# ![MATRiX](docs/assets/matrix.svg)

![A quadruped on a forest trail in MATRiX for Linux](demo_gif/Forest.png)

<div align="center">

**Robot simulation · Unreal Engine 5 × MuJoCo**

[中文](docs/README_CN.md) · [Download](#quick-start) · [Updates](#online-patches) · [Docs](#documentation)

</div>

> [!TIP]
> **[Run MATRiX Flash in your browser ↗](https://matrix-flash.genisomai.com/)** · Build scenes and test controllers without installing anything. Sign in with a mainland China mobile number.

| [▶ Maps · 0:40](docs/media/matrix-maps.mp4?raw=true) | [▶ Sensors · 0:48](docs/media/matrix-sensors.mp4?raw=true) |
| :---: | :---: |
| [![MATRiX 1.6.0 R2 map tour from city streets to the Moon](docs/media/matrix-1.6.0-r2-maps.webp)](docs/media/matrix-maps.mp4?raw=true) | [![MATRiX 1.6.0 R2 motion control, fisheye cameras and LiDAR scans of a pedestrian](docs/media/matrix-1.6.0-r2-sensors.webp)](docs/media/matrix-sensors.mp4?raw=true) |

## Why MATRiX

[![9 robot models, 35 maps and a target MuJoCo physics rate of 500 Hz](docs/assets/platform.svg)](docs/Robots_and_Maps.md)

- **Motion control.** Compare built-in control with [your own controller](docs/Motion_Control.md) on the same terrain. Inspect foot placement and body motion.
- **Perception and localization.** Test sensor fusion with [four fisheye cameras and two LiDARs](examples/sensors/config_surround4_airy_calibration_approx.json) or run SLAM with [MID360, IMU and odometry](examples/sensors/mid360_slam.json).
- **Data replay.** Stream images and point clouds with simulation timestamps over Zenoh. [Replay a recording](docs/Zenoh_Recording_CN.md) to compare algorithms on identical inputs. Messages are ROS 2 compatible.

## Quick start

<div align="center">

[**MATRiX 1.6.0 R2**](docs/Release_Notes.md "Release notes") · Linux x86_64 · Vulkan

[![Download for Linux from BOS, single file, 6.59 GB](docs/assets/linux.svg)](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz "Download MATRiX 1.6.0 R2 for Linux x86_64") [![GitHub Release, 4 parts and SHA256SUMS](docs/assets/github-release.svg)](https://github.com/zsibot/matrix/releases/tag/v1.6.0 "Download all four parts and SHA256SUMS")

[Resume](docs/Release_Download.md#bos "Resume the BOS download") · [Join parts](docs/Release_Download.md#github-release "Join all four GitHub parts") · [Verify SHA-256](docs/Release_Download.md#verify-the-archive)

</div>

Choose either source. After verifying the archive, extract and launch it in a fresh directory.

```bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0 &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
```

Open **Resource center → Check for updates** and download `House2World`. Keep the default `xgb` robot, load and apply `config_default.json` to enable sensors, then enter the map.

[Setup video](https://www.bilibili.com/video/BV1vj4J67EPv/) · [Dependencies and downloads](docs/Release_Download.md) · [First run and sensor checks](docs/Getting_Started.md)

## Online patches

> [!IMPORTANT]
> **Can’t download maps?** Our cloud migration affected some online features in older versions. [Upgrade to the latest release](https://github.com/zsibot/matrix/releases/latest).

R2 includes Patch 3 and checks for updates at startup. [Update 1.6.0 in place](docs/Release_Download.md#online-patches) to keep maps and settings. If `update_latest.sh` is missing, [install the updater once](docs/Release_Download.md#one-time-setup-for-the-original-160-only). On 1.5.x, [install in a new directory](docs/Release_Download.md#upgrade-from-15x).

## Documentation

- **Robots and scenes** · [Models and maps](docs/Robots_and_Maps.md) · [Reuse maps](docs/Map_DLC.md) · [Custom scenes](docs/Map_Startup.md) · [Controls](docs/Controller_Guide.md)
- **Sensors and data** · [Presets](docs/Sensor_Schemes.md) · [LiDAR projection](docs/Lidar_Camera_Projection.md) · [Configuration](docs/Sensor_Config_Tutorial.md) · [Python tools](Tools/README.md)
- **Deployment and support** · [Remote viewing](docs/pixelstreaming_tutorial.md) · [Offline patches and rollback](docs/Release_Download.md#offline-installation-and-rollback) · [FAQ in Chinese](docs/FAQ_CN.md)

## Community

[Contribute](CONTRIBUTING.md) · [Report a bug](https://github.com/zsibot/matrix/issues) · [Report a security issue](SECURITY.md) · [WeChat](demo_gif/wechat.png) (mention MATRiX)

<sub>Thanks to [MuJoCo](https://github.com/google-deepmind/mujoco) · [Unreal Engine](https://github.com/EpicGames/UnrealEngine) · [MuJoCo Unreal Engine Plugin](https://github.com/oneclicklabs/MuJoCo-Unreal-Engine-Plugin) · [CARLA](https://carla.org/)</sub>
