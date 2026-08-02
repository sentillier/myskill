---
name: huawei-cloud-dataarts-failed-job-diagnosis
description: Diagnose one failed Huawei Cloud DataArts Studio batch-job instance from job_name and instance_id. Use for D-01 failed-instance diagnosis, failed-node localization, OBS log evidence review, root-cause classification, engine-boundary identification, and read-only recovery recommendations. Triggers include DataArts失败作业诊断, 诊断失败实例, 定位DataArts失败节点, 分析作业错误日志, and D-01.
---

# D-01 DataArts Studio 失败作业诊断

从单个失败实例定位失败节点、收集直接日志证据、判断引擎边界并给出恢复建议。仅执行 R0 读取和 R1 建议；禁止重跑、补数、解除依赖或任何云上写操作。

## Preconditions

- 要求 KooCLI 7.2.12+，并设置 `hcloud configure set --cli-lang=cn`。
- 要求环境 AK/SK 或通过 `--profile` 指定的 KooCLI profile。
- 要求用户直接提供 `workspace_id`、`job_name` 和 `instance_id`；不得推导 workspace。
- 可选提供 `job_id`。当前 `ListJobInputOutputTables` 契约要求作业 ID；缺失时将表证据标为不完整。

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

`--executor` 仅接受 `koocli`。环境 AK/SK 与 profile 均缺失时 exit 2。完整证据链 exit 0；任何核心证据缺失仍输出 partial 报告并 exit 3。

## Workflow

1. 校验配置，不从配置读取凭证。
2. 在非 plan 模式执行凭证门。
3. 调用 `DGC ShowJobInstance` 读取实例和节点。
4. 仅选择 `status=fail` 的节点；无失败节点时标记证据不完整。
5. 从失败节点 `logPath` 解析 OBS bucket/object，调用只读日志适配器。
6. 在有 `job_id` 时读取输入输出表；首页超过 100 条时标记 truncated。
7. 结合节点类型与日志信号进行保守分类；证据不足时使用 `unknown`。
8. 按节点类型映射 `DLI`、`DWS`、`MRS`、`CDM` 或 `DataArtsStudio`，只标边界，不跨服务路由。
9. 输出固定 D-01 JSON 契约；所有 evidence 值先脱敏、日志摘录截断。

## Safety and Integrity

- 只允许 GET/对象下载。禁止调用名称含 Create、Update、Delete、Start、Stop、Retry、Restore、Run、Cancel、Import、Export 的操作。
- `write_actions_executed` 必须恒为 `[]`。
- 不把原始 payload、AK、SK、token 或完整日志放入报告。
- 不因关键词命中而宣称确定根因；`summary.confidence` 仅在实例、失败节点、OBS 日志和表证据均完整时为 `evidence-backed`。
- KooCLI 不支持某 Operation 时必须在 `limitations` 中说明并 exit 3，不得伪造成功。

## Current KooCLI Compatibility

在 KooCLI 7.2.12 的本机能力元数据中，`DGC ShowJobInstance` 可用，而 `DataArtsStudio ListJobInputOutputTables` 与 `OBS ShowObject` 不可用。代码保留这两个只读适配器以便离线测试和未来版本启用；当前真实执行预期会对相应缺口返回 partial/exit 3。

