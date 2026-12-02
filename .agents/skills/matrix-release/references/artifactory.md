# MATRiX 内部版 Artifactory

内部包文件名沿用 `MATRiX_v<版本>.tar.gz`。将部署提供的完整读端仓库 URL 配置为 `ARTIFACTORY_READ_ROOT`，完整写端仓库 URL 配置为 `ARTIFACTORY_WRITE_ROOT`。标准内部部署的读端使用 8081，写端使用 8082，以实际部署为准。两个根 URL 都应包含 Artifactory 仓库及发行目录。

## 下载旧模板

从环境读取 `ARTIFACTORY_TOKEN`。通过下载端读取同版型旧包，写入独立暂存目录。以下是 Bash 示例，`DIRECT_INTERFACE` 为已验证的实体网卡名或其本机 IPv4 地址。Windows 使用 `curl.exe` 与 `$env:` 变量。确认到读端和写端实际 IPv4 地址的路由经过该实体网卡，上传和回读均使用 `--noproxy '*'`。Linux 可用 `ip route get <服务器IPv4>`。Windows 可用 `Find-NetRoute -RemoteIPAddress <服务器IPv4>` 和 `Get-NetAdapter`。

```bash
OLD_ARTIFACT=MATRiX_v1.4.0.tar.gz
READ_ROOT="${ARTIFACTORY_READ_ROOT:?Set the Artifactory download root}"
curl -4 --noproxy '*' --interface "$DIRECT_INTERFACE" -fS -# \
  -H "Authorization: Bearer $ARTIFACTORY_TOKEN" \
  -D "$OLD_ARTIFACT.headers" -o "$OLD_ARTIFACT.part" "${READ_ROOT%/}/$OLD_ARTIFACT"
```

下载成功后核对 Artifactory 返回的 SHA-256 或对应校验文件。有可信校验值时不匹配就停用该下载。将暂存文件改名为正式的旧模板归档名，再交给 `stage_release.py prepare`。缺少服务器校验时，保留本地 SHA-256 和解包检查结果，并准确记录校验范围。

## 上传新内部版

从环境读取 `ARTIFACTORY_USER` 和 `ARTIFACTORY_PASSWORD`。保持 shell 跟踪、`curl -v` 和 `--trace` 关闭，日志中只保留脱敏后的 URL、状态和哈希。

PowerShell 使用 `curl.exe`，下载参数写成 `-H "Authorization: Bearer $env:ARTIFACTORY_TOKEN"`，上传参数写成 `-u "${env:ARTIFACTORY_USER}:${env:ARTIFACTORY_PASSWORD}"`。SHA-256 可用 `(Get-Content -LiteralPath "$artifact.sha256" -TotalCount 1).Split()[0]` 读取。`--interface` 可传前面核对过的本机 IPv4 地址。

先用读端的 Bearer token 检查目标。HTTP 404 表示目标缺失。目标存在且内容相同可复用。目标已存在但内容不同，先确认本次授权覆盖同名文件，下载并核验原文件作为回滚副本。其他 HTTP 错误先诊断。

```bash
ARTIFACT=MATRiX_v1.5.1.tar.gz
WRITE_ROOT="${ARTIFACTORY_WRITE_ROOT:?Set the Artifactory upload root}"
ARTIFACT_SHA256=$(awk 'NR == 1 { print $1 }' "$ARTIFACT.sha256")
curl -4 --noproxy '*' --interface "$DIRECT_INTERFACE" -fS -# \
  -u "$ARTIFACTORY_USER:$ARTIFACTORY_PASSWORD" -X PUT \
  -H "X-Checksum-Sha256: $ARTIFACT_SHA256" \
  "${WRITE_ROOT%/}/$ARTIFACT" -T "$ARTIFACT"
```

上传后从配置的读端回读同名文件。确认大小并比对下载端的 `X-Checksum-Sha256` 与本地 `.sha256`。没有可信哈希时，下载到另一临时文件做完整 SHA-256 比对。仓库支持 `.sha256` 下载时，优先回读 Artifactory 提供的校验值。发生超时或不明确的返回时先查目标现状，再决定重试。[JFrog 上传接口](https://docs.jfrog.com/artifactory/reference/deployArtifact) · [SHA-256 支持](https://docs.jfrog.com/installation/docs/sha-256-support)
