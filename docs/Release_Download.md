# Download MATRiX 1.6.0 for Linux

[README](../README.md) · [简体中文](Release_Download_CN.md) · [Release notes](Release_Notes.md)

The Linux x86_64 Shipping archive is **6,592,360,473 bytes**. It includes the simulator and Python tools. Choose from [35 optional maps](MapDataTable_opensource.json) or [reuse a matching PAK](Map_DLC.md). If you already have the archive, [verify it](#verify-the-archive) and skip the download.

## Download and resume

[Download the Base](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz) directly from BOS, or run the command below. Repeat it in the same directory to resume an interrupted transfer. The open-source release is publicly readable. You can skip the access request in the bundled release notes. See [release metadata](releases/v1.6.0.json) for the catalogue snapshot and checksums.

~~~bash
wget -c https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz
~~~

## Verify the archive

Run this check from the directory containing the archive. Continue only if it prints `OK`.

~~~bash
printf '%s  %s\n' '4efbb5f844171e3870fda615240c3d90b6e56a41e27ddebe614f2ad724348223' 'MATRiX_v1.6.0_Linux_opensource.tar.gz' | sha256sum -c -
~~~

## Install and start

Use a fresh directory on a Linux desktop with a working Vulkan driver.

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0 &&
  ./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

On the setup screen, open **Resource center → Check for updates**. Select `House2World` under **Available**, click **Download selected**, then follow **Download tasks**. When installation finishes, return to setup and select the map. Keep the same `-UserDir` on later launches.

See [Map DLCs](Map_DLC.md) for map updates and [Getting started](Getting_Started.md) for robot and sensor settings. The client can notify you about a newer Base. Follow the release instructions to install it.

## Upgrade from 1.5.x

Install 1.6.0 separately. The old automatic update path and the 1.5.0 GitHub split archives do not deliver this version. Migrate your robot, sensor and network settings selectively. Keep the old installation for rollback.
