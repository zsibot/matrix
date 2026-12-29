# MATRiX 1.6.0 Linux 发布说明

[下载与 SHA-256 校验](Release_Download_CN.md) · [中文主页](README_CN.md) · [English](Release_Notes.md)

本版为 Linux x86_64 Shipping 完整包，使用 Unreal Engine 5.8.2 和 MuJoCo 4.0.1，已合并历史修复，支持 35 张独立分发的地图。

## 在线补丁

1.6.0 R2 已集成[累积补丁 3](Release_Download_CN.md#在线补丁)，解压即可启动。补丁 3 修复了 Linux 资源中心下载地图时的证书加载问题，包含补丁 2 的批量地图更新工具和补丁 1 的程序签名校验、启动提示及回滚功能。已有 1.6.0 可增量升级，保留地图和配置。

## 1.6.0 更新内容

- 保持 Lumen 开启，减小室内静止画面暗部的帧间亮度波动。
- 优化多路鱼眼相机的图像读回与发布调度。
- 下载地址迁移至 BOS。可通过[资源中心](Map_DLC_CN.md)下载地图、检查更新。离线安装器同步了地图校验值。

## Linux Vulkan 实测

在配备 RTX 4080 Laptop GPU 的测试机上，House2World 四路鱼眼以每路 20 Hz 为目标连续采样 120 秒。与开源版 1.5.2 相比，每路平均输出从 9.99 Hz 升至 20.00 Hz，接收间隔 P99 从 156.59 ms 降至 78.49 ms。同期主窗口从 50.75 FPS 降至 27.20 FPS。另一次 ForestWorld 四路 RGB 测试未达到每路 15 Hz。实际结果随硬件、地图和传感器配置而异。

## 安装与升级

将[完整包](Release_Download_CN.md)解压到新目录，[复用校验通过的地图](Map_DLC_CN.md)。保留原安装目录用于回退，勿在此版本叠加 1.5.x 补丁。默认机器人为 `xgb`，已启用内置运控。详见[快速上手](Getting_Started_CN.md)和 [Python 工具](../Tools/README.md)。

## 1.5.0 新增与改进

- **从命令行直接进入指定地图。** 使用 `-UeSimConfig` 读取启动配置，按指定的机器人和传感器设置进入已安装的地图。教程演示如何为 `House4World` 和 `CustomWorld` 生成启动配置。 [命令行选图](Map_Startup_CN.md)
- **载入自定义 MJCF/XML 场景。** 启动 `CustomWorld` 时通过 `-CustomScene` 指定场景文件路径。基础包随附工业训练场示例、2K 实拍贴图和图文教程，演示如何替换素材和设置碰撞。 [自定义场景教程](Map_Startup_CN.md#3-在-customworld-加载带纹理的-xml-场景)
- **启动时在后台检查更新。** 程序直接进入设置。仅当检查成功且发现新版程序或已安装地图有更新时，显示简短提示。没有更新或检查失败时，启动流程照常继续。

### 1.5.0 修复

- **Linux 无窗口 Vulkan 稳定性。** 无窗口渲染会等待 GPU 完成当前帧再继续，修复复杂地图启动时退出以及相机、LiDAR 数据流中断的问题。
