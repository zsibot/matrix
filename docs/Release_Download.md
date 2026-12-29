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

## Extract the archive

Use a fresh directory on a Linux desktop with a working Vulkan driver.

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0
~~~

## Online patches

Close the simulator. In the directory containing `UeSim.sh`, run this once to install **Patch 2** and enable startup checks. The download is about 19 MB for an unpatched installation. You’ll need `wget`, `zstd` and system Python 3.10+ with `cryptography`.

On Ubuntu, the packages are `wget`, `zstd` and `python3-cryptography`. Keep at least 1 GiB free for temporary files and rollback. Save the bootstrap script under the name shown below. The installer creates `update_latest.sh` itself.

~~~bash
wget -O matrix-setup-1.6.0.sh https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/update_latest.sh &&
  printf '%s  %s\n' 'b1dfa41d3318abc5fd7cfab73961114c1f8777bfb3f49b4532b1aceaf1fff6d8' 'matrix-setup-1.6.0.sh' | sha256sum -c - &&
  bash matrix-setup-1.6.0.sh
~~~

On later launches, **Update now** (立即更新) installs the signed patch and restarts the simulator. Choose **Later** (暂不更新) to continue to setup. You can also run `./update_latest.sh --check` to preview changes and `./update_latest.sh` to install them after closing the simulator.

Patch 2 includes Patch 1 and the [online map tool](Map_DLC.md). The product version stays at 1.6.0. Use `./update_latest.sh --check --json` to see the patch ID and download size. The current patch is `oss-160-2`. If the update service is unavailable, startup continues. Unattended and offscreen runs skip the dialog, as does `-NoPatchCheck`.

<details>
<summary>Startup prompt on a Linux installation with Patch 1 when Patch 2 became available</summary>

![Startup prompt on a Linux installation with Patch 1 when Patch 2 became available](releases/1.6.0-startup-update.png)

</details>

### Offline installation and rollback

For a machine without network access, transfer the [offline kit](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/MATRiX-OpenPatch-1.6.0.tar.gz) and [its checksum](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/MATRiX-OpenPatch-1.6.0.tar.gz.sha256) to `~/Downloads`. From the installation directory, verify and extract the kit, then run the included installer.

~~~bash
(cd "$HOME/Downloads" && sha256sum -c MATRiX-OpenPatch-1.6.0.tar.gz.sha256 &&
  tar -xzf MATRiX-OpenPatch-1.6.0.tar.gz) &&
  bash "$HOME/Downloads/MATRiX-OpenPatch-1.6.0/install.sh"
~~~

Keep `.matrix-patches/` for recovery. With the simulator closed, run `./update_latest.sh --rollback` to undo the last installation. Rolling all the way back to the original archive also removes the update tools. If a managed file has local edits, the installer stops to protect them.

## Start the simulator

~~~bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

On the setup screen, open **Resource center → Check for updates**. Select `House2World` under **Available**, click **Download selected**, then follow **Download tasks**. When installation finishes, return to setup and select the map. Keep the same `-UserDir` on later launches.

See [Map DLCs](Map_DLC.md) for map updates and [Getting started](Getting_Started.md) for robot and sensor settings. The client can notify you about a newer Base. Follow the release instructions to install it.

## Upgrade from 1.5.x

Install 1.6.0 separately. The old automatic update path and the 1.5.0 GitHub split archives do not deliver this version. Migrate your robot, sensor and network settings selectively. Keep the old installation for rollback.
