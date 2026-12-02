# MATRiX 1.5.0 Zenoh 包围盒俯视

先运行包含 BBox 发布器的地图。使用安装了配套依赖的 Python 环境，在发行包根目录执行：

```bash
python3 Tools/runtime_tools.py bbox --connect tcp/127.0.0.1:7447
```

查看器默认连接本机 Zenoh 的 TCP 7447 端口，订阅 `rt/dynamicinfo`，在 XY 俯视图中显示目标位置、朝向、类别和速度。远程查看时将地址改成发布端或 Zenoh Router 的地址。用 `python3 Tools/runtime_tools.py bbox --help` 查看当前参数。依赖安装和相机叠加见 [Python 工具](Python_Tools_CN.md) · [鱼眼点云投影](Lidar_Fisheye_Projection_CN.md)。

## 坐标系

UeSim 发布的包围盒已经转换到 ROS FLU 世界坐标系，长度单位为米：

| 轴 | 正方向 | 二维窗口中的含义 |
|---|---|---|
| X | Forward，前 | 水平坐标轴 |
| Y | Left，左 | 垂直坐标轴 |
| Z | Up，上 | 2D 俯视图不显示高度 |

包围盒局部坐标也采用 FLU：

- 局部 `+X`：Actor 前方；
- 局部 `+Y`：Actor 左方；
- 局部 `+Z`：Actor 上方；
- `forward`：局部 `+X` 在 ROS 世界坐标中的单位方向；
- 二维局部左方向由 `(-forward.y, forward.x)` 计算。

UeSim 内部使用厘米和 Y 向右的坐标约定。`Actor BBox To JSON String` 在发布前已经完成：

```text
ROS.x =  UE.x × 0.01
ROS.y = -UE.y × 0.01
ROS.z =  UE.z × 0.01
```

因此接收脚本不要再次乘以 0.01，也不要再次对 Y 取反。否则会出现尺寸缩小 100 倍或左右镜像。

## JSON 消息格式

单个包围盒的标准字段如下：

| 字段 | 是否必需 | 含义 |
|---|---:|---|
| `coordinate_system` | 否 | UeSim 输出为 `ROS` |
| `unit` | 否 | UeSim 输出为 `m` |
| `center` | 是 | ROS 世界坐标中的中心点，单位 m |
| `extent` | 是 | 沿局部前、左、上三个轴的半尺寸，单位 m |
| `size` | 否 | 完整尺寸；缺省时由 `extent × 2` 计算 |
| `rotation` | 否 | ROS FLU 中的 pitch、yaw、roll，单位为度 |
| `forward` | 是 | Actor 前方向量；程序会将非零向量归一化 |
| `corners` | 是 | 8 个 ROS 世界坐标角点，每个角点包含 x/y/z |
| `label` / `name` / `id` | 否 | 显示名称，按该顺序选取 |

标准单目标示例：

```json
{
  "coordinate_system": "ROS",
  "unit": "m",
  "center": {"x": 10.0, "y": 2.0, "z": 0.75},
  "extent": {"x": 2.0, "y": 1.0, "z": 0.75},
  "size": {"x": 4.0, "y": 2.0, "z": 1.5},
  "rotation": {"pitch": 0.0, "yaw": 0.0, "roll": 0.0},
  "forward": {"x": 1.0, "y": 0.0, "z": 0.0},
  "corners": [
    {"x": 8.0, "y": 1.0, "z": 0.0},
    {"x": 12.0, "y": 1.0, "z": 0.0},
    {"x": 12.0, "y": 3.0, "z": 0.0},
    {"x": 8.0, "y": 3.0, "z": 0.0},
    {"x": 8.0, "y": 1.0, "z": 1.5},
    {"x": 12.0, "y": 1.0, "z": 1.5},
    {"x": 12.0, "y": 3.0, "z": 1.5},
    {"x": 8.0, "y": 3.0, "z": 1.5}
  ],
  "label": "vehicle_1"
}
```

随包查看器要求 `corners` 包含 8 个有效角点。

## 支持的消息封装形式

程序支持以下形式：

1. 直接发送单个包围盒对象；
2. 发送包围盒数组；
3. 使用 `bbox`、`bboxes`、`objects`、`actors`、`dynamicinfo` 或 `data` 作为外层字段；
4. 使用 Actor ID 作为外层 key；
5. 外层 Actor ID 对应的 value 是再次 JSON 编码后的字符串。

UeSim 当前常见的多目标双重编码形式如下：

```json
{
  "BP_Simple_Sedan26": "{\"center\":{...},\"extent\":{...},\"forward\":{...},\"corners\":[...]}"
}
```

上例中的 `...` 只用于说明封装层次，不是可直接发布的完整 JSON。解析器会解码内部字符串；若内部对象没有 `label`、`name` 或 `id`，会把外层 Actor ID 用作显示标签。

## 排查

- 窗口等待数据时，先确认地图正在发布包围盒，再核对 Zenoh 地址、订阅主题和消息频率。
- 收到消息但目标解析失败时，检查必需字段、数值和 8 个角点；如果有双重编码，检查内部 JSON 是否完整。
- 目标位置或尺度不对时，确认发布端提供 ROS FLU 坐标，长度使用米。
- 交互查看器需要桌面图形会话。可通过远程桌面在服务器上打开窗口。
