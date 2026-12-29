# ![MATRiX](assets/matrix.svg)

![四足机器人在森林小径上的仿真画面，MATRiX Linux 版](../demo_gif/Forest.png)

<div align="center">

**机器人仿真平台 · Unreal Engine 5 × MuJoCo**

[English](../README.md) · [下载](#快速开始) · [在线更新](#在线补丁) · [文档](#文档导航)

</div>

> [!TIP]
> **[MATRiX Flash 网页仿真 ↗](https://matrix-flash.genisomai.com/)**　免安装。使用中国大陆手机号登录，即可搭建场景、测试控制器。

| [▶ 地图篇 · 0:40](media/matrix-maps.mp4?raw=true) | [▶ 传感器 · 0:48](media/matrix-sensors.mp4?raw=true) |
| :---: | :---: |
| [![MATRiX 1.6.0 R2 地图展示，从城市街道到月球表面](media/matrix-1.6.0-r2-maps.webp)](media/matrix-maps.mp4?raw=true) | [![MATRiX 1.6.0 R2 运动控制、四路鱼眼与行人激光雷达点云](media/matrix-1.6.0-r2-sensors.webp)](media/matrix-sensors.mp4?raw=true) |

## 核心优势

[![9 款机器人，35 张可选地图，MuJoCo 物理仿真目标频率 500 Hz](assets/platform-zh.svg)](Robots_and_Maps_CN.md)

- **运动控制**　在同一地形上对比内置控制器和[自定义控制器](Motion_Control_CN.md)，观察落脚和机身姿态的变化。
- **感知与定位**　用[四路鱼眼与双雷达](../examples/sensors/config_surround4_airy_calibration_approx.json)测试环视融合，或用 [MID360、IMU 与里程计](../examples/sensors/mid360_slam.json)验证 SLAM。
- **数据回放**　通过 [Zenoh](Sensor_and_Communication_CN.md) 传输带仿真时间戳的图像和点云，[回放同一段数据](Zenoh_Recording_CN.md)对比算法。消息兼容 ROS 2。

## 快速开始

<div align="center">

[**MATRiX 1.6.0 R2**](Release_Notes_CN.md "发布说明") · Linux x86_64 · Vulkan

[![下载 Linux 完整包，BOS 单文件，6.59 GB](assets/linux-zh.svg)](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz "下载 MATRiX 1.6.0 R2 Linux x86_64 完整包") [![GitHub Release 分卷下载，4 个分卷和 SHA256SUMS](assets/github-release-zh.svg)](https://github.com/zsibot/matrix/releases/tag/v1.6.0 "下载 4 个分卷和 SHA256SUMS")

[断点续传](Release_Download_CN.md#bos "继续下载 BOS 完整包") · [合并分卷](Release_Download_CN.md#github-release "合并 GitHub 的 4 个分卷") · [SHA-256 校验](Release_Download_CN.md#校验完整包)

</div>

任选一个来源下载，校验完整包后，在新目录中解压并启动。

```bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0 &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
```

在 **资源中心 → 检查更新** 下载 `House2World`。保留默认机器人 `xgb`，加载并应用 `config_default.json` 启用传感器，再进入地图。

[安装视频](https://www.bilibili.com/video/BV1vj4J67EPv/) · [依赖与断点续传](Release_Download_CN.md) · [首次运行与数据验证](Getting_Started_CN.md)

## 在线补丁

> [!IMPORTANT]
> **旧版无法下载地图？** 云服务迁移后，部分在线功能已失效。请[升级到最新版](https://github.com/zsibot/matrix/releases/latest)。

R2 已内置补丁 3，启动时自动检查更新。已有 1.6.0 可[原地更新](Release_Download_CN.md#在线补丁)，保留地图和配置。若没有 `update_latest.sh`，请先[安装更新器](Release_Download_CN.md#仅原版-160-需要首次接入)。1.5.x 请[安装到新目录](Release_Download_CN.md#从-15x-升级)。

## 文档导航

- **场景与机器人**　[模型与地图](Robots_and_Maps_CN.md) · [地图复用](Map_DLC_CN.md) · [自定义场景](Map_Startup_CN.md) · [控制与视角](Controller_Guide_CN.md)
- **传感器与数据**　[传感器方案](Sensor_Schemes_CN.md) · [点云投影](Lidar_Camera_Projection_CN.md) · [语义相机](Semantic_Camera_CN.md) · [Python 工具](Python_Tools_CN.md)
- **部署与排障**　[远程查看](pixelstreaming_tutorial.md) · [离线补丁与回滚](Release_Download_CN.md#离线安装与回滚) · [常见问题](FAQ_CN.md)

## 社区

[贡献指南](../CONTRIBUTING.md) · [提交问题](https://github.com/zsibot/matrix/issues) · [报告安全问题](../SECURITY.md) · [微信支持](../demo_gif/wechat.png)（备注 MATRiX）

<sub>致谢 · [MuJoCo](https://github.com/google-deepmind/mujoco) · [Unreal Engine](https://github.com/EpicGames/UnrealEngine) · [MuJoCo Unreal Engine Plugin](https://github.com/oneclicklabs/MuJoCo-Unreal-Engine-Plugin) · [CARLA](https://carla.org/)</sub>
