# 用命令启动地图和加载自己的场景

[English](Map_Startup.md) · [地图与 DLC](Map_DLC_CN.md)

适用版本为 MATRiX 1.5.0 Linux Shipping。以下命令都在发行包根目录执行。`-UeSimConfig` 选择启动配置，`startup.map` 和 `startup.map_bundle` 指定要进入的地图。`CustomWorld` 是加载 MuJoCo MJCF 场景的地图。

## 1. 安装地图并生成启动配置

把匹配 1.5.0 的 `House4WorldBundle.pak` 和 `CustomWorldBundle.pak` 放到 `DLC/`。如果文件在其他目录，将 `./DLC` 换成实际路径。

```bash
python3 Tools/install_local_dlc.py --list
python3 Tools/install_local_dlc.py --from-dir ./DLC House4World CustomWorld
```

从随包地图表读取完整包名，并基于默认配置生成两个启动文件。需要其他地图时，把它的 ID 加到命令的第一行。

```bash
python3 - House4World CustomWorld <<'PY'
import json
import sys
from pathlib import Path

catalogue = json.loads(Path("docs/MapDataTable_opensource.json").read_bytes())
maps = {row["map"]: row for row in catalogue["rows"]}
for map_id in sys.argv[1:]:
    if map_id not in maps:
        raise SystemExit(f"Unknown map: {map_id}. Use Tools/install_local_dlc.py --list.")
    row = maps[map_id]
    config = json.loads(Path("UeSim/Content/model/config/config.json").read_bytes())
    config["startup"] = {
        "version": 1,
        "auto_start": True,
        "map": row["map_package"],
        "map_bundle": row["mapbag"],
        "network": {"mode": 0},
    }
    path = Path(f"launch-{map_id}.json")
    path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(path)
PY
```

脚本会重新生成指定的 `launch-*.json`。需要已有的机器人或传感器配置时，把脚本中的源 JSON 路径改为自己的完整配置文件。`-UeSimConfig` 指向生成的完整 JSON 文件。

## 2. 直接进入已有地图

```bash
./UeSim.sh -UserDir="$PWD/UeSim" -UeSimConfig="$PWD/launch-House4World.json"
```

`-UserDir="$PWD/UeSim"` 让运行时从离线安装器使用的 `UeSim/Saved/` 读取地图和目录。`auto_start: true` 会跳过机器人设置界面，`network.mode: 0` 表示单机模式。地图和 DLC 包名以 `docs/MapDataTable_opensource.json` 为准。

![用命令直接进入 House4World，默认 XGB 机器人已出现在场景中](map-startup/house4-command.jpg)

## 3. 在 CustomWorld 加载带纹理的 XML 场景

[示例 XML](map-startup/example-yard.xml) 描述一个工业训练场。完整示例随 [BOS 基础包](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz) 提供。运行时保留 XML 和包内同级的 `textures/` 文件夹。地面、砖墙和防滑钢板使用 2K 实拍色图，MuJoCo 的几何体提供碰撞，Unreal 用材质、光照和阴影渲染场景。纹理来源见 [素材说明](map-startup/README.md)。

```bash
./UeSim.sh -UserDir="$PWD/UeSim" \
  -UeSimConfig="$PWD/launch-CustomWorld.json" \
  -CustomScene="$PWD/docs/map-startup/example-yard.xml" \
  -Windowed -ResX=1280 -ResY=720
```

画面上方出现 `Scene example-yard.xml loaded` 或对应中文提示，说明场景物体已生成。可以观察日光下的砖墙、钢板和混凝土，以及机器人与障碍投下的阴影。

![CustomWorld 加载带纹理的工业训练场，XGB 位于混凝土地面上](map-startup/example-yard-loaded.jpg)

省略 `-CustomScene` 时，`CustomWorld` 会显示下面的空场景和导入提示。退出后用上面的带参数命令启动，即可加载指定的 XML。

![空的 CustomWorld 上方显示拖入 MuJoCo 场景 XML 的提示](map-startup/customworld-empty.jpg)

## 4. 换成自己的场景

1. 复制示例 XML 和 `textures/` 到同一个新目录。先改 `worldbody` 里的物体位置或尺寸，保留 `z=0` 的可碰撞地面和机器人出生点附近的空地。
2. 替换贴图时，把自己的色图保存为 PNG，在 `asset/texture` 写相对路径。`material` 引用纹理，`geom` 再引用材质。打包给别人时，把 XML 和它引用的贴图、网格及 `include` 文件一并复制。
3. 将 `-CustomScene` 的值换成自己的 XML 的绝对路径，再运行同一条命令。路径中有空格时保留引号。

```bash
./UeSim.sh -UserDir="$PWD/UeSim" \
  -UeSimConfig="$PWD/launch-CustomWorld.json" \
  -CustomScene="$HOME/My Scenes/my-yard.xml"
```

`pos` 的三个数是米制的 `x y z` 坐标。箱体的 `size` 是三个方向的半尺寸，例如 `0.44 0.36 0.12` 对应 `0.88 × 0.72 × 0.24 m`。示例用 `texrepeat` 控制铺贴密度，用 `roughness` 和 `metallic` 调整表面在 Unreal 光照下的表现。MATRiX 对箱体逐面铺贴 2D 纹理，砖墙的竖直面也能保留图案。几何参数和资源格式见 [MuJoCo MJCF 参考](https://mujoco.readthedocs.io/en/stable/XMLreference.html#body-geom)。

如果进不了目标地图，核对 `-UserDir`、DLC 版本、`map` 和 `map_bundle`。如果进了 CustomWorld 但场景加载失败，核对 XML 的 `<mujoco>` 根节点、资源相对路径和 `worldbody` 中的几何体。
