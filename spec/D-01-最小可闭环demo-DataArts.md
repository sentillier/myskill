# D-01 最小可闭环 Demo —— DataArts Studio 批作业失败诊断

> 依据：[运维场景整理.md](运维场景整理.md)（D-01 场景与执行链）+ [华为云MRS_DataArts_LTS_只读OpenAPI清单_KooCLI支持标注.md](华为云MRS_DataArts_LTS_只读OpenAPI清单_KooCLI支持标注.md)（API 通道支持矩阵）
>
> 本文档与 [I-01-最小可闭环demo-原子能力集-DataArts.md](I-01-最小可闭环demo-原子能力集-DataArts.md) 并列。I-01 产出失败实例清单并路由到 D-01；D-01 接收单个失败实例，下钻到失败节点、根因分类与恢复建议。两者构成"巡检发现 → 诊断定位"的 handoff。

## 1. 什么叫"最小可闭环"

闭环指从单个失败实例输入到合规诊断产出的完整链路一次跑通，每一段都有对应原子能力支撑，不存在断点：

```text
凭证门 → 配置校验 → 实例详情下钻 → 作业详情下钻 → 输入输出表 → 根因分类 → 恢复建议 → 诊断报告 + 退出码
```

最小指在保持闭环的前提下，裁掉一切非必需的服务下钻、通道、日志检索与跨服务路由，使 demo 仍能体现 D-01 的核心价值——"由失败实例定位到失败节点、给出根因分类与可恢复建议"，且只读边界（R0 查证据）与建议边界（R1 只建议不执行）可被验证。

**判据（四条同时成立）：**

1. 能接受一份真实配置 JSON（含 job_name + instance_id）并完成校验。
2. 能用 SDK 通道从华为云取回真实实例详情、作业详情、输入输出表三类证据。
3. 能把三类证据归一化为符合 D-01 输出契约的诊断报告（含根因类别、失败节点、服务边界、恢复建议）。
4. 报告中 `summary.confidence`、`evidence`、`service_boundary`、`recommended_actions` 四段语义正确，退出码符合契约（0 诊断完整 / 2 凭证配置错 / 3 证据不完整）。

## 2. 选型决策

| 决策点 | 选择 | 理由 |
|---|---|---|
| 服务 | **仅 DataArts Studio** | 用户指定。D-01 执行链前四步全在 DataArts 域内：实例详情 → 作业详情 → 失败节点 → 输入输出表。后三步（CDM/MRS/LTS 下钻）为跨服务路由，裁掉。 |
| 执行通道 | **仅 SDK**（A5） | D-01 执行链所需三个 API（`ShowJobInstance`、`ShowJobDetail`、`ShowFactoryJobInputOutputTables`）**均不被 KooCLI 7.2.12 支持**（见 API 矩阵第 17/22/35 行），必须走 `huaweicloud-sdk-python-v3`。这是 D-01 与 I-01 的关键差异：I-01 全 KooCLI，D-01 全 SDK。 |
| 凭证来源 | **仅环境变量 AK/SK**（A1） | SDK 通道需要真实 AK/SK 签名请求；KooCLI profile 由 hcloud 自读，Python 不可见密钥，SDK 无法使用。**仅 profile 存在时 D-01 exit 2**，提示"诊断需 env AK/SK"。比 I-01 更严格（I-01 允许 profile-only）。 |
| 诊断起点 | **用户提供 job_name + instance_id** | D-01 从单个失败实例出发。instance_id 由 I-01 报告的 `anomalies[].record_id` 提供（handoff），无需再调 B3 列实例。裁掉 B3。 |
| 状态范围 | **仅 `fail`** | 最小集只诊断失败实例。`running-exception / manual-stop / skip-by-depend` 为同链路附加状态，属扩展。 |
| 节点下钻 | **ShowJobInstance → ShowJobDetail** | 先取实例详情定位失败节点（节点名 + 错误信息），再取作业详情确认节点类型（SQL/CDM/MRS/Shell 等）。两步合起来支撑 J1 失败节点定位 + J4 服务边界判定。 |
| 下游影响 | **ShowFactoryJobInputOutputTables** | 取作业输入输出表，识别受影响下游表。裁掉 `ShowLineage` 血缘（矩阵中为邀测/数据地图能力，且 D-01 最小集只需表级影响，不需全血缘图）。 |
| LTS 日志 | **不做** | D-01 执行链"若有 LTS 日志检索错误"为可选增强。最小集从实例详情的 error_message 取错误证据，不检索 LTS。 |
| 跨服务路由 | **只判定边界，不路由** | J4 判定失败节点属于 DataArts/CDM/MRS 哪个域，但最小集不转 D-04/D-06（只标 `service_boundary`，`limitations` 注明"跨服务路由未实现"）。 |
| 恢复建议 | **重跑/补数/依赖解除三分类** | J3 按根因产出建议：SQL 错误→修复后重跑、数据缺失→补数、依赖失败→解除依赖后重跑。只产出建议（R1），不执行（不 W1）。 |
| 分页 | **单页安全模式** | 三个 SDK 调用均为单对象查询（按 instance_id/job_name），无分页需求。ShowFactoryJobInputOutputTables 若返回多表，取首页并标 truncated。 |
| 并发 | **串行** | 3 次 SDK 调用有依赖顺序（实例→作业→表），串行执行。 |

