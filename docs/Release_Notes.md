# MATRiX 1.6.0 Linux release notes

[Downloads and SHA-256](Release_Download.md) · [README](../README.md) · [简体中文](Release_Notes_CN.md)

This full Linux x86_64 Shipping release uses Unreal Engine 5.8.2 and MuJoCo 4.0.1. It includes previous fixes and supports 35 separately distributed maps.

## Online patches

1.6.0 R2 includes [cumulative Patch 3](Release_Download.md#online-patches) and runs directly after extraction. Patch 3 fixes certificate loading for Linux map downloads, keeps the batch map updater from Patch 2 and includes the signed updates, startup prompt and rollback from Patch 1. Existing 1.6.0 installations can update in place and retain maps and settings.

## Changes in 1.6.0

- Reduced frame-to-frame brightness variation in dark areas of stationary indoor views with Lumen enabled.
- Improved camera readback and scheduling for simultaneous fisheye streams.
- Moved downloads to BOS. Use the [Resource center](Map_DLC.md) to download maps and check for updates. The offline installer includes refreshed map checksums.

## Linux Vulkan test

In a 120-second House2World test with four fisheye cameras targeting 20 Hz, the mean per camera rose from 9.99 Hz on 1.5.2 to 20.00 Hz on 1.6.0. The 99th percentile of the intervals between received frames fell from 156.59 to 78.49 ms. The main window dropped from 50.75 to 27.20 FPS. These results are specific to an RTX 4080 Laptop GPU. Four RGB cameras in ForestWorld stayed below 15 Hz per camera in a separate test.

## Install or upgrade

Use the [full archive](Release_Download.md) in a fresh directory and [reuse verified maps](Map_DLC.md). Keep the previous installation for rollback. Do not apply 1.5.x patches to this release. The default robot is `xgb` with built-in motion control. See [Getting started](Getting_Started.md) and [Python tools](../Tools/README.md).

## New in 1.5.0

- **Start a selected map from the command line.** Pass `-UeSimConfig` with a launch profile to enter an installed map using the specified robot and sensor settings. The guide shows how to generate profiles for `House4World` and `CustomWorld`. [Command-line guide](Map_Startup.md)
- **Load a custom MJCF/XML scene.** Start `CustomWorld` with `-CustomScene` and the path to your file. The Base ships with a sample industrial yard, 2K photographed textures, and screenshots explaining how to replace assets and define collisions. [Custom scene tutorial](Map_Startup.md#3-load-a-textured-scene-in-customworld)
- **Check for updates in the background.** Setup opens immediately. A compact notification appears when a successful check finds a newer runtime or an update for an installed map. Startup continues silently if no update is available or the check fails.

### Fixes in 1.5.0

- **Linux offscreen Vulkan stability.** Offscreen rendering waits for the GPU to finish each frame before advancing. This addresses startup exits and interrupted camera and LiDAR streams on complex maps.
