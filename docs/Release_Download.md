# Download MATRiX 1.6.0 R2 for Linux

[README](../README.md) · [简体中文](Release_Download_CN.md) · [Release notes](Release_Notes.md)

The Linux x86_64 Shipping archive is **6,592,507,326 bytes**. It includes Patch 3, startup checks and Python tools. [Download any of the 35 maps](MapDataTable_opensource.json) or [reuse matching maps](Map_DLC.md). Already on 1.6.0? Skip to [online patches](#online-patches).

## Download and resume

Choose one source. BOS offers a single archive. The four parts from [GitHub Release](#github-release) produce the same archive when joined.

### BOS

[Download R2 from BOS](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz) or run the following command in an empty directory. Repeat it there to resume an interrupted R2 download. The Base and maps are public. See [release metadata](releases/v1.6.0.json) for the checksums.

~~~bash
wget -c https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/revisions/2/MATRiX_v1.6.0_Linux_opensource.tar.gz
~~~

R2 and the original archive share a filename. Keep them in separate directories. To finish a partial download of the original, use the [original URL](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz) and [matching checksum](https://zskj-infra.bj.bcebos.com/matrix/1.6.0/Linux/MATRiX_v1.6.0_Linux_opensource.tar.gz.sha256).

### GitHub Release

Download these five files from the [1.6.0 R2 release](https://github.com/zsibot/matrix/releases/tag/v1.6.0) into one empty directory. Keep their original names. GitHub’s automatic `Source code` archives do not include the simulator.

[Part 001](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-001) · [Part 002](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-002) · [Part 003](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-003) · [Part 004](https://github.com/zsibot/matrix/releases/download/v1.6.0/MATRiX_v1.6.0_Linux_opensource.tar.gz.part-004) · [SHA256SUMS](https://github.com/zsibot/matrix/releases/download/v1.6.0/SHA256SUMS)

In that directory, use Bash to verify and join all four parts in order. Allow 6.59 GB of extra space for the archive. The command will not overwrite an existing archive.

~~~bash
archive=MATRiX_v1.6.0_Linux_opensource.tar.gz
sha256sum -c SHA256SUMS &&
  (set -C && cat "$archive".part-{001..004} > "$archive")
~~~

If a part fails verification, download that part again and retry. After joining, follow the same verification and extraction steps as for BOS.

## Verify the archive

Run this check from the directory containing the archive. Continue only if it prints `OK`.

~~~bash
printf '%s  %s\n' 'ea99d9c7595708127f36f3576a94f59e82310e139712a74da0e94e9740153d9a' 'MATRiX_v1.6.0_Linux_opensource.tar.gz' | sha256sum -c -
~~~

## Extract the archive

Use a Linux desktop with Vulkan. The updater needs system Python 3.10 or later, `cryptography` and `zstd`. On Ubuntu, install `python3-cryptography`, `zstd` and `ca-certificates`.

Extract to a new directory. With R2, go straight to [Start the simulator](#start-the-simulator). No initial update is needed.

~~~bash
tar -xzf MATRiX_v1.6.0_Linux_opensource.tar.gz &&
  cd MATRiX_v1.6.0
~~~

## Online patches

The product version stays at 1.6.0. R2 includes `oss-160-3`, which fixes certificate loading for Linux map downloads and keeps the [map updater](Map_DLC.md).

| Current installation | Action | Download for Patch 3 |
|---|---|---:|
| 1.6.0 R2 or Patch 3 | Launch normally | 0 B |
| Patch 2 | Launch and choose **Update now** | About 8.54 MB |
| Patch 1 | Launch and choose **Update now** | About 8.55 MB |
| Original 1.6.0 without `update_latest.sh` | Complete the one-time setup below | About 19.38 MB |

The simulator checks for updates at startup. If you are up to date, it opens setup directly. When a patch is available, choose **Update now** (立即更新) to verify, install and restart, or **Later** (暂不更新) to continue to setup.

After closing the simulator, you can also run `./update_latest.sh --check` to preview changes or `./update_latest.sh` to install them. Use `./update_latest.sh --check --json` for the patch ID and download size. If the service is unavailable, startup continues. Unattended and offscreen runs skip the dialog, as does `-NoPatchCheck`.

<details>
<summary>Startup prompt for Patch 3 on a Linux installation running Patch 2</summary>

![Startup prompt for Patch 3 on a Linux installation running Patch 2](releases/1.6.0-startup-update.png)

</details>

### One-time setup for the original 1.6.0 only

Close the simulator and run this in the directory containing `UeSim.sh`. Install `wget` and the dependencies above. Leave at least 1 GiB free for installation and rollback. Save the bootstrap script under the name shown here. The installer creates `update_latest.sh`.

~~~bash
wget -O matrix-setup-1.6.0.sh https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/update_latest.sh &&
  printf '%s  %s\n' 'b1dfa41d3318abc5fd7cfab73961114c1f8777bfb3f49b4532b1aceaf1fff6d8' 'matrix-setup-1.6.0.sh' | sha256sum -c - &&
  bash matrix-setup-1.6.0.sh
~~~

### Offline installation and rollback

For a machine without network access, transfer the [offline kit](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/kits/3/MATRiX-OpenPatch-1.6.0.tar.gz) and [its checksum](https://zskj-infra.bj.bcebos.com/matrix/deployment/opensource/Linux/v1.6.0/kits/3/MATRiX-OpenPatch-1.6.0.tar.gz.sha256) to `~/Downloads`. From the installation directory, verify and extract the kit, then run the included installer.

~~~bash
(cd "$HOME/Downloads" && sha256sum -c MATRiX-OpenPatch-1.6.0.tar.gz.sha256 &&
  tar -xzf MATRiX-OpenPatch-1.6.0.tar.gz) &&
  bash "$HOME/Downloads/MATRiX-OpenPatch-1.6.0/install.sh"
~~~

Patch 3 is part of the R2 Base. Only updates you install on top of R2 can be rolled back. Keep `.matrix-patches/` for recovery. With the simulator closed, run `./update_latest.sh --rollback` to undo the last installation. Rolling all the way back to the original archive also removes the update tools. If a managed file has local edits, the installer stops to protect them.

## Start the simulator

~~~bash
./UeSim.sh -vulkan -UserDir="$PWD/UeSim"
~~~

On the setup screen, open **Resource center → Check for updates**. Select `House2World` under **Available**, click **Download selected**, then follow **Download tasks**. When installation finishes, return to setup and select the map. Keep the same `-UserDir` on later launches.

See [Map DLCs](Map_DLC.md) for map updates and [Getting started](Getting_Started.md) for robot and sensor settings. The client can notify you about a newer Base. Follow the release instructions to install it.

## Upgrade from 1.5.x

Install 1.6.0 separately. The old automatic update path and the 1.5.0 GitHub split archives do not deliver this version. Migrate your robot, sensor and network settings selectively. Keep the old installation for rollback.