## 3. 最小原子能力集

共 **21 项**，按层分组。编号沿用 [I-01-原子能力梳理与拆分.md] 体系，新增 J 系列（诊断逻辑）与 B8-B10（SDK 业务原子）、D6（诊断报告装配）。

### 3.1 凭证与安全门（5 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| A1 | 环境变量凭证加载 | SDK 通道闭环起点：需真实 AK/SK 签名请求。env 完整时 SDK 通道可用。 |
| A2 | 凭证脱敏 | R0/R1 安全基线：诊断报告与日志不得含 AK/SK/token，evidence 段也要脱敏。 |
| F1 | 凭证 fail-fast 门 | 第一个运行时检查，缺失即 exit 2，避免后续无意义 SDK 调用。 |
| G2 | KooCLI profile 存在性检测 | 用于区分"有 env"vs"仅 profile"。仅 profile 时 D-01 exit 2（SDK 需真实密钥），提示用户配置 env。 |
| G3 | 凭证统一入口 | `resolve_credentials()` 返回 `(Credentials\|None, source, channels)`。D-01 要求 `channels` 含 `sdk`；env 完整→`{koocli, sdk, api}`；仅 profile→`{koocli}`（不含 sdk → exit 2）。 |

### 3.2 执行通道（2 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| A5 | SDK 调用 | **D-01 唯一通道**：`huaweicloud-sdk-python-v3` 调 DataArts V1 `ShowJobInstance`/`ShowJobDetail`/`ShowFactoryJobInputOutputTables`。复用 I-01 的 `Credentials` 对象（env AK/SK）。 |
| A12 | fallback 编排（单 SDK 通道形态） | 产出 `execution` 元数据（选中通道=sdk、attempts、耗时、incomplete 标记）喂给 D6 的 `evidence` 段与 `coverage` 判定。最小集降级为"单 SDK 通道 + 元数据记录"，不做 KooCLI/REST 实际降级。 |

### 3.3 业务原子（3 项，均为 SDK 调用）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| B8 | 作业实例详情（`ShowJobInstance`） | **诊断入口**：按 instance_id 取失败实例详情——失败节点名、错误码、错误信息、状态、plan_time/start/end。支撑 J1 失败节点定位。KooCLI 不支持，走 SDK。 |
| B9 | 作业详情（`ShowJobDetail`） | 取作业定义——节点列表、节点类型（SQL/CDM/MRS/Shell/DQC）、依赖关系、调度配置。支撑 J4 服务边界判定（按失败节点类型定界）。KooCLI 不支持，走 SDK。 |
| B10 | 作业输入输出表（`ShowFactoryJobInputOutputTables`） | 取作业输入表与输出表，识别受影响下游。支撑 `affected_objects` 段。KooCLI 不支持，走 SDK。 |

