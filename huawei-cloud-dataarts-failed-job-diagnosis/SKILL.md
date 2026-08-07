---
name: huawei-cloud-dataarts-failed-job-diagnosis
description: Diagnose one failed Huawei Cloud DataArts Studio batch-job instance from job_name and instance_id. Use for D-01 failed-instance diagnosis, failed-node localization, OBS log evidence review, root-cause classification, engine-boundary identification, and read-only recovery recommendations. Triggers include DataArts失败作业诊断, 诊断失败实例, 定位DataArts失败节点, 分析作业错误日志, and D-01.
---

# D-01 DataArts Studio 失败作业诊断

从单个失败实例定位失败节点、收集直接日志证据、判断引擎边界并给出恢复建议。仅执行 R0 读取和 R1 建议；禁止重跑、补数、解除依赖或任何云上写操作。

## Preconditions

- 要求 KooCLI 7.2.12+ 并加入 PATH。每次非 `--plan` 执行直接运行一次 `hcloud configure set --cli-lang=cn`；该配置全局生效且命令幂等，禁止读取旧值或在设置后检查 `language`。
- 要求环境 AK/SK 或通过 `--profile` 指定的 KooCLI profile。
- 要求默认 `~/.obsutilconfig` 存在且可读；输入、显式 KooCLI profile（如有）与 OBS endpoint 的 region 必须一致。
- OBS AK/SK 是加密密文，不读取、不解密、不比较。检查 `hcloud OBS` 配置时必须先提示用户运行以下命令，自行确认 AK/SK：

```bash
hcloud obs config -interactive
```

- 要求用户直接提供 `workspace_id`、`job_name` 和 `instance_id`；不得推导 workspace。
- 可选提供 `job_id`。当前 `ListJobInputOutputTables` 契约要求作业 ID；缺失时将表证据标为不完整。

## Platform Support

本 Skill 支持 macOS 与 Windows。Python 代码跨平台，不依赖 `grep`/`shell=True` 等 Unix 专属能力；OBS 配置文件以 Python 原生读取，不 shell out 到 `grep`。以下为两个平台的命令与路径差异，执行前请按所在平台适配：

| 项 | macOS / Linux | Windows |
|---|---|---|
| Python 解释器 | `python3` | `python`（`python3` 通常不存在） |
| 环境变量 | `export HUAWEICLOUD_SDK_AK=...` | CMD: `set HUAWEICLOUD_SDK_AK=...`；PowerShell: `$env:HUAWEICLOUD_SDK_AK="..."` |
| 多行命令续接 | `\` | CMD: `^`；PowerShell: `` ` ``（反引号） |
| OBS 配置文件路径 | `~/.obsutilconfig` | `%USERPROFILE%\.obsutilconfig`（即 `C:\Users\<用户>\.obsutilconfig`） |
| KooCLI 未安装报错 | `hcloud: command not found` | `'hcloud' is not recognized as an internal or external command` |

KooCLI（`hcloud`）需各自平台安装 7.2.12+ 并加入 PATH。Windows 上 `subprocess.run(["hcloud", ...])` 会自动解析 `hcloud.exe`，无需加后缀。所有子进程调用均显式 `encoding="utf-8"`，不受 Windows 中文 locale（GBK/cp936）影响。

## Run

先用 plan 模式核对只读执行链：

```bash
python3 scripts/diagnose_failed_job.py \
  --config templates/diagnosis-input.example.json \
  --plan
```

执行真实诊断：

```bash
python3 scripts/diagnose_failed_job.py \
  --config <config.json> \
  --executor koocli \
  --profile <profile> \
  --output <report.json>
```

`--executor` 仅接受 `koocli`。环境 AK/SK 与 profile 均缺失，或 OBS 配置/region 静态门失败时 exit 2。修复 OBS 配置时由用户手工执行 `hcloud OBS config -i=你的AK -k=你的SK -e=obs.<region>.myhuaweicloud.com`；本技能不自动修改配置。完整证据链 exit 0；任何核心证据缺失仍输出 partial 报告并 exit 3。

## Workflow

1. 校验配置，不从配置读取凭证。
2. `--plan` 模式直接输出计划，不修改本地 KooCLI 配置、不检测凭证、不调用云。
3. 非 plan 模式直接设置全局 `--cli-lang=cn`，不读取旧值、不做设置后确认。
4. 执行凭证门；通过后默认 `hcloud` 可用，不调用任何云业务接口进行可用性探测。
5. 在任何云调用前检查默认 `~/.obsutilconfig`，并比较输入、显式 profile（如有）与 OBS endpoint 的 region；不检查 AK/SK。
6. 调用 `DGC ShowJobInstance` 读取实例和节点。
7. 仅选择 `status=fail` 的节点；无失败节点时标记证据不完整。
8. 校验失败节点 `logPath` 是 bucket/object 均非空的 `obs://` URI，然后以参数数组执行 `hcloud OBS cat <logPath>`；不限制对象后缀。成功则解析日志；认证失败、拒绝访问、对象不存在、endpoint/region、网络和空正文按 D-01 SPEC 分类处理。
9. 在有 `job_id` 时读取输入输出表；首页超过 100 条时标记 truncated。
10. 结合节点类型与日志信号进行保守分类；证据不足时使用 `unknown`。
11. 按节点类型映射 `DLI`、`DWS`、`MRS`、`CDM` 或 `DataArtsStudio`，只标边界，不跨服务路由。
12. 输出固定 D-01 JSON 契约；所有 evidence 值先脱敏、日志摘录截断。

## Safety and Integrity

- 只允许 GET 和 `hcloud OBS cat` 对象读取。禁止调用名称含 Create、Update、Delete、Start、Stop、Retry、Restore、Run、Cancel、Import、Export 的操作。
- `hcloud configure set --cli-lang=cn` 是唯一允许自动执行的本地 KooCLI 配置写入；禁止使用 `hcloud configure show` 检查语言。
- 禁止调用 `DataArtsStudio.ListWorkspaces` 或任何其他云业务接口检查 hcloud 安装、可用性、凭证、网络、权限或连通性。凭证门通过后直接执行 `DGC.ShowJobInstance`；`ListWorkspaces` 任何目的均不得调用。
- `hcloud OBS config` 只作为用户修复提示，本技能不得自动执行。
- 使用无 shell 的 `grep -E -i -m 1` 参数数组只读取 OBS endpoint region；不得读取或输出 AK/SK 行或完整配置。
- `write_actions_executed` 必须恒为 `[]`。
- 不把原始 payload、AK、SK、token 或完整日志放入报告。
- 不因关键词命中而宣称确定根因；`summary.confidence` 仅在实例、失败节点、OBS 日志和表证据均完整时为 `evidence-backed`。
- KooCLI 不支持某 Operation 时必须在 `limitations` 中说明并 exit 3，不得伪造成功。

## Current KooCLI Compatibility

在 KooCLI 7.2.12 的本机能力元数据中，`DGC ShowJobInstance` 可用，`OBS ShowObject` 不可用。OBS 日志固定改走 `hcloud OBS cat`，该命令读取 `~/.obsutilconfig` 而非 KooCLI profile。`DataArtsStudio ListJobInputOutputTables` 若在当前 KooCLI 中不可用，表证据标为不完整并返回 partial/exit 3。
