# MATRiX 开源版 BOS

使用项目 `Packaging/release_cli.py` 和 BOS 模式 `MATRIX_BOS_RELEASE=1`。公开根、存储桶和访问密钥沿用项目配置与环境。保存实际发布返回的下载地址。

## 新发行版本

1. 先构建本地 Base 和本次选定的公开 DLC。现有工作台里已有相同的未发布记录时复用。使用 CLI 新建时用 `pipeline --build-only --version <version> --edition opensource --platform Linux --config Shipping`。记录产物目录里的 release ID。`pipeline` 加了 `--build-only` 才适合在验收前运行。
2. 用该记录的**新** Base 作为 `--ue-stage`，默认位于 `Saved/Packaging/WebToolBOS/releases/<release-id>/base`，自定义状态目录时从其中的 `releases/` 查找。用用户指定的开源旧包作为 `--template`。更新发行材料，再执行 `seal` 和验收。开源包可使用 `MATRiX_v<版本>_Linux_opensource.tar.gz`，实际以该版本发行入口为准。BOS 仍使用这个记录中已核对过的 DLC。
3. 对普通 BOS 记录用 [scripts/bos_release.py](../scripts/bos_release.py) 安装验收过的 Base 和归档。本地操作会保留此前的工作台 Base。注册过程核对归档内容及 PAK 兼容性。签名渠道使用项目现有打包、签名和发布流程。

```text
python <skill>/scripts/bos_release.py register --repo <uesim> --release <release-id> --stage <accepted-stage> --archive <accepted-tar.gz>
python <skill>/scripts/bos_release.py publish --repo <uesim> --release <release-id> --interface WLAN
```

发布命令将官方 `release_cli.py publish` 绑定到指定实体网卡，通过已有 BOS 分片和断点续传，最后写入 `release.json`。Windows 使用网卡接口索引和源 IPv4 绑定。Linux 指定实体网卡名，例如 `wlan0`，脚本通过设备绑定执行直连，不应在绑定失败后移除参数继续上传。上传前还有其他发布任务时，避免共用同一个发布记录。

## 覆盖已经发布的文件

正常发布拒绝覆盖已发布对象。如果用户明确要求保留原 URL 并替换同版本内容，先读取当前开放下载和发布清单，核对目标版型、版本、文件名与旧哈希。准备并验证可回滚的旧包。先将新包作为分片暂存对象上传并验明内容，再使用 BOS 服务端分片复制或项目已验证的更新流程切换原下载对象。随后切换 `.sha256` 和 `release.json`，保留原 DLC 记录和可用索引。检查工作台记录与最终公开下载一致。失败时从已验证副本恢复，未确认现状前避免重复覆盖。普通注册脚本只操作未发布记录。

## 公开回读

核对 `release.json` 的 `base_distribution`、公开归档的大小、校验文件和分段下载。启用了资源中心 V2 时，检查 `v2/opensource/Linux/index.json` 及实际地图列表。线上只有 Base 可下载时，应分别报告 Base 与资源索引的状态。
