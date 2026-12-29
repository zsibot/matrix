# MATRiX 用户工具：从启动到采集数据

以下命令在已解压的 MATRiX 1.6.0 BOS 基础包中执行。 [BOS 下载与校验](../docs/Release_Download_CN.md)

适用于 Linux 发行包。所有命令都在包含 `UeSim.sh`、`UeSim/`、`Tools/` 的发行目录运行。
Python 工具不会替你开启传感器；先在仿真界面选择地图、机器人和传感器方案，再开始仿真。

在设置界面打开“资源中心”即可下载地图。批量更新已安装地图可使用仓库中的 [online_maps.py](online_maps.py)，命令与离线复用步骤见 [DLC 指南](../docs/Map_DLC_CN.md)。

## 先完成一次最小流程

```bash
./UeSim.sh
# 在另一个终端：查看工具清单、检查环境、发现实际发布的主题
python3 Tools/runtime_tools.py list
python3 Tools/runtime_tools.py doctor --tool sensors
python3 Tools/runtime_tools.py topics --connect tcp/127.0.0.1:7447 --key 'rt/**'
# 确认收到图像后查看；相机 key 以监控器输出为准
python3 Tools/runtime_tools.py sensors --connect tcp/127.0.0.1:7447 --key 'rt/front_camera/image/compressed'
```

GUI 工具需要桌面会话。Python 推荐 3.10+；可在单独虚拟环境中安装所需依赖：

```bash
python3 -m venv .venv-tools
source .venv-tools/bin/activate
python -m pip install -r Tools/requirements.txt
```

云台/天气面板和录制器还需要系统 `python3-tk`；若系统缺少 venv 模块，安装 `python3-venv`。
仅用 UDP 命令行控制无需安装上述绘图依赖。录制器的图像预览需要 Pillow，原始录制和回放不依赖 Pillow。

## 按目的选择工具

`runtime_tools.py` 只负责查找入口和转发参数，原来的 Python 文件仍可直接运行。
运行 `python3 Tools/runtime_tools.py <名称> --help` 查看该工具支持的参数。

| 目的 | 工具名称 | 原始入口 | 使用条件 |
|---|---|---|---|
| 查主题、接收 Hz | `topics` | `zenoh_topic_monitor.py` | 仿真正在发布数据 |
| 看 RGB/深度/红外/语义图/雷达 | `sensors` | `zenoh_sensor_receiver.py` | 对应传感器已启用 |
| 看 BBox 俯视图和速度 | `bbox` | `visualize_zenoh_bbox.py` | 收到 `rt/dynamicinfo` |
| BBox 叠到鱼眼图像、四路拼图 | `bbox-image` | `visualize_lidar_fisheye_projection.py` | 鱼眼图像、雷达、BBox、世界里程计 |
| 普通相机与雷达投影 | `projection` | `visualize_lidar_camera_projection.py` | 相机/雷达配置、外参一致 |
| 录制/回放 BBox、点云和图像 | `record` | `zenoh_bbox_lidar_recorder.py` | Tk 窗口；实时录制需 Zenoh |
| 云台命令/控制面板 | `gimbal` / `gimbal-ui` | `gimbal_udp_client.py` / `gimbal_udp_ui.py` | 场景有云台及 UDP 服务 |
| 天气查询/控制面板 | `weather` / `weather-ui` | `weather_client.py` / `weather_ui.py` | 地图包含 SimWeather 服务 |
| 生成车辆、行人或障碍物 | `spawn` | `send_spawn_udp.py` | 当前场景有生成协议接收器 |
| 发送 UDP JSON / MP3 | `voice` | `send_udp_voice.py` | 对应 UDP 接收和音频功能已启用 |

`bbox_motion.py`、`fisheye_surround_viewer.py`、`fisheye_bbox_overlay.py`、`zenoh_recording.py`
是依赖模块，无需单独运行，不能当作“多余脚本”删除。`weather_client.py` 既可作为命令行也供天气面板导入。
旧 `visualize_zenoh_bbox_2d.py` 的俯视用途由 `bbox` 提供，图像叠框请用 `bbox-image`。
地图制作、编辑器自动化、模型转换和特定开发机上的 SLAM 启动脚本不属于运行包工具。

## 连接地址、配置和主题

多数 Zenoh 工具使用 `--connect tcp/主机:端口`，天气工具使用 `--endpoint`，UDP 工具使用 `--host` / `--port`。
`7447` 是默认端口；创建/加入房间时可能分配独立端口。查看实例的
`UeSim/Saved/Instances/<实例>/config.json`，以 `robot.zenoh_router` 为准。
实例日志/目录也可能位于启动日志指定的 Saved 路径。`0.0.0.0` 是监听地址，连接本机时用 `127.0.0.1`。
远程连接用仿真主机 IP；工具自己不要再监听仿真已占用的 router 端口。

基础配置在 `UeSim/Content/model/config/config.json`，传感器预设在其 `sensors/` 子目录。
基础配置的 `robot.sensors` 可能为空，界面选用的方案及实例配置才决定实际发布内容。
监控器只列收到过样本的主题，空表首先检查是否进入仿真、传感器是否开启、是否连对实例。

