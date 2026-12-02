# Download MATRiX 1.5.0 for Linux

[README](../README.md) · [简体中文](Release_Download_CN.md)

The 7.57 GB open-source Base is a Linux x86_64 Shipping build with Unreal Engine 5.8.2 and MuJoCo 4.0.1. It was validated on Ubuntu 22.04.5 x86_64 with Vulkan. BOS and GitHub Release provide the same archive with the same SHA-256. The 31 map DLCs are available separately through BOS. [Map DLCs](Map_DLC.md) · [Release notes](Release_Notes.md)

## Download and resume

**BOS complete archive**. Download the full `.tar.gz` in your browser or use the command below. Run the same command again to resume an interrupted download.

[Download the BOS Base](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz)

```bash
curl -fL -C - -o MATRiX_v1.5.0_Linux_opensource.tar.gz \
  http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz
```

## GitHub Release parts

Open [GitHub Release v1.5.0](https://github.com/zsibot/matrix/releases/tag/v1.5.0) and download `.part-001` through `.part-004` into the same directory. Run the following commands from that directory to join the four parts in order.

```bash
archive=MATRiX_v1.5.0_Linux_opensource.tar.gz
cat "$archive".part-{001..004} > "$archive"
```

## Extract and start

Run these commands from the directory containing the complete archive:

```bash
tar -xzf MATRiX_v1.5.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.5.0 && ./UeSim.sh
```

## Optional SHA-256 verification

For the GitHub parts, save `SHA256SUMS` from the Release alongside all four parts and run `sha256sum -c SHA256SUMS` before joining them.

To verify the complete archive from either download path, place the [SHA-256 file](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/MATRiX_v1.5.0_Linux_opensource.tar.gz.sha256) next to the archive and run:

```bash
sha256sum -c MATRiX_v1.5.0_Linux_opensource.tar.gz.sha256
```

The complete archive SHA-256 is `082d040d7dfa2548a8a06b6cd90c76f77fe4e09863b898c4ea418cfeedbf9e4b`.

When upgrading, keep a backup of your old runtime, migrate the robot, sensor, and network settings you need, and install matching map DLCs. [Getting started](Getting_Started.md) · [Map DLC and offline installation](Map_DLC.md) · [BOS release manifest](http://39.96.31.125:18080/bos/matrix/1.5.0/Linux/release.json) · [Release metadata](releases/v1.5.0.json)
