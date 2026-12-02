# MATRiX 1.5.0 地图与 DLC

[中文主页](README_CN.md) · [English](Map_DLC.md) · [命令行选图与 XML 场景](Map_Startup_CN.md)

Linux Shipping 基础包和 31 张地图独立分发。资源中心读取 BOS 地图索引。离线安装时，随包工具会核对基础包指纹、地图大小和 SHA-256。

[BOS 地图索引](http://39.96.31.125:18080/bos/matrix/v2/opensource/Linux/index.json) · [BOS 发布清单](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/release.json) · [31 张地图及对应包名](MapDataTable_opensource.json)

## 在资源中心安装

启动仿真，进入资源中心。选择需要的地图，等待下载完成和地图可用，再进入地图。如果曾指定 `-UserDir`，后续启动也使用同一目录。

## 从 BOS 下载并离线安装

先退出仿真，再在解压后的 1.5.0 基础包根目录执行。以下例子安装 `CustomWorld` 和 `House4World`。

```bash
mkdir -p DLC
bos='http://39.96.31.125:18080/bos/matrix/1.5.0/Linux'
curl -fL -C - -o DLC/CustomWorldBundle.pak "$bos/CustomWorldBundle.pak" &&
  curl -fL -C - -o DLC/House4WorldBundle.pak "$bos/House4WorldBundle.pak" &&
  python3 Tools/install_local_dlc.py --from-dir ./DLC CustomWorld House4World &&
  ./UeSim.sh -UserDir="$PWD/UeSim"
```

换用其他地图时，在[地图表](MapDataTable_opensource.json)中找到对应条目，用 `mapbag` 加 `.pak` 作为下载文件名，把 `map` 字段传给安装工具。工具将地图写入 `UeSim/Saved/DLCs/`，本地目录写入 `UeSim/Saved/MapLists/`。启动时显式指定 `-UserDir`，让 Linux Shipping 从这些目录读取地图。

需要重复启动同一实验时，可用 `-UeSimConfig` 直接选图。在 `CustomWorld` 可载入自己的 MJCF 场景。 [图文教程和示例](Map_Startup_CN.md)
