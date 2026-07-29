# 输入参数格式

## JSON Schema（不含凭证）

```json
{
  "region": "cn-north-4",
  "project_id": "<project-id>",
  "workspace_id": "<dataarts-workspace-id>",
  "dataarts_job_names": [],
  "mrs_cluster_ids": ["<mrs-cluster-id>"],
  "cdm_cluster_ids": ["<cdm-cluster-id>"],
  "start_ms": 1785081600000,
  "end_ms": 1785168000000,
  "long_running_ms": 7200000,
  "max_jobs": 100,
  "max_records": 500,
  "endpoints": {},
  "executor": "auto"
}
```

## 约束

| 字段 | 必填 | 约束 |
|---|---|---|
| `region` | 是 | 华为云区域 ID |
| `project_id` | 是 | 非空 |
| `workspace_id` | DataArts 必填 | 不得从 `ListWorkspaces` 推导 |
| `dataarts_job_names` | 否 | 空则通过 `ListFactoryJobs` 发现 |
| `mrs_cluster_ids` | MRS 必填 | 一个或多个 |
| `cdm_cluster_ids` | CDM 必填 | 一个或多个 |
| `start_ms` / `end_ms` | 是 | 毫秒时间戳；窗口 ≤ 31 天 |
| `long_running_ms` | 否 | 默认 7,200,000；范围 60,000–2,678,400,000 |
| `max_jobs` | 否 | 默认 100；1–1000 |
| `max_records` | 否 | 默认 500；1–5000 |
| `endpoints` | 否 | 仅接受 HTTPS origin，键为 dataarts/mrs/cdm |
| `executor` | 否 | auto/koocli/sdk/api，默认 auto |

至少配置一个源（`workspace_id` / `mrs_cluster_ids` / `cdm_cluster_ids` 之一非空）。
