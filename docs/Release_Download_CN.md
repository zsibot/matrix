# 下载 MATRiX 1.6.0 R2 Linux 版

[中文主页](README_CN.md) · [English](Release_Download.md) · [发布说明](Release_Notes_CN.md)

Linux x86_64 Shipping 完整包共 **6,592,507,326 字节**，已包含补丁 3、启动更新检查和 Python 工具。可按需下载 [35 张地图](MapDataTable_opensource.json) 或[复用已有地图](Map_DLC_CN.md)。已安装 1.6.0 可直接查看[在线补丁](#在线补丁)。

## 下载与断点续传

任选一个下载源即可。BOS 提供单个完整包，[GitHub Release](#github-release) 提供 4 个分卷，合并后与 BOS 完整包相同。

### BOS

[从 BOS 下载 R2 完整包](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz)，或在空目录运行以下命令。下载中断时，在同一目录重新执行即可续传。完整包和地图均可免登录下载。校验值见[版本元数据](releases/v1.6.0.json)。

~~~bash
wget -c https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz
~~~

R2 与原版文件名相同，请分目录保存。原版未完成的下载请继续使用[原地址](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz)和[原版校验文件](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz.sha256)。

### GitHub Release

将 [1.6.0 R2 发布页](https://github.com/zsibot/matrix/releases/tag/v1.6.0) 的以下 5 个文件下载到同一个空目录。请保留原文件名。GitHub 自动生成的 `Source code` 压缩包不含仿真器。

[分卷 001](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-001) · [分卷 002](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-002) · [分卷 003](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-003) · [分卷 004](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-004) · [SHA256SUMS](https://github.com/zsibot/matrix/releases/download/v1.6.0/SHA256SUMS)

在该目录用 Bash 校验 4 个分卷并按顺序合并。请额外预留 6.59 GB 用于生成完整包。命令会保留同名的已有文件。

~~~bash
archive=MATRiX_v1.6.0_Linux_opensource.tar.gz
sha256sum -c SHA256SUMS &&
  (set -C && cat "$archive".part-{001..004} > "$archive")
~~~

如某个分卷校验失败，重新下载该分卷后再执行。合并后，与 BOS 下载的完整包使用相同的校验和解压步骤。

## 校验完整包

在压缩包所在目录运行下列命令，确认输出 `OK` 后再解压。

~~~bash
printf '%s  %s\n' 'ea99d9c7595708127f36f3576a94f59e82310e139712a74da0e94e9740153d9a' 'MATRiX_v1.6.0_Linux_opensource.tar.gz' | sha256sum -c -
~~~

## 解压完整包

请使用支持 Vulkan 的 Linux 桌面。更新器需要系统 Python 3.10 或更新版本、`cryptography` 和 `zstd`。Ubuntu 可安装 `python3-cryptography`、`zstd` 和 `ca-certificates`。

请解压到新目录。R2 解压后即可[启动模拟器](#启动模拟器)，无需执行首次更新命令。

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0
~~~

## 在线补丁

主版本仍为 1.6.0。R2 内置 `oss-160-3`，修复了 Linux 资源中心下载地图时的证书加载问题，并保留[地图更新工具](Map_DLC_CN.md)。

| 当前安装 | 操作 | 升至补丁 3 的下载量 |
|---|---|---:|
| 1.6.0 R2 或补丁 3 | 直接启动 | 0 B |
| 补丁 2 | 启动后选择“立即更新” | 约 8.54 MB |
| 补丁 1 | 启动后选择“立即更新” | 约 8.55 MB |
| 原版 1.6.0，安装目录没有 `update_latest.sh` | 按下方说明接入一次 | 约 19.38 MB |

启动时客户端自动检查更新。已是最新版时直接进入设置。有新补丁时，选择“立即更新”会校验签名、安装并自动重启，选择“暂不更新”可继续进入设置。

也可在退出程序后运行 `./update_latest.sh --check` 查看更新，运行 `./update_latest.sh` 安装。使用 `./update_latest.sh --check --json` 查看补丁编号和下载量。无法连接更新服务时仍可启动。无人值守、离屏运行或指定 `-NoPatchCheck` 时跳过弹窗。

<details>
<summary>补丁 2 客户端启动时收到补丁 3 的提示</summary>

![补丁 2 客户端启动时收到补丁 3 的提示](releases/1.6.0-startup-update.png)

</details>

### 仅原版 1.6.0 需要首次接入

退出模拟器，在含 `UeSim.sh` 的安装目录执行。请安装 `wget` 和上文所列依赖，并预留至少 1 GiB 用于安装和回滚。请按下方文件名保存引导脚本，安装器会创建 `update_latest.sh`。

~~~bash
wget -O matrix-setup-1.6.0.sh https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/update_latest.sh &&
  printf '%s  %s\n' 'b1dfa41d3318abc5fd7cfab73961114c1f8777bfb3f49b4532b1aceaf1fff6d8' 'matrix-setup-1.6.0.sh' | sha256sum -c - &&
  bash matrix-setup-1.6.0.sh
~~~

### 离线安装与回滚

若目标机器无法联网，将[离线补丁](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/kits/3/MATRiX-OpenPatch-1.6.0.tar.gz)及[校验文件](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/kits/3/MATRiX-OpenPatch-1.6.0.tar.gz.sha256)放到 `~/Downloads`。在安装目录中执行以下命令，校验、解压并安装。

~~~bash
(cd "$HOME/Downloads" && sha256sum -c MATRiX-OpenPatch-1.6.0.tar.gz.sha256 &&
  tar -xzf MATRiX-OpenPatch-1.6.0.tar.gz) &&
  bash "$HOME/Downloads/MATRiX-OpenPatch-1.6.0/install.sh"
~~~

R2 自带的补丁 3 属于完整包基线，只有后续安装的补丁可回滚。请保留 `.matrix-patches/` 以便恢复。关闭模拟器后运行 `./update_latest.sh --rollback` 可撤销上一次安装。若直接退回到最初的 1.6.0，更新工具也会被撤销。安装器发现受管文件有本地改动时会停止，避免覆盖。

## 启动模拟器

~~~bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

在设置界面打开**资源中心 → 检查更新**，在“可下载”中勾选 `House2World`，点击“下载所选”。在“下载任务”中确认安装完成后，返回设置界面选择地图。后续启动请沿用相同的 `-UserDir`。

地图更新见[地图与 DLC](Map_DLC_CN.md)，机器人和传感器配置见[首次启动指南](Getting_Started_CN.md)。客户端可提示有新版基础包，请按相应版本的发布说明安装。

## 从 1.5.x 升级

请单独安装 1.6.0。旧自动更新入口和 GitHub 上的 1.5.0 分卷都无法升级到此版本。按需迁移机器人、传感器和网络设置，保留旧目录用于回退。