## BBox 图像映射：不要选错入口

```bash
# 世界 XY 俯视图，独立绘图窗口
python3 Tools/runtime_tools.py bbox --connect tcp/127.0.0.1:7447
# 鱼眼：先离线检查四路配置、里程计和投影参数，再连接实际仿真
python3 Tools/runtime_tools.py bbox-image --check-only
python3 Tools/runtime_tools.py bbox-image --connect tcp/127.0.0.1:7447
# 单路鱼眼（名称须存在于选用的传感器方案）
python3 Tools/runtime_tools.py bbox-image --camera-name surround_front --lidar-name front_lidar
```

默认方案为 `UeSim/Content/model/config/sensors/config_surround4_airy_calibration_approx.json`。
这是工具读取的标定文件，运行上述命令不会自动切换仿真传感器。仿真端应选同一方案，或通过
`--sensor-config <实际方案.json>` 指定匹配文件；该入口支持 1～4 个已启用鱼眼相机。
默认叠加 `rt/dynamicinfo`，还需要同一 ROS 世界坐标系的里程计，通常为 `rt/odom`。
缺少里程计时没有有效世界位姿，工具不会画 BBox。查看器还需要方案中对应的雷达数据来配对图像。

BBox 消息目前无采样 Header，叠框使用里程计及接收时间近似对齐；快速运动和传输延迟仍可能造成误差。
这套鱼眼模型不能直接套给普通 RGB。当前 `projection` 入口对普通 RGB 叠雷达点，不提供普通 RGB 的 BBox 叠框。
详见 [鱼眼投影与 BBox 说明](../docs/Lidar_Fisheye_Projection_CN.md)。

## 传感器显示与投影

```bash
python3 Tools/runtime_tools.py sensors --key 'rt/front_depth/image/compressed' --stream-type depth
python3 Tools/runtime_tools.py sensors --key 'rt/**'
python3 Tools/runtime_tools.py projection --sensor-config UeSim/Content/model/config/sensors/config_data.json --check-only
```

多相机、多雷达时通过 `--camera-name` / `--lidar-name` 选定一对，先用 `--check-only` 验证配置。
普通 RGB 和鱼眼使用不同投影入口。相机/雷达 Header 配对不等于消除了扫描运动畸变。

## 录制、离线回放与重新发布

```bash
python3 Tools/runtime_tools.py record --connect tcp/127.0.0.1:7447
```

界面中先“开始读取”，再“开始录制”，结束录制后等待写盘完成。保存格式为 `.uesimrec`，保留原主题及消息字节。
默认主题只是起点，使用“发现主题”或监控器确认后，加入所需的相机、雷达、`rt/dynamicinfo` 与 `rt/odom`。
如果准备回放给鱼眼叠框工具，必须录齐各路图像、对应雷达、BBox 和世界里程计。
离线回放不需要仿真；勾选重新发布时须有 Zenoh router，并停止原来的同名主题发布以免混流。
这不是 ROS bag，也不会重建原仿真场景。详见 [录制与回放说明](../docs/Zenoh_Recording_CN.md)。

## 场景控制示例

```bash
python3 Tools/runtime_tools.py gimbal-ui --host 127.0.0.1 --port 8870
python3 Tools/runtime_tools.py weather --endpoint tcp/127.0.0.1:7447 --capabilities
python3 Tools/runtime_tools.py weather-ui --endpoint tcp/127.0.0.1:7447
python3 Tools/runtime_tools.py spawn --host 127.0.0.1 --port 8081 --type car --position 10
python3 Tools/runtime_tools.py voice voice /路径/语音.mp3 --host 127.0.0.1 --port 8868 --dry-run
```

最后一个命令只检查 MP3 分片，不发送；去掉 `--dry-run` 才会发送。UDP 端口须与场景接收器一致，
不能由“脚本发送成功”推断场景已经执行。生成接口取决于场景蓝图；天气能力以服务返回结果为准。
云台和生成协议见[云台协议](../docs/Camera_Gimbal_UDP_JSON_Protocol_CN.md)、[生成协议](../docs/Advanced_Configuration_CN.md)。

## 遇到问题按此顺序检查

1. `doctor --tool <工具>`：依赖和文件完整性；可加 `--connect tcp/127.0.0.1:实际端口` 检查 TCP。
2. `topics`：是否有消息及频率；无消息先检查端口、运行状态和传感器方案。
3. `--check-only`：检查传感器名称、标定和里程计；通过只表示配置可解析，不证明实时数据齐全。
4. 图像正常而无框：检查 `rt/dynamicinfo`、世界里程计及位姿/时间有效期；俯视图可用于先排查 BBox 数据。
5. FPS 下降：阅读主日志的 BBox/传感器性能输出，并使用已发布的 `20261121.1` 程序性能补丁。

主日志通常在 `UeSim/Saved/Logs/UeSim.log`。本工具补充包只更新脚本与说明，不包含原生程序性能修复。
