# MATRiX 1.6.0 快速上手

[中文主页](README_CN.md) · [English](Getting_Started.md)

[观看全新 Linux 系统上的首次安装与启动教程（B 站）](https://www.bilibili.com/video/BV1vj4J67EPv/)。

## 1. 下载并启动

按照 [下载指南](Release_Download_CN.md) 下载并解压 Linux x86_64 基础包。在支持 Vulkan 的 Linux 桌面会话中进入解压后的 `MATRiX_v1.6.0` 目录。

```bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim" -Windowed -ResX=1280 -ResY=720
```

R2 无需手动安装补丁。启动时自动检查程序更新，已是最新版时直接进入设置。已有 1.6.0 可[在原目录升级](Release_Download_CN.md#在线补丁)。1.5.x 用户请单独安装 1.6.0 R2。

## 2. 选择机器人并安装地图

默认机器人为 `xgb`，已启用内置运控。

在设置界面打开**资源中心 → 检查更新**，在“可下载”中勾选 `House2World`，点击“下载所选”。在“下载任务”中确认安装完成后，返回设置界面选择地图。后续启动请沿用相同的 `-UserDir`。

已安装地图的新版本会出现在“可更新”中。命令行和离线安装见[地图与 DLC](Map_DLC_CN.md)。

## 3. 启用并接收传感器数据

默认配置没有启用传感器。在设置中加载并应用 `config_default.json`，启用 IMU、里程计、GPS、RGB、深度和 Airy，也可以改用其他方案。完成设置并进入地图后即可接收数据。 [传感器方案](Sensor_Schemes_CN.md)

仿真运行后，从解压的基础包根目录启动随包的 Zenoh Python 工具。

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r Tools/requirements.txt
python3 Tools/zenoh_topic_monitor.py --key 'rt/**'
python3 Tools/zenoh_sensor_receiver.py --key 'rt/**'
```

## 4. 重复实验或换成自己的场景

把地图包路径和 DLC 包名写入启动配置，即可用命令直接进图。若要载入自己的 MJCF 场景，选择 `CustomWorld` 并传入 `-CustomScene`。 [命令行与自定义场景图文教程](Map_Startup_CN.md)

有可用 GPU 的远程会话或自动化任务可使用 `-vulkan -RenderOffScreen`。复现实验时保持启动配置和 DLC 版本一致。 [运动控制](Motion_Control_CN.md) · [Python 工具](Python_Tools_CN.md) · [LiDAR 相机投影](Lidar_Camera_Projection_CN.md)