### 3.4 诊断逻辑（4 项，新增 J 系列）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| J1 | 失败节点定位 | 从 B8 实例详情提取失败节点名 + 节点 ID。若实例详情未含节点级信息，标 evidence 不完整（exit 3）。 |
| J2 | 根因分类 | 按节点类型（B9）+ 错误码/错误信息（B8）分类根因：`sql-error` / `resource-insufficient` / `dependency-failed` / `data-quality` / `cdm-link-failure` / `mrs-job-failure` / `unknown`。不凭单一关键词下唯一结论（D-01 非目标）。 |
| J3 | 恢复建议生成 | 按根因 + 状态产出建议：`rerun`（修复后重跑）/ `backfill`（补数）/ `dependency-release`（解除依赖后重跑）。每条含 `eligible` + `prerequisite`。只建议不执行（R1）。 |
| J4 | 服务边界判定 | 按失败节点类型定界：SQL/Shell/DQC → `DataArtsStudio`；CDM 节点 → `CDM`（标边界，不转 D-06）；MRS 节点 → `MRS`（标边界，不转 D-04）。最小集只判定不路由。 |

### 3.5 归一化与报告（3 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| D2 | ISO 时间转换 | 报告 evidence 段需 Asia/Shanghai ISO 时间。复用 I-01 实现。 |
| D3 | 时长计算 | 实例执行时长 `duration_ms` 用于 severity 判定与建议。复用 I-01 实现。 |
| D6 | 诊断报告装配 | **D-01 闭环终点**：装配 `scene_id/scope/summary/affected_objects/evidence/service_boundary/recommended_actions/write_actions_executed/limitations`，apply evidence 脱敏，产出合法 JSON。与 I-01 的 D4（巡检报告）不同。 |

### 3.6 入口与编排（4 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| E1 | 配置加载 | 闭环入口：读诊断配置 JSON。 |
| E2 | 配置校验 | 校验 region/project_id/workspace_id/job_name/instance_id，非法即 exit 2。instance_id 必填（诊断起点）。 |
| E3 | CLI 参数解析 | 接受 `--config/--executor/--output`，demo 的用户界面。 |
| E4 | 主编排 | 把上述所有能力串成状态机：凭证门→配置→B8→B9→B10→J1→J2→J3→J4→D6→退出码。 |

### 3.7 能力清单速查

```text
A1  A2  A5  A12
B8  B9  B10
J1  J2  J3  J4
D2  D3  D6
E1  E2  E3  E4
F1  G2  G3
```

## 4. 推荐附带（非最小，但低成本高收益）

| # | 原子能力 | 理由 |
|---|---|---|
| D5 | 执行计划文档（`--plan`） | 不调云即可打印诊断执行计划，用于无凭证环境演示链路、CI 冒烟。实现成本极低，且能证明"不调云"边界。 |

如纳入，共 22 项。

## 5. 裁剪集（最小 demo 不含）

| 能力 | 归属层 | 裁剪理由 |
|---|---|---|
| A3 A4 KooCLI 子进程 + 环境注入 | 执行通道 | D-01 所需 API 均不被 KooCLI 支持，不走此通道。 |
| A6-A11 endpoint 校验/解析/HMAC 签名/REST GET | 基础设施 | 不走签名 REST 通道，SDK 内部处理签名。 |
| B3 ListFactoryJobInstancesByName | 业务原子 | 用户直接提供 instance_id（来自 I-01 handoff），无需列实例。 |
| ShowLineage / 血缘查询 | 业务原子 | 邀测能力，且最小集只需表级影响（B10 足够），不需全血缘图。 |
| LTS 日志检索 | 业务原子 | 最小集从实例详情 error_message 取错误证据，不检索 LTS。 |
| 跨服务路由（D-04/D-06） | 编排层 | J4 只判定服务边界，不转诊断。 |
| 多状态诊断（running-exception/manual-stop/skip-by-depend） | 诊断逻辑 | 最小集仅 `fail`。 |
| 多实例批量诊断 | 编排层 | 最小集单实例。 |
| G4 分页驱动 | 基础设施 | 单对象查询无分页；B10 多表取首页标 truncated。 |
| G5-G7 并发/确认门/有界执行 | 基础设施 | 3 次 SDK 串行，无 fan-out。 |
| H1-H3 I1-I3 名称→ID 解析 | 解析层 | workspace_id/job_name/instance_id 均由用户直接给。 |

