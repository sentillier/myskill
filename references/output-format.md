# 输出格式

## JSON 报告

```json
{
  "schema_version": "1.0",
  "scenario": "I-01",
  "read_write_level": "R0",
  "generated_at_asia_shanghai": "2026-07-29T12:00:00+08:00",
  "inspection_window": {
    "start_ms": 1785081600000,
    "end_ms": 1785168000000,
    "start_asia_shanghai": "2026-07-26T00:00:00+08:00",
    "end_asia_shanghai": "2026-07-27T00:00:00+08:00"
  },
  "summary": {
    "total_anomalies": 1,
    "service_distribution": {"MRS": 1},
    "status_distribution": {"FAILED": 1}
  },
  "anomalies": [
    {
      "service": "MRS",
      "resource_scope": "<cluster-id>",
      "job_name": "example-job",
      "record_id": "<job-id>",
      "status": "FAILED",
      "severity": 100,
      "start_time_ms": 1785081600000,
      "start_time_asia_shanghai": "2026-07-26T00:00:00+08:00",
      "end_time_ms": 1785085200000,
      "end_time_asia_shanghai": "2026-07-26T01:00:00+08:00",
      "duration_ms": 3600000,
      "diagnosis_route": "D-04"
    }
  ],
  "coverage": {
    "complete": true,
    "requested_sources": ["mrs:<cluster-id>"],
    "incomplete_sources": []
  },
  "execution": [],
  "diagnosis_routes": {
    "DataArtsStudio": "D-01 DataArts batch job failure diagnosis",
    "MRS": "D-04 MRS job submission or execution failure diagnosis",
    "CDM": "D-06 CDM job failure diagnosis"
  }
}
```

## 安全 allowlist

`anomalies` 仅允许上述归一化字段。必须排除：

- AK/SK、Security Token。
- MRS `arguments`、`properties`、签名/私有 tracking URL。
- CDM 连接器、link 配置、counter、完整 error details。
- 任何原始 KooCLI / SDK / REST payload。

## 完整性语义

- `coverage.complete = false` 触发条件：任一操作三通道全失败、结果数达 `max_records` 上限、服务端 total 大于已取条数（截断）。
- 不得把 partial 报告描述为全域巡检结果。
- 退出码：`0` = 完整覆盖，`2` = 凭证/配置错误，`3` = 覆盖不完整但已产出报告。
