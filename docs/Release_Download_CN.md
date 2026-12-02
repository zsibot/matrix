# 下载 MATRiX 1.5.0 Linux 开源版

[中文主页](README_CN.md) · [English](Release_Download.md)

基础包为 Linux x86_64 Shipping（7.57 GB），使用 Unreal Engine 5.8.2 和 MuJoCo 4.0.1，在 Ubuntu 22.04.5 x86_64 上通过 Vulkan 验收。BOS 和 GitHub Release 提供同一个基础包，使用同一份 SHA-256。31 张地图 DLC 通过 BOS 独立分发。 [地图与 DLC](Map_DLC_CN.md) · [发布说明](Release_Notes_CN.md)

## 下载与断点续传

**BOS 完整包**。浏览器可以直接下载完整的 `.tar.gz`。用命令行下载时，重新运行同一条命令即可续传。

[下载 BOS 基础包](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz)

```bash
curl -fL -C - -o MATRiX_v1.5.0_Linux_opensource.tar.gz \
  http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz
```

## GitHub Release 分卷

打开 [GitHub Release v1.5.0](https://github.com/zsibot/matrix/releases/tag/v1.5.0)，将 `.part-001` 到 `.part-004` 下载到同一目录。从该目录运行下面的命令，按顺序合并为一个完整压缩包。

```bash
archive=MATRiX_v1.5.0_Linux_opensource.tar.gz
cat "$archive".part-{001..004} > "$archive"
```

## 解压和启动

在完整压缩包所在目录执行：

```bash
tar -xzf MATRiX_v1.5.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.5.0 && ./UeSim.sh
```

## 可选 SHA-256 校验

GitHub 分卷可在合并前通过 Release 中的 `SHA256SUMS` 逐个检查。将它和 4 个分卷放在同一目录，执行 `sha256sum -c SHA256SUMS`。

还可校验直接下载或合并后的完整包。将 [SHA-256 文件](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz.sha256) 放在压缩包旁边，在同一目录执行：

```bash
sha256sum -c MATRiX_v1.5.0_Linux_opensource.tar.gz.sha256
```

完整包的 SHA-256 为 `082d040d7dfa2548a8a06b6cd90c76f77fe4e09863b898c4ea418cfeedbf9e4b`。

升级时保留旧运行目录，按需迁移机器人、传感器和网络字段，并另行安装匹配的地图。 [快速上手](Getting_Started_CN.md) · [DLC 下载与离线安装](Map_DLC_CN.md) · [BOS 发布清单](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/release.json) · [版本元数据](releases/v1.5.0.json)
