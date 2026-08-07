---
name: huawei-cloud-bigdata-failed-job-inspection
description: >-
  Read-only I-01 inspection of failed, abnormal, and long-running Huawei Cloud
  DataArts, MRS, and CDM jobs. Use whenever the user requests
  failed-job inspection or job health checks. Triggers include: 巡检失败作业,
  今天有哪些任务失败, 全域失败作业巡检, 大数据作业日报, DataArts巡检, MRS作业巡检.
---

# I-01 全域失败作业巡检

## Overview

在指定时间窗口内，跨 DataArts Studio 数据开发、MRS、CDM 三个服务发现失败、异常、取消、长期运行、长期等待的作业，归一化为统一异常清单，并给出向诊断场景（D-01 / D-04 / D-06）的路由建议。**不执行任何重跑、停止、取消、强制成功或资源变更。**

## Scope and Non-goals

**做：** 发现 + 归一化 + 路由建议。

**不做：** 基线 SLA 判定（I-02）、根因诊断（D 系列）、恢复（R 系列）、任何写操作。

**读写边界：R0（纯只读）**。所有云操作必须为 GET；禁止 Retry / Stop / Cancel / Start / Create / Update / Delete / force-success / supplement-data。

## Prerequisites

- KooCLI 7.2.12+ 已安装并加入 PATH（安装与配置见 [KooCLI 使用说明](references/koocli-usage.md)）。
- **KooCLI 中文能力配置**：每次非 `--plan` 执行均直接运行一次 `hcloud configure set --cli-lang=cn`。该配置全局生效且命令幂等；禁止读取旧值或在设置后调用 `hcloud configure show` 检查 `language`。
- 凭证（二选一）：
  - **环境变量**：`HUAWEICLOUD_SDK_AK` + `HUAWEICLOUD_SDK_SK`（或 `HW_ACCESS_KEY`/`SECRET_KEY` 等任一对）
  - **KooCLI profile**：`hcloud configure set --cli-profile=<name> --cli-mode=AKSK --cli-region=<region> --cli-access-key=<AK> --cli-secret-key=<SK>` 配好后用 `--profile <name>` 调用
- 目标服务 IAM 只读权限：DataArts workspace 只读角色 / MRS `mrs:cluster:listJobs` / CDM `CDM ReadOnlyAccess`。
- `workspace_id`（DataArts）必须由用户提供，不得从 `ListWorkspaces` 推导。

## Platform Support

本 Skill 支持 macOS 与 Windows。Python 代码跨平台，不依赖 `grep`/`shell=True` 等 Unix 专属能力。以下为两个平台的命令差异，执行前请按所在平台适配：

| 项 | macOS / Linux | Windows |
|---|---|---|
| Python 解释器 | `python3` | `python`（`python3` 通常不存在） |
| 环境变量 | `export HUAWEICLOUD_SDK_AK=...` | CMD: `set HUAWEICLOUD_SDK_AK=...`；PowerShell: `$env:HUAWEICLOUD_SDK_AK="..."` |
| 多行命令续接 | `\` | CMD: `^`；PowerShell: `` ` ``（反引号） |
| KooCLI 未安装报错 | `hcloud: command not found` | `'hcloud' is not recognized as an internal or external command` |

KooCLI（`hcloud`）需各自平台安装 7.2.12+ 并加入 PATH。Windows 上 `subprocess.run(["hcloud", ...])` 会自动解析 `hcloud.exe`，无需加后缀。

## Execution Method / Tool Selection

每操作独立按 `KooCLI → Python SDK → 签名 REST API` 顺序尝试，单通道异常不影响其他通道。选中通道在整个分页周期内保持一致。`--plan` 模式不调云。

## KooCLI Preflight Policy

