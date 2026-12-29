# MATRiX 1.6.0 地图与 DLC

[中文主页](README_CN.md) · [English](Map_DLC.md) · [命令行选图与 XML 场景](Map_Startup_CN.md)

Linux 基础包支持 [35 张可选地图](MapDataTable_opensource.json)。地图表中的 `map` 是地图 ID，`mapbag` 是文件名去掉扩展名后的部分。例如，`House2World` 对应 `House2WorldBundle.pak`。

## 在客户端内下载和更新

1. 按[下载指南](Release_Download_CN.md)安装基础包，用 `./UeSim.sh -vulkan -UserDir="$PWD/UeSim"` 启动。在设置界面打开“资源中心”，点击“检查更新”。无需登录或填写服务器地址。
2. 在“可下载”中勾选地图，点击“下载所选”。在“下载任务”中查看进度或重试失败的任务。
3. 安装完成后返回设置界面选图。后续启动沿用相同的用户目录。已安装地图的新修订会出现在“可更新”中。若地图已加载，请按客户端提示重启。

在线地图保存在 `UeSim/Saved/Packages/map/<ID>/<revision>/`。地图和基础包分别更新。看到新版基础包提示时，请按对应的[发布说明](Release_Notes_CN.md)安装。

## 可选的命令行更新工具

先关闭客户端。1.6.0 R2 和[补丁 2 及以上](Release_Download_CN.md#在线补丁)均包含 `Tools/online_maps.py`。使用原版 1.6.0 时也可将 [online_maps.py](../Tools/online_maps.py) 单独保存到安装目录的 `Tools/` 下。使用 Python 3.10 或更高版本，在安装目录执行以下命令。

~~~bash
python3 -I Tools/online_maps.py --check
python3 -I Tools/online_maps.py House2World
python3 -I Tools/online_maps.py --updates --verify --dry-run
python3 -I Tools/online_maps.py --updates --verify
~~~

第一条命令列出在线兼容地图并检查基础包版本，第二条安装一张地图。后两条先预览、再更新或修复已登记的地图，并校验 SHA-256。下载中断后重复原命令即可续传。若要按在线清单复用本地文件，可运行 `python3 -I Tools/online_maps.py --from-dir ./DLC House2World`。

## 随包下载工具与离线安装器

随包下载工具使用发行时的地图快照，将文件保存到 `DLC/`。离线安装器再将地图安装到本地目录。请先关闭客户端，在发行目录下执行以下命令。

~~~bash
./download_maps.sh --list
./download_maps.sh House2World &&
  python3 -I Tools/install_local_dlc.py --from-dir ./DLC House2World &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

## 复用已有地图

把示例路径改为已有 PAK 所在目录。安装器可离线校验基础包指纹、地图文件大小和 SHA-256。后续启动时请沿用相同的 `-UserDir`。

~~~bash
python3 -I Tools/install_local_dlc.py --list
python3 -I Tools/install_local_dlc.py --from-dir /path/to/old/UeSim/Saved/DLCs House2World &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

安装器会将兼容的开源版地图复制到 `UeSim/Saved/DLCs/`，并更新 `UeSim/Saved/MapLists/`。本版校验清单已同步 HospitalWorld、ResidenceWorld、EarthquakeHospitalWorld 和 EarthquakeResidenceWorld 的新修订。旧文件校验失败时，只需重新下载对应地图。

加载自定义 MJCF 场景请使用 CustomWorld，见[启动教程](Map_Startup_CN.md)。3DGSWorld 提供模板，显示实际扫描场景需要另备点云文件。