## 6. 最小数据流

```mermaid
flowchart TD
    U[用户: --config d-01-demo.json<br/>job_name + instance_id] --> E3[E3 参数解析]
    E3 --> E1[E1 配置加载]
    E1 --> E2[E2 配置校验<br/>workspace_id + job_name + instance_id 必填]
    E2 --> F1{F1 凭证门}
    F1 -- 缺失/仅profile --> X2[exit 2<br/>D-01 需 env AK/SK]
    F1 -- env 完整 --> A1[A1 环境凭证]
    A1 --> B8[B8 ShowJobInstance<br/>SDK 取实例详情]
    B8 --> A5a[A5 SDK 调用]
    A5a --> Inst[实例详情: 失败节点/错误/状态]
    Inst --> J1[J1 失败节点定位]
    A1 --> B9[B9 ShowJobDetail<br/>SDK 取作业定义]
    B9 --> A5b[A5 SDK 调用]
    A5b --> Job[作业详情: 节点类型/依赖]
    Job --> J4[J4 服务边界判定]
    A1 --> B10[B10 ShowFactoryJobInputOutputTables<br/>SDK 取输入输出表]
    B10 --> A5c[A5 SDK 调用]
    A5c --> Tables[输入输出表列表]
    Inst --> J2[J2 根因分类<br/>按节点类型+错误]
    Job --> J2
    J2 --> J3[J3 恢复建议生成<br/>rerun/backfill/dependency-release]
    Inst --> D2[D2 ISO 时间]
    Inst --> D3[D3 时长]
    J1 --> D6[D6 诊断报告装配]
    J2 --> D6
    J3 --> D6
    J4 --> D6
    Tables --> D6
    D2 --> D6
    D3 --> D6
    A5a --> A12[A12 元数据记录<br/>单 SDK 通道]
    A5b --> A12
    A5c --> A12
    A12 --> D6
    D6 --> E4[E4 退出码]
    E4 --> R[D-01 诊断报告 JSON<br/>根因+证据+建议+边界]
```

## 7. 最小输入契约

```json
{
  "region": "cn-north-4",
  "project_id": "<project-id>",
  "workspace_id": "<dataarts-workspace-id>",
  "job_name": "job-a",
  "instance_id": "<failed-instance-id>",
  "plan_time": "2026-07-30 00:00:00"
}
```

- `workspace_id`：**必填**，用户直接提供，不得从 `ListWorkspaces` 推导（硬约束，同 I-01）。
- `job_name`：**必填**，失败作业名。
- `instance_id`：**必填**，失败实例 ID。**典型来源：I-01 报告 `anomalies[].record_id`**（handoff）。
- `plan_time`：可选，计划时间，用于辅助定位实例版本。
- `executor`：固定 `sdk`（D-01 所需 API 仅 SDK 支持）。
- **凭证要求**：环境变量 `HUAWEI_CLOUD_ACCESS_KEY_ID` + `HUAWEI_CLOUD_SECRET_ACCESS_KEY`（或等价名）必填；仅 KooCLI profile 不足以运行 D-01。

## 8. 最小输出契约

报告必须包含且仅包含以下顶层段（字段定义与 [运维场景整理.md] §4.2 通用输出一致）：

