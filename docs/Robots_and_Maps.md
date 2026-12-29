# Robots and Maps

The 1.6.0 open-source Linux edition uses `xgb` as its default robot.

[README](../README.md) | [中文](Robots_and_Maps_CN.md)

This page describes the MATRiX 1.6.0 Linux release. DLCs must match this release and its Unreal Engine build.

## Robot models

| Model key | MJCF assets | Embedded motion core | Notes |
|---|---:|---:|---|
| `go2` | Yes | Yes | Built-in stand and walk verified |
| `go2w` | Yes | See in-game actions | Wheeled Go2 model |
| `xgb` | Yes | Yes | UI/protocol label may appear as `xg`; supports jump actions |
| `xg2` | Yes | Yes | Second XG quadruped |
| `xgw` | Yes | Yes | Wheeled XG variant |
| `xgw2` | Yes | Yes | Second wheeled XG variant |
| `zgws` | Yes | Yes | Embedded Passive / Stand / Walk |
| `zgwt` | Yes | Yes | Embedded Passive / Stand / Walk |
| `zgwsarm` | Yes | Yes | UI label may appear as `zgws_arm` |

The model key must match the MJCF selected by `mujoco_model`. Check the in-game action menu for the active model. [Motion control](Motion_Control.md)

### Robot previews

<table>
  <tr>
    <td align="center"><img src="../demo_gif/Robot/zsl-1.png" alt="xgb robot" width="280"/><br/><code>xgb</code></td>
    <td align="center"><img src="../demo_gif/Robot/zsl-1w.png" alt="xgw robot" width="280"/><br/><code>xgw</code></td>
  </tr>
  <tr>
    <td align="center"><img src="../demo_gif/Robot/zsm-1w.png" alt="zgws robot" width="280"/><br/><code>zgws</code></td>
    <td align="center"><img src="../demo_gif/Robot/go2.png" alt="go2 robot" width="280"/><br/><code>go2</code></td>
  </tr>
  <tr>
    <td align="center"><img src="../demo_gif/Robot/go2w.png" alt="go2w robot" width="280"/><br/><code>go2w</code></td>
    <td></td>
  </tr>
</table>
## Maps and DLC

Use the bundled installer to add maps downloaded from BOS or saved locally. The release catalogue lists the 35 map IDs and matching bundle names, including `Town10World`, `VeniceWorld` and `House4World`. [Map table](MapDataTable_opensource.json) · [DLC installation](Map_DLC.md)

In `CustomWorld`, use `-CustomScene` to load an MJCF scene with textures and collisions. [Tutorial and example](Map_Startup.md)

## Map previews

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
