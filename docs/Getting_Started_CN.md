# MATRiX 1.5.0 快速上手

[中文主页](README_CN.md) · [English](Getting_Started.md)

[观看全新 Linux 系统上的首次安装与启动教程（B 站）](https://www.bilibili.com/video/BV1vj4J67EPv/)。

## 1. 下载并启动

按照 [下载指南](Release_Download_CN.md) 下载并解压 Linux x86_64 基础包。在支持 Vulkan 的 Linux 桌面会话中进入解压后的 `MATRiX_v1.5.0` 目录。

```bash
./UeSim.sh -Windowed -ResX=1280 -ResY=720
```

程序直接进入设置。更新检查在后台进行，发现可用更新时会显示简短提示。

## 2. 选择机器人并安装地图

默认机器人为 `xgb`，内置运控已启用。在资源中心下载地图，或从 BOS 获取匹配的 `.pak` 后用随包工具离线安装。 [地图与 DLC](Map_DLC_CN.md)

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