```json
{
  "schema_version": "1.0",
  "scene_id": "D-01",
  "read_write_level": "R0/R1",
  "generated_at_asia_shanghai": "...",
  "scope": {
    "region": "cn-north-4",
    "project_id": "...",
    "workspace_id": "...",
    "job_name": "job-a",
    "instance_id": "..."
  },
  "summary": {
    "status": "abnormal",
    "severity": "high",
    "confidence": "evidence-backed",
    "root_cause_category": "sql-error",
    "failed_node_name": "sql-node-1",
    "failed_node_type": "SQL"
  },
  "affected_objects": [
    { "type": "table", "name": "db.output_table", "role": "output" },
    { "type": "table", "name": "db.input_table", "role": "input" }
  ],
  "evidence": [
    { "source": "ShowJobInstance", "key": "error_message", "value": "SyntaxError: ..." },
    { "source": "ShowJobDetail", "key": "node_type", "value": "SQL" },
    { "source": "ShowJobInstance", "key": "status", "value": "fail" }
  ],
  "service_boundary": "DataArtsStudio",
  "recommended_actions": [
    { "action": "rerun", "eligible": true, "prerequisite": "fix SQL syntax error" },
    { "action": "backfill", "eligible": false, "reason": "not a data gap" }
  ],
  "write_actions_executed": [],
  "limitations": [
    "LTS log not retrieved",
    "cross-service routing to D-04/D-06 not implemented"
  ]
}
```

- `summary.root_cause_category`：J2 产出的根因分类（`sql-error`/`resource-insufficient`/`dependency-failed`/`data-quality`/`cdm-link-failure`/`mrs-job-failure`/`unknown`）。
- `summary.failed_node_name` / `failed_node_type`：J1 + B9 产出的失败节点定位。
- `evidence`：R0 证据链，每条标注来源 API + 字段名 + 值。**必须经 A2 脱敏**（无 AK/SK/token）。
- `service_boundary`：J4 判定（`DataArtsStudio`/`CDM`/`MRS`）。最小集只判定不路由。
- `recommended_actions`：J3 产出的 R1 恢复建议，每条含 `action`/`eligible`/`prerequisite` 或 `reason`。**不执行**（`write_actions_executed` 恒空）。
- `limitations`：显式标注最小集未做的项（LTS 未检索、跨服务路由未实现），不静默隐瞒。
- 退出码：`0` 诊断完整（三类证据齐全 + 根因分类成功）；`2` 凭证/配置错；`3` 证据不完整（SDK 调用失败或实例详情未含节点级信息，部分诊断仍产出）。

## 9. demo 必须验证的断言

| # | 断言 | 对应判据 |
|---|---|---|
| 1 | 凭证缺失或仅 profile → exit 2，不调云 | 判据 1 |
| 2 | 配置缺 `workspace_id`/`job_name`/`instance_id` → exit 2 | 判据 1 |
| 3 | env AK/SK 完整 + 真实失败实例 → exit 0，`summary.root_cause_category` 非空 | 判据 2、3 |
| 4 | `evidence` 每条仅含脱敏值，无 AK/SK/Token/原始 payload | 判据 3、R0 |
| 5 | `service_boundary` ∈ {DataArtsStudio, CDM, MRS}，与失败节点类型一致 | 判据 4 |
| 6 | `recommended_actions` 每条含 `action`/`eligible`，`write_actions_executed` 恒空 | 判据 4、R1 |
| 7 | SDK 调用失败 → exit 3，`limitations` 标注失败源，部分诊断仍产出 | 判据 4 |
| 8 | `summary.confidence` = `evidence-backed`（有 SDK 证据）或 `partial`（exit 3 时） | 判据 4 |
| 9 | 所有云操作为 GET，命令行/日志/报告无写操作 | R0/R1 |
| 10 | `--plan`（若纳入 D5）不调云、exit 0 | 边界 |

## 10. D-01 vs I-01 对比

