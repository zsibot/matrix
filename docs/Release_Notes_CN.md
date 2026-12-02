# MATRiX 1.5.0 Linux 发布说明

本次开源发行版为 Linux x86_64 Shipping，使用 Unreal Engine 5.8.2 与 MuJoCo 4.0.1。基础包可通过 BOS 下载完整包，也可通过 GitHub Release 下载分卷。31 张地图 DLC 通过 BOS 独立分发。 [下载与 SHA-256 校验](Release_Download_CN.md) · [中文主页](README_CN.md)

## 1.5.0 新增与改进

- **从命令行直接进入指定地图。** 使用 `-UeSimConfig` 读取启动配置，按指定的机器人和传感器设置进入已安装的地图。教程演示如何为 `House4World` 和 `CustomWorld` 生成启动配置。 [命令行选图](Map_Startup_CN.md)
- **载入自定义 MJCF/XML 场景。** 启动 `CustomWorld` 时通过 `-CustomScene` 指定场景文件路径。基础包随附工业训练场示例、2K 实拍贴图和图文教程，演示如何替换素材和设置碰撞。 [自定义场景教程](Map_Startup_CN.md#3-在-customworld-加载带纹理的-xml-场景)
- **启动时在后台检查更新。** 程序直接进入设置。仅当检查成功且发现新版程序或已安装地图有更新时，显示简短提示。没有更新或检查失败时，启动流程照常继续。

## 修复

- **Linux 无窗口 Vulkan 稳定性。** 无窗口渲染会等待 GPU 完成当前帧再继续，修复复杂地图启动时退出以及相机、LiDAR 数据流中断的问题。

## 安装和升级

将基础包解压到新目录，从该目录运行 `./UeSim.sh`。保留旧安装备份，按需迁移机器人、传感器和网络设置。新版默认使用 `xgb` 并启用内置运控。采集数据前请先应用传感器方案。

在资源中心安装与 1.5.0 匹配的地图，也可以使用随包离线安装器核对基础包指纹及 DLC 文件大小和 SHA-256。随包 Python 工具覆盖传感器查看、运动控制、投影、录制和云台。 [地图 DLC](Map_DLC_CN.md) · [快速上手](Getting_Started_CN.md) · [Python 工具](Python_Tools_CN.md)
