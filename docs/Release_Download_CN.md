# 下载 MATRiX 1.6.0 Linux 版

[中文主页](README_CN.md) · [English](Release_Download.md) · [发布说明](Release_Notes_CN.md)

Linux x86_64 Shipping 完整包共 **6,592,360,473 字节**，内含仿真程序和 Python 工具。可按需选择 [35 张地图](MapDataTable_opensource.json)，也可[复用匹配的 PAK](Map_DLC_CN.md)。已有压缩包的用户可直接[校验完整包](#校验完整包)。

## 下载与断点续传

[直接下载完整包](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz)，或运行下方命令。中断后在原目录重复执行即可续传。开源版已开放匿名只读下载，可跳过包内旧说明中的授权步骤。[版本元数据](releases/v1.6.0.json) 包含地图清单快照和校验值。

~~~bash
wget -c https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz
~~~

## 校验完整包

在压缩包所在目录运行下列命令，确认输出 `OK` 后再解压。

~~~bash
printf '%s  %s\n' '4efbb5f844171e3870fda615240c3d90b6e56a41e27ddebe614f2ad724348223' 'MATRiX_v1.6.0_Linux_opensource.tar.gz' | sha256sum -c -
~~~

## 解压完整包

在支持 Vulkan 的 Linux 桌面环境中，将校验通过的完整包放到新目录并执行以下命令。

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0
~~~

## 在线补丁

退出模拟器后，在包含 `UeSim.sh` 的安装目录运行以下命令。首次安装 **补丁 2** 约需下载 19 MB，完成后客户端会在启动时自动检查更新。需要 `wget`、`zstd` 和系统 Python 3.10 及以上版本（含 `cryptography`）。

Ubuntu 对应软件包为 `wget`、`zstd`、`python3-cryptography`。请预留至少 1 GiB 用于安装和回滚。引导脚本请按下方命令另存为 `matrix-setup-1.6.0.sh`，安装器会自行创建 `update_latest.sh`。

~~~bash
wget -O matrix-setup-1.6.0.sh https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/update_latest.sh &&
  printf '%s  %s\n' 'b1dfa41d3318abc5fd7cfab73961114c1f8777bfb3f49b4532b1aceaf1fff6d8' 'matrix-setup-1.6.0.sh' | sha256sum -c - &&
  bash matrix-setup-1.6.0.sh
~~~

后续启动时，若有新补丁，选择“立即更新”会校验签名、安装并自动重启。选择“暂不更新”即可进入设置。也可运行 `./update_latest.sh --check` 查看变更，退出程序后执行 `./update_latest.sh` 安装。

补丁 2 包含补丁 1 和[在线地图工具](Map_DLC_CN.md)。主版本仍显示 1.6.0，可用 `./update_latest.sh --check --json` 查看补丁编号和下载量。当前编号为 `oss-160-2`。无法连接服务时客户端会继续启动。无人值守、离屏运行或指定 `-NoPatchCheck` 时跳过启动提示。

<details>
<summary>补丁 1 用户启动时收到补丁 2 的提示</summary>

![补丁 1 用户启动时收到补丁 2 的提示](releases/1.6.0-startup-update.png)

</details>

### 离线安装与回滚

若目标机器无法联网，将[离线补丁](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/MATRiX-OpenPatch-1.6.0.tar.gz)及[校验文件](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/MATRiX-OpenPatch-1.6.0.tar.gz.sha256)放到 `~/Downloads`。在安装目录中执行以下命令，校验、解压并安装。

~~~bash
(cd "$HOME/Downloads" && sha256sum -c MATRiX-OpenPatch-1.6.0.tar.gz.sha256 &&
  tar -xzf MATRiX-OpenPatch-1.6.0.tar.gz) &&
  bash "$HOME/Downloads/MATRiX-OpenPatch-1.6.0/install.sh"
~~~

请保留 `.matrix-patches/` 以便恢复。关闭模拟器后运行 `./update_latest.sh --rollback` 可撤销上一次安装。若直接退回到最初的 1.6.0，更新工具也会被撤销。安装器发现受管文件有本地改动时会停止，避免覆盖。

## 启动模拟器

~~~bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

在设置界面打开**资源中心 → 检查更新**，在“可下载”中勾选 `House2World`，点击“下载所选”。在“下载任务”中确认安装完成后，返回设置界面选择地图。后续启动请沿用相同的 `-UserDir`。

地图更新见[地图与 DLC](Map_DLC_CN.md)，机器人和传感器配置见[首次启动指南](Getting_Started_CN.md)。客户端可提示有新版基础包，请按相应版本的发布说明安装。

## 从 1.5.x 升级

请单独安装 1.6.0。旧自动更新入口和 GitHub 上的 1.5.0 分卷都无法升级到此版本。按需迁移机器人、传感器和网络设置，保留旧目录用于回退。