| 维度 | I-01（巡检） | D-01（诊断） |
|---|---|---|
| 场景类型 | 巡检 R0 | 诊断 R0/R1 |
| 输入 | 时间窗口 + 作业名列表 | 单个失败实例（job_name + instance_id） |
| 通道 | 仅 KooCLI | 仅 SDK |
| 凭证要求 | env 或 profile 均可 | env AK/SK 必需（profile-only → exit 2） |
| 核心业务原子 | B1 + B3（2 个 KooCLI API） | B8 + B9 + B10（3 个 SDK API） |
| 诊断逻辑 | 无 | J1 + J2 + J3 + J4（4 项新增） |
| 产出 | anomaly 列表 + 路由建议 | 单实例根因 + 证据链 + 恢复建议 |
| 输出契约 | `anomalies`/`coverage`/`execution`/`diagnosis_routes` | `evidence`/`affected_objects`/`service_boundary`/`recommended_actions`/`limitations` |
| 报告装配 | D4（巡检报告） | D6（诊断报告） |
| 闭环步数 | 1 + N 次 KooCLI（overview + N 作业×实例） | 3 次 SDK（实例→作业→表） |
| 前置依赖 | 无 | I-01 产出失败实例（handoff: `record_id` → `instance_id`） |
| 原子能力数 | 20 | 21（新增 J1-J4、B8-B10、D6、A5；裁掉 B1、B3、A3、A4） |

**核心权衡**：D-01 必须走 SDK 通道（所需 API 均不被 KooCLI 支持），因此前置 Phase 2 SDK 通道实现。D-01 的增量价值在于把 I-01 的"发现失败"推进到"定位根因 + 给出恢复建议"，闭环从 R0 延伸到 R1。

## 11. 从最小到全量的扩展路径

每一步都是在最小集上叠加，不回头改契约：

```text
最小 demo（21 项，DataArts only, SDK only, 单实例 fail）
  │
  ├─ +多状态（running-exception / manual-stop / skip-by-depend）
  │     → 覆盖 D-01 全异常语义
  ├─ +LTS 日志检索（ListLogs / ListLogHistogram）
  │     → 错误证据增强，error_message + 日志上下文
  ├─ +ShowLineage 血缘查询
  │     → 全血缘图，下游影响从表级到字段级
  ├─ +跨服务路由（J4 判定后转 D-04/D-06）
  │     → CDM 节点转 D-06，MRS 节点转 D-04/D-05
  ├─ +多实例批量诊断
  │     → 接 I-01 多 anomaly，批量下钻
  ├─ +A3 A4 KooCLI 通道 fallback（若未来 KooCLI 支持 ShowJobInstance 等）
  │     → 双通道 fallback（SDK→KooCLI）
  ├─ +R-01/R-02 恢复执行（W1，--dryrun + 确认）
  │     → 从建议到执行，闭环延伸到恢复
  └─ +D5 + Markdown 摘要 → 完整交付
```

## 12. 落地建议

1. **前置**：D-01 依赖 SDK 通道（Phase 2），需先在 `common/fallback.py` 的 `sdk_fn` 槽接入 `huaweicloud-sdk-python-v3`。未实现 SDK 通道前，D-01 不可运行。
2. **目录**：新建 `huawei-cloud-dataarts-job-diagnosis/` skill 目录（D-01 是新场景码 + 新风险级 R1，触发 skill 拆分）。复制 `common/`（credentials/fallback/config/fields），新增 `api/dataarts/{job_instance_detail,job_detail,input_output_tables}.py`（SDK wrapper）、`inspectors/diagnose.py`（J1-J4 诊断逻辑）、`report.py`（D6 诊断报告）。
3. **配置**：在 `templates/` 增加 `diagnosis-input.example.json`，只含 §7 字段，预填一个真实失败实例（可从 I-01 报告取 `record_id`）。
4. **handoff**：I-01 报告 `anomalies[].record_id` → D-01 配置 `instance_id`，`anomalies[].job_name` → D-01 `job_name`。文档化此对接。
5. **验证**：按 §9 的 10 条断言写最小冒烟脚本，真实环境跑一次即视为闭环成立。
6. **边界**：demo 仍须遵守 R0/R1——不执行任何写操作，`write_actions_executed` 恒空，`redact()` 覆盖所有 evidence 输出。
7. **J2 根因分类占位**：最小集可先实现粗分类（按节点类型 + 错误码前缀），`unknown` 作为兜底。精细分类规则随真实案例迭代。
