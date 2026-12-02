---
name: matrix-release
description: "组装、验收和发布 MATRiX/UeSim Linux 开源版或内部版。用于从同版型旧发行包保留 README、脚本和教程，替换 Unreal 打包产物，更新发行材料，以及使用 BOS 或 Artifactory 发布和核验。"
---

# MATRiX 发布

每个发行包以**同版型、同平台**的旧发行包为模板。把新的 Unreal 构建产物放进旧包的发行结构，按这次实际构建更新用户文档。内部版走 Artifactory，开源版走 BOS。

当前仓库提供技能。构建和 BOS 注册需要有权使用的 UeSim 工作区及其发布配置。已有 UAT 成品时可独立完成组包和归档核验。

## 选择发布输入

1. 从用户指令和项目工作台确定目标版本、版型、平台、构建配置、旧模板和交付范围。仅打包、验收或准备发布时输出本地成品。只有用户要求发布时才写远端。
2. 用户指定的旧模板优先。否则取同版型最近一次已发布的归档。开源原始模板如需回溯，可从 GitHub Releases 获取同版型旧包，核对 SHA-256 后使用。内部旧包通过 Artifactory 读口取得。两版分别组装。
3. 使用新的 Unreal/UAT 成品，核对实际构建配置、运行时版型、版本、下载根和配套地图清单。发行目录名称和 `RELEASE_BUILD.json` 本身不足以证明 UE 的实际版型。需要时用项目的 Base 发布报告和 UnrealPak 检查已打包的设置。

## 替换构建并维护材料

用 [scripts/stage_release.py](scripts/stage_release.py) 在独立目录中组装。支持 Python 3.12+、Linux 平铺包以及带 `Linux/` 的旧包。旧模板可为目录或 `.tar.gz`。

```text
python <skill>/scripts/stage_release.py prepare --template <old-base> --ue-stage <new-ue-stage> --output <new-stage> --edition opensource --version 1.5.1
python <skill>/scripts/stage_release.py seal --stage <new-stage> --archive MATRiX_v1.5.1_Linux_opensource.tar.gz
```

在 `prepare` 与 `seal` 之间更新发行材料。

- 整体替换 `Engine/`、`UeSim/` 和 UAT 清单。保留旧包布局及其发行材料。脚本会迁移旧启动器中可识别的 Linux 可执行文件路径。遇到自定义启动器时核对真实命令，保留用户原有入口。
- 如果旧归档包含目录符号链接，在 Linux 上解包并将链接指向的包内目录复制到原链接位置，使用这个独立目录作为模板。核对原有文档和脚本能继续通过相同相对路径访问。
- 保留 README、脚本、教程、示例和演示资源，逐项迁移当前版本、启动路径、下载地址、DLC 安装、传感器、运控和依赖说明。保留有用的历史说明并明确适用版本。旧包内有自有文件放在 `Engine/` 或 `UeSim/` 下时，先确认归属，再迁移需要保留的文件。
- 地图目录和清单从本次 DLC 产物重建。核对平台、版本、Base 指纹及地图包 SHA-256。开源版按公开目录打包并检查隐含的内部模型、地图、下载地址和凭据。使用项目的 `Packaging/dlc_tools.py release audit` 时先查看当前参数。
- 归档保留旧包的解压形式。默认归档有 `MATRiX_v<版本>/` 顶层目录。旧包原本直接解压到当前目录时用 `seal --archive-root flat`。生成 `.sha256` 校验文件。

## 验收与交付

- 核验归档布局、Linux 启动权限、脚本入口、文档相对链接和校验文件。对齐用户选定的版本与版型。用 `stage_release.py verify` 确认归档内容与验收目录一致。
- 在用户指定的测试机用实际 Linux 包启动。按任务所定范围实测地图、传感器、MuJoCo 和机器人运动。仅改发行材料时，核对运行时与 DLC 哈希并复测受影响的入口。记录通过范围、失败项和包的 SHA-256。
- 内部版读取 [references/artifactory.md](references/artifactory.md)。开源版读取 [references/bos.md](references/bos.md)。两条路径都先验证直连网卡和代理设置，再上传。已发布同名对象的替换须按本次授权和对应工作流处理。
- 发布后验证公开或授权下载端的实际对象、SHA-256、发行记录及任务涉及的资源索引。报告最终链接、版型、版本、验收情况和仍待确认的事项。
