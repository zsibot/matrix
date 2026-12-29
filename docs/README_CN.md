<div align="center">

[English](../README.md) · **简体中文**

# MATRiX

**结合 Unreal Engine 渲染与 MuJoCo 物理的高保真机器人仿真平台。**

**[下载 MATRiX 原版（Linux）](#快速开始 "查看 Linux x86_64 下载方式和启动命令")** · [核心优势](#核心优势) · [仿真演示](#仿真演示) · [文档导航](#文档导航)

</div>

> [!TIP]
> **[在线体验 MATRiX Flash 网页版 ↗](https://matrix-flash.genisomai.com/ "在浏览器中打开仿真器，无需下载 Linux 安装包")** · 无需安装，使用中国大陆手机号登录即用。
>
> 网页版通过 WebAssembly 运行 MuJoCo，使用 WebGPU 渲染。你可以在浏览器中搭建场景、与物体交互，并测试内置或自定义的机器人控制器。

<p align="center">
  <img src="../demo_gif/Forest.png" alt="MATRiX Linux 原版中的四足机器人与森林步道" width="800"/><br/>
  <sub>MATRiX Linux 原版 · 使用 Unreal Engine 渲染的森林场景</sub>
</p>

## 快速开始

**MATRiX 1.6.0 Linux 开源版（x86_64）** · Shipping · 基础包 6.59 GB · 35 张可选地图 · [发布说明](Release_Notes_CN.md)

**[下载 Linux 完整包](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz)** · [断点续传与 SHA-256 校验](Release_Download_CN.md) · [在线下载或复用地图](Map_DLC_CN.md)

已安装 1.6.0 的用户可直接[启用在线补丁](#在线补丁)，保留现有地图，省去重新下载 6.59 GB 完整包。

完整包和 35 张地图均可免登录下载。首次安装或从 1.5.x 升级时，请将 1.6.0 解压到新目录。

<details>
<summary>BOS 完整包地址与 SHA-256</summary>

~~~text
https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz
SHA-256  4efbb5f844171e3870fda615240c3d90b6e56a41e27ddebe614f2ad724348223
~~~

</details>

**[视频教程 · 在全新的 Linux 系统上首次安装并使用 MATRiX（B 站）](https://www.bilibili.com/video/BV1vj4J67EPv/)**

在支持 Vulkan 的 Linux 桌面环境中，进入已校验的压缩包所在目录。

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0
~~~

### 在线补丁

退出模拟器后，在包含 `UeSim.sh` 的安装目录运行以下命令。首次安装 **补丁 2** 约需下载 19 MB，完成后客户端会在启动时自动检查更新。需要 `wget`、`zstd` 和系统 Python 3.10 及以上版本（含 `cryptography`）。

~~~bash
wget -O matrix-setup-1.6.0.sh https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/update_latest.sh &&
  printf '%s  %s\n' 'b1dfa41d3318abc5fd7cfab73961114c1f8777bfb3f49b4532b1aceaf1fff6d8' 'matrix-setup-1.6.0.sh' | sha256sum -c - &&
  bash matrix-setup-1.6.0.sh
~~~

后续启动时，若有新补丁，选择“立即更新”会校验签名、安装并自动重启。选择“暂不更新”即可进入设置。也可运行 `./update_latest.sh --check` 查看变更，退出程序后执行 `./update_latest.sh` 安装。 [离线安装、校验与回滚](Release_Download_CN.md#在线补丁)

### 启动与选图

~~~bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

在设置界面打开**资源中心 → 检查更新**，在“可下载”中勾选 `House2World`，点击“下载所选”。在“下载任务”中确认安装完成后，返回设置界面选择地图。后续启动请沿用相同的 `-UserDir`。

默认机器人为 `xgb`，已启用内置运控。采集数据前，请先应用 `config_default.json` 或其他传感器方案。

[首次启动指南](Getting_Started_CN.md) · [断点续传](Release_Download_CN.md#下载与断点续传) · [版本元数据](releases/v1.6.0.json)

## 核心优势

在一套流程里加载 MJCF/XML 机器人、配置虚拟传感器、接入运动控制，再通过 Zenoh 将兼容 ROS 2 的数据交给感知、定位和导航算法。核心仿真器可独立运行，ROS 2 按需接入。

| 能力 | 用途 |
|---|---|
| **高保真场景与接触物理** | Unreal Engine 渲染材质、光照与相机画面，MuJoCo 计算机器人动力学、地形接触和碰撞，可在同一场景中验证感知和运动控制。 |
| **运行时接入机器人** | 直接加载 MJCF/XML，用 JSON 配置初始位姿、传感器、话题和控制模式。切换机器人或实验配置时可复用同一套仿真程序。 |
| **高频物理仿真与灵活运控** | 独立 MuJoCo 仿真线程默认以 500 Hz 为目标频率。支持的机型可直接使用内置运控，也可通过共享内存模拟硬件接口接入外部控制器。 [运控指南](Motion_Control_CN.md) |
| **可标定、可同步的感知仿真** | 支持 RGB、语义、红外、GPU 深度、全景和鱼眼相机，以及 LiDAR、IMU、GPS 和里程计。可配置镜头标定与畸变、相机与 LiDAR 的触发时序，以及 LiDAR 扫描时序和运动畸变。 [传感器方案](Sensor_Schemes_CN.md) |
| **通过 Zenoh 使用兼容 ROS 2 的数据** | 以 CDR 编码发布压缩图像、`PointCloud2` 等消息，支持配置话题并使用统一的仿真时间戳。仿真器可独立运行，ROS 2 桥接按需接入。 [传感器与通信](Sensor_and_Communication_CN.md) |
| **可扩展场景与远程演示** | 可按需安装城市、室内、自然地形及高斯泼溅场景，也能用 MJCF 定义自己的几何体、碰撞和贴图。通过 Pixel Streaming 2 可在浏览器中查看仿真。 [地图预览](Robots_and_Maps_CN.md#地图预览) · [自定义场景](Map_Startup_CN.md) · [远程查看指南](pixelstreaming_tutorial.md) |
| **面向开发和回归测试的工具** | 随包工具覆盖话题监控、传感器查看、点云与包围盒投影、数据录制回放，以及云台和运控接口联调。 [Python 工具](Python_Tools_CN.md) |

MATRiX 适用于感知、SLAM、传感器融合、合成数据采集和机器人运动控制开发。可复用的启动配置和 Vulkan 无窗口渲染便于开展控制器回归及多场景重复实验。

## 仿真演示

<p align="center">
  <img src="../demo_gif/demo.gif" alt="MATRiX 中选择机器人并在不同场景中运行仿真的演示" width="640"/><br/>
  <sub>平台演示 · 机器人选择与多场景仿真</sub>
</p>

<table>
  <tr>
    <td align="center">
      <img src="../demo_gif/Town10.gif" alt="四足机器人沿 Town10 城市街道移动" width="360"/><br/>
      <sub>Town10 · 城市街道中的机器人运动</sub>
    </td>
    <td align="center">
      <img src="../demo_gif/Venice.gif" alt="Venice 仿真同时展示 RGB、深度与点云视图" width="360"/><br/>
      <sub>Venice · RGB、深度与点云可视化</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="../demo_gif/whmap.gif" alt="机器人在阳光和阴影交错的仓库中移动" width="360"/><br/>
      <sub>仓库 · 室内光照与阴影</sub>
    </td>
    <td align="center">
      <img src="../demo_gif/Yardmap.gif" alt="四足机器人在庭院台阶附近移动" width="360"/><br/>
      <sub>庭院 · 台阶附近的足式运动</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="../demo_gif/rviz2.png" alt="RViz 显示仿真相机画面和三维点云" width="360"/><br/>
      <sub>RViz · 相机与 LiDAR 数据</sub>
    </td>
    <td align="center">
      <img src="map-startup/example-yard-loaded.jpg" alt="机器人位于带砖墙、混凝土和钢板贴图的自定义场景中" width="360"/><br/>
      <sub>CustomWorld · 导入带材质与碰撞的 MJCF 场景</sub>
    </td>
  </tr>
</table>

## 文档导航

| 主题 | 文档 |
|---|---|
| 下载和升级 | [BOS 下载与校验](Release_Download_CN.md) · [1.6.0 发布说明](Release_Notes_CN.md) |
| 配置和启动 | [上手指南](Getting_Started_CN.md) · [高级配置](Advanced_Configuration_CN.md) |
| 机器人和地图 | [机器人与地图](Robots_and_Maps_CN.md) · [DLC 安装](Map_DLC_CN.md) · [命令行选图与自定义场景](Map_Startup_CN.md) |
| 仿真数据 | [传感器方案](Sensor_Schemes_CN.md) · [传感器与 Zenoh](Sensor_and_Communication_CN.md) · [LiDAR 相机投影](Lidar_Camera_Projection_CN.md) |
| 运控和工具 | [运动控制](Motion_Control_CN.md) · [Python 工具](Python_Tools_CN.md) · [常见问题](FAQ_CN.md) |

GitHub 仓库维护公开文档、示例和配套工具。Linux 仿真程序、Engine 和机器人模型由 BOS 基础包交付。

## 社区

<img src="../demo_gif/wechat.png" alt="GENISOM AI 微信助手二维码" width="180"/>

扫码添加 XinQi Robo，备注 MATRiX 获取仿真使用支持。贡献与问题反馈见 [CONTRIBUTING.md](../CONTRIBUTING.md) 和 [SECURITY.md](../SECURITY.md)。
