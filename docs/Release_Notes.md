# MATRiX 1.5.0 Linux release notes

The open-source Linux x86_64 Shipping release uses Unreal Engine 5.8.2 and MuJoCo 4.0.1. Download the Base as a complete archive from BOS or as four parts from GitHub Release. The 31 map DLCs are available separately through BOS. [Downloads and SHA-256](Release_Download.md) · [README](../README.md)

## New in 1.5.0

- **Start a selected map from the command line.** Pass `-UeSimConfig` with a launch profile to enter an installed map using the specified robot and sensor settings. The guide shows how to generate profiles for `House4World` and `CustomWorld`. [Command-line guide](Map_Startup.md)
- **Load a custom MJCF/XML scene.** Start `CustomWorld` with `-CustomScene` and the path to your file. The Base ships with a sample industrial yard, 2K photographed textures, and screenshots explaining how to replace assets and define collisions. [Custom scene tutorial](Map_Startup.md#3-load-a-textured-scene-in-customworld)
- **Check for updates in the background.** Setup opens immediately. A compact notification appears when a successful check finds a newer runtime or an update for an installed map. Startup continues silently if no update is available or the check fails.

## Fixes

- **Linux offscreen Vulkan stability.** Offscreen rendering waits for the GPU to finish each frame before advancing. This addresses startup exits and interrupted camera and LiDAR streams on complex maps.

## Installing or upgrading

Extract the Base into a new directory and run `./UeSim.sh` from that directory. Keep the previous installation as a backup and migrate the robot, sensor, and network settings you need. For this release, the default robot is `xgb` with built-in motion control. Apply a sensor preset before collecting data.

Download matching maps in Resource Center or use the bundled offline installer, which verifies the Base fingerprint and the DLC file size and SHA-256. The Base also includes Python tools for sensor viewing, motion control, projection, recording, and gimbal control. [Map DLC guide](Map_DLC.md) · [Getting started](Getting_Started.md) · [Python tools](../Tools/README.md)
