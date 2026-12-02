# 机器人与地图

1.5.0 开源 Linux 版的默认机器人为 `xgb`。

[中文主页](README_CN.md) | [English](Robots_and_Maps.md)

本文说明 MATRiX 1.5.0 Linux 运行包。地图 DLC 必须与该版本及其 Unreal Engine 构建匹配。

## 机器人模型

| 模型标识 | MJCF 资产 | 内置运控 | 说明 |
|---|---:|---:|---|
| `go2` | 有 | 有 | 已实测内置站立和行走 |
| `go2w` | 有 | 以仿真内动作菜单为准 | Go2 轮足模型 |
| `xgb` | 有 | 有 | UI/协议中可能显示为 `xg`；支持跳跃动作 |
| `xg2` | 有 | 有 | 第二代 XG 四足模型 |
| `xgw` | 有 | 有 | XG 轮足版本 |
| `xgw2` | 有 | 有 | 第二代 XG 轮足模型 |
| `zgws` | 有 | 有 | 支持 Passive / Stand / Walk |
| `zgwt` | 有 | 有 | 支持 Passive / Stand / Walk |
| `zgwsarm` | 有 | 有 | UI 中可能显示为 `zgws_arm` |

模型标识需与 `mujoco_model` 指向的 MJCF 匹配。使用仿真内的动作菜单查看当前机型可用的运控动作。 [运控指南](Motion_Control_CN.md)

### 机器人预览

<table>
  <tr>
    <td align="center"><img src="../demo_gif/Robot/zsl-1.png" alt="xgb 机器人" width="280"/><br/><code>xgb</code></td>
    <td align="center"><img src="../demo_gif/Robot/zsl-1w.png" alt="xgw 机器人" width="280"/><br/><code>xgw</code></td>
  </tr>
  <tr>
    <td align="center"><img src="../demo_gif/Robot/zsm-1w.png" alt="zgws 机器人" width="280"/><br/><code>zgws</code></td>
    <td align="center"><img src="../demo_gif/Robot/go2.png" alt="go2 机器人" width="280"/><br/><code>go2</code></td>
  </tr>
  <tr>
    <td align="center"><img src="../demo_gif/Robot/go2w.png" alt="go2w 机器人" width="280"/><br/><code>go2w</code></td>
    <td></td>
  </tr>
</table>
## 31 张地图与 DLC

在资源中心选择并下载地图，或从 BOS 获取对应的 `.pak` 后用随包工具离线安装。查找 `Town10World`、`VeniceWorld`、`House4World` 等地图及其包名时，以本版目录为准。 [31 张地图表](MapDataTable_opensource.json) · [DLC 安装](Map_DLC_CN.md)

`CustomWorld` 支持用 `-CustomScene` 加载带纹理与碰撞的 MJCF 场景。 [图文教程](Map_Startup_CN.md)

## 地图预览

<table>
  <tr>
    <td><img src="../demo_gif/Maps/TOWN10.png" alt="Town10World" width="280"/><br/><code>Town10World</code></td>
    <td><img src="../demo_gif/Maps/VENICE.png" alt="VeniceWorld" width="280"/><br/><code>VeniceWorld</code></td>
  </tr>
  <tr>
    <td><img src="../demo_gif/Maps/YARD.png" alt="YardWorld" width="280"/><br/><code>YardWorld</code></td>
    <td><img src="../demo_gif/Maps/CROWD.png" alt="CrowdWorld" width="280"/><br/><code>CrowdWorld</code></td>
  </tr>
  <tr>
    <td><img src="../demo_gif/Maps/HOUSE.png" alt="HouseWorld" width="280"/><br/><code>HouseWorld</code></td>
    <td><img src="../demo_gif/Maps/OFFICE.png" alt="OfficeWorld" width="280"/><br/><code>OfficeWorld</code></td>
  </tr>
  <tr>
    <td><img src="../demo_gif/Maps/IROSFLAT2025.png" alt="IROSFlatWorld2025" width="280"/><br/><code>IROSFlatWorld2025</code></td>
    <td><img src="../demo_gif/Maps/IROSSLOP2025.png" alt="IROSSloppedWorld2025" width="280"/><br/><code>IROSSloppedWorld2025</code></td>
  </tr>
  <tr>
    <td><img src="../demo_gif/Maps/3DGS.png" alt="3DGSWorld" width="280"/><br/><code>3DGSWorld</code></td>
    <td><img src="../demo_gif/Maps/Moon.png" alt="MoonWorld" width="280"/><br/><code>MoonWorld</code></td>
  </tr>
</table>
