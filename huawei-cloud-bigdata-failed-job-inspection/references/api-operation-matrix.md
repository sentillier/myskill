# API 接口研究矩阵

> 每项在实现前必须执行 `hcloud <Service> <Operation> --help` 复核。
> ⚠️ 本矩阵以 `hcloud configure set --cli-lang=cn` 满血版为基准（DataArtsStudio 386 ops / DGC 31 ops）。未设 `--cli-lang=cn` 时 Operation 清单残缺，"✅ 支持" 的项可能报 `不支持的operation`。复核前直接执行该幂等设置命令，不读取或检查当前语言。

| 能力 | 操作性质 | KooCLI 7.2.12 | Python SDK 方法 | 已核验 REST Path | IAM | 结论 |
|---|---|---|---|---|---|---|
| DataArts 实例状态总览 | GET | `ListFactoryTaskOverview` ✅ | `list_factory_task_overview` | `/v2/{project_id}/factory/monitor/task-statistics-overview` | workspace 角色 | 可用，`query_days=all` 仅近 7 天。返回每条记录含作业名 + 各状态计数，可发现 fail>0 的作业名，消除对 `ListFactoryJobs` 的依赖 |
| DataArts 作业发现 | GET | `ListFactoryJobs` ❌ 不支持 | `list_factory_jobs` | `/v2/{project_id}/factory/jobs` | workspace 角色 | SDK/API fallback |
| DataArts 指定作业异常实例 | GET | `ListFactoryJobInstancesByName` ✅ | `list_factory_job_instances_by_name` | `/v2/{project_id}/factory/jobs/{job_name}/instances/detail` | workspace 角色 | 可用，limit≤1000，窗口≤1 个月 |
| MRS 作业列表 | GET | `ShowJobExeListNew` ✅ | `show_job_exe_list_new` | `/v2/{project_id}/clusters/{cluster_id}/job-executions` | `mrs:cluster:listJobs` | 可用，limit≤100 |
| MRS 单作业详情 | GET | `ShowSingleJobExe` ✅ | `show_single_job_exe` | `/v2/{project_id}/clusters/{cluster_id}/job-executions/{job_execution_id}` | `mrs:cluster:listJobs` | 可用 |
| CDM 作业发现 | GET | `ShowJobs` ✅ | `show_jobs` | `/v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}` | `CDM ReadOnlyAccess` | 可用 |
| CDM 作业当前状态 | GET | `ShowJobStatus` ✅ | `show_job_status` | `/v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}/status` | `CDM ReadOnlyAccess` | 可用 |
| CDM 执行历史 | GET | `ShowSubmissions` ✅ | `show_submissions` | `/v1.1/{project_id}/clusters/{cluster_id}/cdm/submissions` | `CDM ReadOnlyAccess` | 可用，参数名 `jname` |

## KooCLI 关键参数

- `ListFactoryTaskOverview`：`--query_days=today|all`，`all` = 近 7 天。
- `ListFactoryJobInstancesByName`：`--status` 支持 fail/running-exception/manual-stop/pause/skip-by-depend/freeze/waiting/running/success；`--min_plan_time`/`--max_plan_time` 毫秒；`--limit` 上限 1000；窗口最大 1 个月。
- `ShowJobExeListNew`：`--job_result`（FAILED/KILLED）或 `--job_state`（ACCEPTED/RUNNING）；`--submitted_time_begin/end` 毫秒；`--limit` 上限 100；`--offset` 从 1 开始。
- `ShowJobs`：`--job_name=all`；`--page_no`/`--page_size`（10–100）。
- `ShowSubmissions`：参数名 `--jname`。

## Workspace ID 约束

KooCLI 7.2.12 无法可靠列出用户工作空间。`workspace_id` 必须由用户提供。`ListWorkspaces` 不得用于 workspace 推导，也不得用于 hcloud 安装、可用性、凭证、网络、权限或连通性预检。