1. `--plan` 模式不修改本地 KooCLI 配置，也不执行凭证检测或云调用。
2. 非 plan 模式直接执行 `hcloud configure set --cli-lang=cn`，不读取旧值、不做设置后确认。该本地幂等配置是 R0 云上只读边界之外唯一允许自动执行的 KooCLI 配置写入。
3. 只执行凭证检测：环境 AK/SK 检查完整凭证对；显式 `--profile` 时允许 `hcloud configure show --cli-profile=...` 检查 profile 是否存在。
4. 凭证检测通过后即认为 `hcloud` 可用，直接进入真实业务调用。
5. 禁止调用 `DataArtsStudio.ListWorkspaces` 或任何其他云业务接口检查 hcloud 安装、可用性、凭证、网络、权限或连通性。`ListWorkspaces` 不属于本 Skill 的执行链，任何目的均不得调用。

## Workflow

1. **参数与配置**：确认 region、project_id、workspace_id、cluster_ids、时间窗口、长运行阈值、结果上限；配置 JSON 不含凭证。
2. **语言配置**：非 plan 模式直接设置全局 `--cli-lang=cn`，不检查。
3. **凭证门**：`check_credentials.py`，缺失即 exit 2 并提示上述两种配证方式；通过后不做 hcloud 可用性探测。
4. **执行**：按服务串行巡检（DataArts → MRS → CDM），每操作独立 fallback。
5. **覆盖校验**：`coverage.complete` 为 false 时不得声称全域结果。
6. **摘要**：总量、服务/状态分布、Top 异常、首末时间、执行器、诊断路由。
7. **路由**：仅建议 D-01 / D-04 / D-06，不执行。

## Parameter Confirmation

| 参数 | 必填 | 来源 | 约束 |
|---|---|---|---|
| `region` | 是 | 用户 | 华为云区域 ID |
| `project_id` | 是 | 用户 | 非空 |
| `workspace_id` | DataArts 必填 | 用户 | 不得从 `ListWorkspaces` 推导 |
| `dataarts_job_names` | 否 | 用户 | 空则通过 `ListFactoryJobs` 发现 |
| `mrs_cluster_ids` | MRS 必填 | 用户 | 一个或多个 |
| `cdm_cluster_ids` | CDM 必填 | 用户 | 一个或多个 |
| `start_ms` / `end_ms` | 是 | 用户 | 毫秒时间戳；窗口 ≤ 31 天 |
| `long_running_ms` | 否 | 用户 | 默认 7,200,000 |
| `max_jobs` | 否 | 用户 | 默认 100；1–1000 |
| `max_records` | 否 | 用户 | 默认 500；1–5000 |

## Output Format

JSON 报告（schema 见 `references/output-format.md`）+ 可选 Markdown 摘要。`anomalies` 仅含归一化安全字段，排除 AK/SK、MRS `arguments`/`properties`、CDM 连接器配置、原始 payload。

退出码：`0` = 完整覆盖，`2` = 凭证/配置错误，`3` = 覆盖不完整但已产出报告。

## Verification Method

见 `references/verification-method.md`（6 步实机验证）。

## Error Handling

- 凭证缺失/不完整 → exit 2。
- 配置非法（缺 cluster_id、时间窗 > 31 天等）→ exit 2。
- 任一操作三通道全失败 → 标记 incomplete 源，继续其他源，最终 exit 3。
- 403 → 标记 incomplete 源，不自动请求更大权限。
- 截断（total > 已取）→ 标记 truncated，`coverage.complete=false`，exit 3。
- 所有错误信息经 `redact()` 脱敏。

## References

- [接口研究矩阵](references/api-operation-matrix.md)
- [已核验 API Path](references/api-paths.md)
- [凭证配置](references/credential-configuration.md)
- [KooCLI 使用说明](references/koocli-usage.md)
- [输入参数格式](references/parameter-format.md)
- [输出格式](references/output-format.md)
- [IAM 最小权限](references/iam-policies.md)
- [验证方法](references/verification-method.md)

## Notes

- 本目录为最小可闭环 demo 基础框架。DataArts Studio 业务原子为下一步实现。
- 基础设施层（`scripts/common/`）已就绪，可被三个服务域复用。
