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

## 安装与启动

在支持 Vulkan 的 Linux 桌面环境中，将校验通过的完整包放到新目录并执行以下命令。

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0 &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

在设置界面打开**资源中心 → 检查更新**，在“可下载”中勾选 `House2World`，点击“下载所选”。在“下载任务”中确认安装完成后，返回设置界面选择地图。后续启动请沿用相同的 `-UserDir`。

地图更新见[地图与 DLC](Map_DLC_CN.md)，机器人和传感器配置见[首次启动指南](Getting_Started_CN.md)。客户端可提示有新版基础包，请按相应版本的发布说明安装。

## 从 1.5.x 升级

请单独安装 1.6.0。旧自动更新入口和 GitHub 上的 1.5.0 分卷都无法升级到此版本。按需迁移机器人、传感器和网络设置，保留旧目录用于回退。
