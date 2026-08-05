# I-01 最小可闭环 Demo —— 原子能力集（DataArts Studio 优先）

> 依据：[1-运维场景总览.md](1-运维场景总览.md)（I-01 场景与执行链、KooCLI 7.2.12 实机复核差异）+ [0-huaweicloud-bigdata-openapi-koocli清单.md](0-huaweicloud-bigdata-openapi-koocli清单.md)（API 事实层与命名差异）+ `DataArts-Agent-Unified-KB/`（业务域 × 能力卡 × Operation 映射）
>
> 本文档原与 MRS 版并列；spec 精简后 MRS 版已移除，§10 对比表保留为历史参照。目的不变：用最小一组原子能力跑通"输入 → 巡检 → 归一化 → 报告 → 路由"完整闭环。

## 1. 什么叫"最小可闭环"

闭环指从用户输入到合规产出的完整链路一次跑通，每一段都有对应原子能力支撑，不存在断点：

```text
凭证门 → 配置校验 → DataArts 巡检 → 归一化 → 报告装配 → 退出码 + 路由建议
```

最小指在保持闭环的前提下，裁掉一切非必需的服务、通道、过滤维度与增强能力，使 demo 仍能体现 I-01 的核心价值——"由失败实例反推失败作业并给出诊断路由"，且只读边界（R0）与输出脱敏可被验证。

**判据（四条同时成立）：**

1. 能接受一份真实配置 JSON 并完成校验。
2. 能用至少一个只读 GET 通道从华为云取回真实失败实例记录，并按 `job_name` 聚合反推失败作业。
3. 能把原始记录归一化为符合 `output-format.md` allowlist 的 anomaly，产出合法 JSON 报告。
4. 报告中 `coverage.complete`、`execution`、`diagnosis_routes` 三段语义正确，退出码符合契约（0 完整 / 2 凭证配置错 / 3 覆盖不完整）。

## 2. 选型决策

| 决策点 | 选择 | 理由 |
|---|---|---|
| 服务 | **仅 DataArts Studio** | 用户指定优先。DataArts 作业本身没有"失败"状态，只有实例失败；"失败作业"由失败实例反推。两步模式 `ListFactoryTaskOverview`（取实例状态总览）→ `ListFactoryJobInstancesByName --status=fail`（拉失败实例，按 job_name 聚合反推失败作业）能体现 I-01 "发现 + 归一化 + 路由" 的核心编排能力。 |
| 执行通道 | **仅 KooCLI**（A3+A4） | B1 `ListFactoryTaskOverview` 与 B3 `ListFactoryJobInstancesByName` 均被 KooCLI 7.2.12 原生支持。B2 作业发现可通过 v2 `ListFactoryJobs` REST 签名实现（见 §13），**但最小 demo 仍由用户直接提供作业名**：B2 的价值是"作业名自动发现"，而 I-01 最小闭环的语义是"由失败实例反推失败作业"——作业名是输入条件，不是闭环必须产物。纳入 B2 会新增 REST 签名通道、ApiGateway SDK 依赖、`requests` 依赖、分页编排等复杂度，与"裁掉一切非必需"的最小判据相悖。B2 作为 §11 扩展路径第一档保留。 |
| 作业名来源 | **用户提供 `dataarts_job_names`**（可为空） | 作业没有"失败"状态，`ListFactoryTaskOverview` 只返回实例状态计数、不返回失败作业名，无法从总览反推需下钻的作业。最小 demo 不走 B2 作业发现（虽 v2 `ListFactoryJobs` REST 签名可用，见 §13，但会引入 REST 签名通道与 ApiGateway SDK 依赖），由用户直接给作业名。为空时进入 overview-only 模式：B1 总览仍产出，fail>0 标覆盖不完整（exit 3），fail==0 覆盖完整（exit 0）。 |
| 过滤维度 | **仅 `status=fail`** | "失败作业"是 I-01 的第一语义。`running-exception / manual-stop / pause / waiting / running` 等为同 API 的附加 status，属扩展。 |
| Overview | **包含 B1** | B1 是 DataArts 巡检的第一步（[1-运维场景总览.md](1-运维场景总览.md) I-01 执行链 step 1），取实例状态总览（fail/success/running 等计数），产出 `summary.dataarts_task_overview`，体现 DataArts "总览 + 明细" 两步范式；单次 KooCLI 调用，成本极低。**B1 只给计数不给失败作业名**，作业名须由用户提供或 B2 发现。 |
| 时间窗口 | **≤ 7 天** | B1 `query_days=all` 仅覆盖近 7 天；B3 窗口可达 1 个月。demo 限 ≤ 7 天使 overview 与实例口径一致，回避 §9.1 口径标注缺口。 |
| 分页 | **单页安全模式** | 取第一页（B3 limit≤1000），total > 已取则标 truncated。不引入循环分页（G4），但保留截断显式标记，满足"不静默截断"。 |
| 并发 | **串行** | 作业数少（用户给的 1–3 个），逐作业串行调 B3，无 fan-out，不需要 G5-G7。 |
| 名称→ID | **不做** | `workspace_id` 由用户直接提供（技术文档 §4.2 明确不得从 `ListWorkspaces` 推导）；作业名也由用户直接给。不引入 H1/I1。 |
| 凭证来源 | **环境变量（A1）或 KooCLI profile（G2/G3）** | env 完整时三通道全可用；仅 profile 存在时单 KooCLI 通道（hcloud 自读 profile，Python 不触密钥）。G1 profile 配置命令封装未纳入。 |
| 长运行判定 | **不做** | 仅查 `fail` 状态，不涉及 `running`/`waiting` 的 age 判定。D3 仍保留用于 `duration_ms` 字段计算。 |

## 3. 最小原子能力集

共 **20 项**，按层分组。编号沿用原 `I-01-原子能力梳理与拆分.md`（spec 精简后该文件已移除，编号体系在此冻结）。

### 3.1 凭证与安全门（5 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| A1 | 环境变量凭证加载 | 闭环起点：无凭证则无任何云调用。env 完整时三通道全可用。 |
| A2 | 凭证脱敏 | R0 安全基线：demo 也必须保证 AK/SK 不进日志/报告，否则不构成合规闭环。 |
| F1 | 凭证 fail-fast 门 | 第一个运行时检查，缺失即 exit 2，避免后续无意义调用。 |
| G2 | KooCLI profile 存在性检测 | `hcloud configure show --cli-output=json` 探测 profile 是否已配置（AK 字段非空，掩码也算）。纯存在性检查，不取值。 |
| G3 | 凭证统一入口 | `resolve_credentials()` 返回 `(Credentials\|None, source, channels)`：env 完整→三通道；仅 profile→单 KooCLI 通道（Credentials 为 None，hcloud 自读 profile）；都没有→空集 exit 2。 |

### 3.2 执行通道（3 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| A3 | KooCLI 子进程执行 | 唯一选中通道，拼 `hcloud DataArtsStudio ListFactoryJobInstancesByName --cli-output=json` 并解析。 |
| A4 | KooCLI 环境注入 | 把 AK/SK/token 通过子进程 env 传递，不在命令行暴露。 |
| A12 | fallback 编排（单通道降级形态） | 即使只配 KooCLI，仍需其产出 `execution` 元数据（选中通道、attempts、耗时、incomplete 标记）以喂给 D4 的 `execution` 段与 `coverage` 判定。最小集里降级为"单通道 + 元数据记录"，不做 SDK/API 实际降级。 |

### 3.3 业务原子与编排（3 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| B1 | DataArts 任务总览（`ListFactoryTaskOverview`） | DataArts 巡检第一步，取实例状态总览（fail/success/running 等计数），产出 `summary.dataarts_task_overview`。体现 DataArts 两步范式。**只给计数，不返回失败作业名**，无法据此反推需下钻的作业。`query_days=today`（窗口≤1 天）或 `all`（近 7 天）。 |
| B3 | DataArts 作业实例查询（`ListFactoryJobInstancesByName`） | **闭环的数据来源**：对每个用户提供的作业名，以 `status=fail + min_plan_time + max_plan_time` 拉失败实例明细，再按 `job_name` 聚合反推失败作业报告。limit≤1000，窗口≤1 个月（demo 限 ≤7 天）。 |
| C1 | DataArts 巡检编排（精简形态） | B1→B3 的编排桥：先调 B1 取实例状态总览，再对每个用户提供的作业名调 B3（仅 `fail` 状态）拉失败实例，按 `job_name` 聚合反推失败作业，逐条传给 D1 归一化，收集 incomplete。精简掉 B2 作业发现、多状态枚举、长运行判定。 |

### 3.4 归一化与报告（5 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| A13 | 安全字段读取 | 从原始 DataArts 实例记录按别名取安全标量，是 allowlist 的取数基础。 |
| D1 | anomaly 构造 | 把原始实例归一化为 `service/resource_scope/job_name/record_id/status/severity/start/end/duration/diagnosis_route`，输出契约的核心。 |
| D2 | ISO 时间转换 | 报告要求同时给出毫秒时间戳与 Asia/Shanghai ISO，D1 依赖它。 |
| D3 | 时长计算 | `duration_ms` 是 anomaly 必填字段，排序键之一。 |
| D4 | 报告装配 | 去重、排序、summary（含 `dataarts_task_overview`）、coverage、allowlist、diagnosis_routes 一次性产出，闭环终点。 |

### 3.5 入口与编排（4 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| E1 | 配置加载 | 闭环入口：读配置 JSON。 |
| E2 | 配置校验 | 校验 region/project_id/workspace_id/时间窗口/上限，非法即 exit 2。`dataarts_job_names` 可为空（overview-only 模式）；不校验其非空，空值在 C1 运行时按 fail 计数分流。 |
| E3 | CLI 参数解析 | 接受 `--config/--executor/--output`，demo 的用户界面。 |
| E4 | 主编排 | 把上述所有能力串成状态机：凭证门→配置→巡检→报告→退出码。 |

### 3.6 能力清单速查

```text
A1  A2  A3  A4  A12  A13
B1  B3
C1
D1  D2  D3  D4
E1  E2  E3  E4
F1  G2  G3
```

## 4. 推荐附带（非最小，但低成本高收益）

| # | 原子能力 | 理由 |
|---|---|---|
| D5 | 执行计划文档（`--plan`） | 不调云即可打印执行计划，用于无凭证环境演示链路、CI 冒烟。实现成本极低，且能证明"不调云"边界。 |

如纳入，共 21 项。

## 5. 裁剪集（最小 demo 不含）

| 能力 | 归属层 | 裁剪理由 |
|---|---|---|
| A5 SDK 响应归一化 | 基础设施 | 不走 SDK 通道。 |
| A6-A11 endpoint 校验/解析/规范化/HMAC 签名/REST GET | 基础设施 | 不走签名 REST 通道。 |
| B2 DataArts 作业发现 | 业务原子 | KooCLI 7.2.12 不支持 `DataArtsStudio.ListFactoryJobs`；`DGC.ListJobs`（v1）KooCLI 可用但分页不可用（offset>0 返 0，单页上限 1000）。v2 `ListFactoryJobs` REST 签名（ApiGateway SDK）可用且分页正常（offset=page_num，全量 3633 个 SCHEDULING 作业可拉完），但需引入 REST 签名通道 + ApiGateway SDK + `requests` 依赖。最小集由用户直接提供作业名。**B2 作为 §11 扩展路径第一档：纳入后 `dataarts_job_names` 可选，自动发现作业名再走 B3。实现方案见 §13。** |
| B4-B7 MRS/CDM 业务原子 | 业务原子 | 不巡 MRS/CDM。 |
| C2 C3 MRS/CDM 编排 | 编排层 | 不巡 MRS/CDM。 |
| G1 profile 配置命令封装 | 基础设施 | 用户直接用 `hcloud configure set` 配 profile，demo 不封装该命令。 |
| G4 分页驱动 | 基础设施 | 单页安全模式足够。 |
| G5-G7 并发计划/确认门/有界执行 | 基础设施 | 作业数少，串行无 fan-out。 |
| H1-H3 实例/集群列表 | 业务原子 | workspace_id 与作业名由用户直接给。 |
| I1-I3 名称→ID 解析 | 解析层 | 同上。 |

## 6. 最小数据流

```mermaid
flowchart TD
    U[用户: --config dataarts-demo.json] --> E3[E3 参数解析]
    E3 --> E1[E1 配置加载]
    E1 --> E2[E2 配置校验<br/>workspace_id + job_names 非空]
    E2 --> F1{F1 凭证门}
    F1 -- 缺失 --> X2[exit 2]
    F1 -- 通过 --> A1[A1 环境凭证]
    A1 --> C1[C1 DataArts 巡检编排]
    C1 --> B1[B1 ListFactoryTaskOverview<br/>取实例状态总览 query_days=today/all]
    B1 --> A3a[A3 KooCLI 执行]
    A3a --> A4a[A4 环境注入]
    A4a --> Ov[overview 实例计数]
    Ov --> CheckFail{fail > 0?}
    CheckFail -- fail==0 --> ShortCircuit[exit 0 overview-only]
    CheckFail -- fail>0 --> HasNames{dataarts_job_names 非空?}
    HasNames -- 是 --> B3[B3 ListFactoryJobInstancesByName<br/>×job --status=fail 拉失败实例]
    HasNames -- 否 --> B2Gate{AK/SK + api 通道?}
    B2Gate -- 不满足 --> Exit3a[exit 3 fail_without_job_names]
    B2Gate -- 满足 --> B2[B2 ListFactoryJobs REST 签名<br/>三重筛选 → fail jobname 清单]
    B2 --> Prompt[打印清单 + 预估耗时<br/>提示是否进入 B3]
    Prompt -- 确认 --> B3
    Prompt -- 拒绝 --> Exit3b[exit 3 fail_without_job_names]
    B3 --> A3b[A3 KooCLI 执行]
    A3b --> A4b[A4 环境注入]
    A4b --> Ri[失败实例记录列表]
    Ri --> Agg[按 job_name 聚合<br/>反推失败作业]
    Ri --> A12[A12 元数据记录<br/>单通道 + incomplete]
    Ri --> A13[A13 安全字段读取]
    A13 --> D1[D1 anomaly 构造]
    D1 --> D2[D2 ISO 时间]
    D1 --> D3[D3 时长]
    D1 --> An[anomaly 列表]
    Ov --> D4
    An --> D4[D4 报告装配<br/>去重/排序/summary/coverage/routes]
    A12 --> D4
    D4 --> E4[E4 退出码]
    E4 --> R[I-01 JSON 报告 + D-01 路由建议]
```

## 7. 最小输入契约

```json
{
  "region": "cn-north-4",
  "project_id": "<project-id>",
  "workspace_id": "<dataarts-workspace-id>",
  "dataarts_job_names": ["job-a", "job-b"],
  "start_ms": 1785081600000,
  "end_ms": 1785168000000,
  "max_records": 500
}
```

- `workspace_id`：**DataArts demo 必填**。`config.py` 实际允许 `workspace_id` / `mrs_cluster_ids` / `cdm_cluster_ids` 三选一（至少一个源），本 demo 仅用 DataArts 故必填。用户直接提供，不得从 `ListWorkspaces` 推导（[1-运维场景总览.md](1-运维场景总览.md) §1.4.4）。
- `dataarts_job_names`：**可为空**。为空时进入 overview-only 模式：B1 总览仍产出，fail>0 标覆盖不完整（exit 3），fail==0 覆盖完整（exit 0）。非空时给 1–3 个已知作业名走完整 B1→B3 闭环。
- `mrs_cluster_ids`、`cdm_cluster_ids` 省略。
- `long_running_ms` 可省（最小集仅查 `fail`，不做长运行判定）。
- `executor` 默认 `auto`（KooCLI→SDK→API），最小集仅 KooCLI 通道可用时自动降级为单通道；模板固定 `koocli`。
- **时间窗口建议 ≤ 7 天**（`end_ms - start_ms ≤ 604800000`），使 B1 overview 口径与 B3 实例口径一致，回避 §9.1 标注缺口。代码允许 ≤ 31 天。

## 8. 最小输出契约

报告必须包含且仅包含以下顶层段（字段定义与全量契约一致，仅段内数据范围缩小）：

```json
{
  "schema_version": "1.0",
  "scenario": "I-01",
  "read_write_level": "R0",
  "generated_at_asia_shanghai": "...",
  "inspection_window": { "start_ms": ..., "end_ms": ..., "start_asia_shanghai": "...", "end_asia_shanghai": "..." },
  "summary": {
    "total_anomalies": <int>,
    "service_distribution": { "DataArtsStudio": <int> },
    "status_distribution": { "fail": <int> },
    "dataarts_task_overview": { "fail": <int>, "success": <int>, "running": <int>, "...": "..." }
  },
  "anomalies": [ { "service": "DataArtsStudio", "resource_scope": "<workspace-id>", "job_name": "job-a", "...": "...", "diagnosis_route": "D-01" } ],
  "coverage": { "complete": <bool>, "requested_sources": ["dataarts:<workspace-id>"], "incomplete_sources": [] },
  "execution": [ { "operation": "ListFactoryTaskOverview", "channel": "koocli", "...": "..." }, { "operation": "ListFactoryJobInstancesByName", "channel": "koocli", "...": "..." } ],
  "diagnosis_routes": { "DataArtsStudio": "D-01 DataArts batch job failure diagnosis", "MRS": "D-04 ...", "CDM": "D-06 ..." }
}
```

- `summary.dataarts_task_overview` **保留**（B1 产出的计数），这是 DataArts 版与 MRS 版的输出差异。
- `diagnosis_routes` 保留 DataArtsStudio/MRS/CDM 三条（MRS/CDM 为预留，当前无数据）。路由目标 **D-01**（MRS 版为 D-04）。

## 9. demo 必须验证的断言

| # | 断言 | 对应判据 |
|---|---|---|
| 1 | 凭证缺失 → exit 2，不调云 | 判据 1 |
| 2 | 配置缺 `workspace_id` / 时间窗非法 → exit 2 | 判据 1 |
| 3 | `dataarts_job_names` 为空且 B1 fail>0 → 走 B2 自动发现（三重筛选 `job_type=BATCH` + `status=SCHEDULING` + `last_instance_status=fail` 直接产出 fail jobname 清单作为中间结果），打印清单 + 预估耗时，提示用户是否进入 B3 对这些 jobname 在指定时间窗内查 `ListFactoryJobInstances`；用户确认 → 走 B3；用户拒绝或 AK/SK 不可用 → exit 3 标 `fail_without_job_names`；为空且 fail==0 → exit 0 overview-only | 判据 1、4 |
| 4 | 真实环境跑通 → exit 0，`anomalies` 含真实 fail 实例 | 判据 2、3 |
| 5 | `anomalies` 每条仅含 allowlist 字段，无 AK/SK/Token/原始 payload | 判据 3、R0 |
| 6 | `summary.dataarts_task_overview` 与 B1 返回一致 | 判据 3 |
| 7 | `coverage.complete` 与实际取数一致；total > 已取 → truncated + exit 3 | 判据 4 |
| 8 | `diagnosis_routes.DataArtsStudio` = `D-01` | 判据 4 |
| 9 | 所有云操作为 GET，命令行/日志无写操作 | R0 |
| 10 | `--plan`（若纳入 D5）不调云、exit 0 | 边界 |

## 10. DataArts 版 vs MRS 版对比（历史参照）

> MRS 版 spec 已随 spec 精简移除，本表保留为设计决策的历史参照，不指向现存文件。

| 维度 | MRS 版 | DataArts 版（本文档） |
|---|---|---|
| 核心业务原子 | B4（单 API） | B1 + B3（取实例总览 → 拉失败实例反推失败作业两步范式） |
| 编排 | C2 | C1 |
| 用户必填输入 | `mrs_cluster_ids` | `workspace_id` + `dataarts_job_names` |
| 路由目标 | D-04 | D-01 |
| overview 段 | 无 | 有（`dataarts_task_overview`） |
| 时间窗口约束 | 无特殊 | 建议 ≤ 7 天（overview 口径） |
| 原子能力数 | 17 | 20（多 B1、G2、G3） |
| 关键裁剪 | — | B2（KooCLI 不支持 ListFactoryJobs；DGC.ListJobs 分页不可用；v2 REST 签名可用但引入签名通道+SDK 依赖，最小集由用户提供作业名绕过） |
| 闭环步数 | 1 次 API | 1 + N 次 API（1 overview + N 作业×实例） |

DataArts 版多 1 项能力（B1）和 1 个必填输入（`dataarts_job_names`），但能体现 DataArts 独有的"取实例总览 → 拉失败实例反推失败作业"两步范式，且 `summary.dataarts_task_overview` 让输出更丰富。核心权衡是 **B2 的裁剪**：KooCLI 不支持 `ListFactoryJobs`，`DGC.ListJobs` 分页不可用，v2 REST 签名可用但引入签名通道+SDK 依赖；B1 只给实例计数不给失败作业名，最小集由用户提供作业名以保单 KooCLI 通道。

## 11. 从最小到全量的扩展路径

每一步都是在最小集上叠加，不回头改契约：

```text
最小 demo（20 项，DataArts only）
  │
  ├─ +B3 多 status（running-exception / manual-stop / pause / waiting / running）
  │     → 覆盖 DataArts 全异常语义
  ├─ +长运行判定（D3 age ≥ long_running_ms for running/waiting）
  │     → 覆盖长运行/长等待
  ├─ +A6-A11 签名 REST 通道 → 双通道 fallback（KooCLI→REST），去 SDK 依赖
  ├─ +B2 作业发现（v2 ListFactoryJobs REST 签名，见 §13）→ dataarts_job_names 可选
  ├─ +B4 B5 B6 B7 + C2 C3 → 增 MRS + CDM 巡检
  ├─ +G1 profile 配置命令封装 → 用户无需手敲 hcloud configure set
  ├─ +G4 循环分页 → 去单页截断风险
  ├─ +G5 G6 G7 → 多作业并发
  ├─ +H1-H3 I1-I3 → 名称→ID 解析
  └─ +D5 + Markdown 摘要 + overview 口径标注（§9.1） → 完整交付
```

## 12. 落地建议

1. **目录**：实现位于 `huawei-cloud-bigdata-failed-job-inspection/scripts/`（入口 `inspect_failed_jobs.py`，公共能力在 `common/` 包，DataArts API 在 `api/dataarts/`，编排在 `inspectors/dataarts.py`）。用 `--executor=koocli` + DataArts 单 workspace 配置即可跑。若想隔离，可加 `inspect_dataarts_only.py` 薄入口复用现有 `common/` 能力。
2. **配置**：模板目录 `huawei-cloud-bigdata-failed-job-inspection/templates/`，现有 `inspection-input.example.json`；增加 `dataarts-only-demo.json`，只含 §7 字段，预填 1–3 个真实作业名。
3. **窗口**：demo 配置 `end_ms - start_ms` 取 ≤ 604800000（7 天），回避 overview 口径标注缺口。`config.py` 允许 ≤ 31 天。
4. **验证**：按 §9 的 10 条断言写最小冒烟脚本，真实环境跑一次即视为闭环成立。现有测试在 `tests/test_inspector.py`（unittest，57 用例），mock `run_koocli`/`subprocess.run`，不触云。
5. **边界**：demo 仍须遵守 R0——不引入任何写操作，`redact()` 覆盖所有日志输出。
6. **B2 占位**：`api/dataarts/list_jobs.py` 已保留 B2 调用位置并 `raise NotImplementedError("B2 ListFactoryJobs — KooCLI unsupported, requires SDK/REST fallback")`。该 stub 基于 `DataArtsStudio.ListFactoryJobs`（v2，KooCLI 不支持）；实际落地走 v2 `ListFactoryJobs` REST 签名（ApiGateway SDK，KooCLI 7.2.12 不支持该 operation 但 REST 可用且分页正常），实现方案见 §13。

## 13. B2 作业发现实现方案（v2 `ListFactoryJobs` REST 签名）

### 13.1 流程定义

B2 是 I-01 的作业发现环节，**直接产出 fail jobname 清单作为中间结果**，不直接进入 B3：

```text
B2: v2 ListFactoryJobs REST 签名
    ├─ 筛选 job_type=BATCH
    ├─ 筛选 status=SCHEDULING
    └─ 筛选 last_instance_status=fail
    → 产出 fail jobname 清单（中间结果）
    → 打印清单 + 预估耗时
    → 提示用户是否进入 B3（对这些 jobname 在指定时间窗内查 ListFactoryJobInstances）
```

**三重筛选的语义**：
- `job_type=BATCH`：只看批处理作业（实时作业不适用 I-01 失败巡检）。
- `status=SCHEDULING`：只看正在调度的作业（STOPPED/PAUSED 不自动触发新实例）。
- `last_instance_status=fail`：**只看最近一次实例失败的作业**——这是预筛关键，将 B3 调用数从全量 SCHEDULING（3637）压缩到 fail 子集（实测 41），避免对 3600+ 作业全量跑 B3 触发限流。

**`last_instance_status` 字段**：v2 `ListFactoryJobs` 响应中**条件存在**——仅当作业有过至少一次实例时返回。实测 3637 个 SCHEDULING 作业中 3631 有此字段、6 个缺失（从未运行的作业）。字段缺失的作业不可能是 fail，安全跳过。

### 13.2 选型修正

B2 作业发现经历三轮实测选型，最终定为 **v2 `ListFactoryJobs` REST 签名**：

| 方案 | 路径 | 通道 | 分页 | 实测结论 |
|---|---|---|---|---|
| 原 stub | `/v2/{project_id}/factory/jobs` | KooCLI `DataArtsStudio.ListFactoryJobs` | — | KooCLI 7.2.12 不支持该 operation |
| 方案 A | `/v1/{project_id}/jobs` | KooCLI `DGC.ListJobs` | **不可用**（offset>0 返 0） | 单页最多 1000 作业名，total 6466 无法全量拉取 |
| **方案 B（选定）** | `/v2/{project_id}/factory/jobs` | **REST 签名**（ApiGateway SDK） | **可用**（offset=page_num, 步长=1） | 全量 3637 个 SCHEDULING 作业，4 页拉完 |

方案 B 依据：v2 API 规范 [listfactoryjobs-6-2-21.md](../knowledgebase/DataArts-Agent-Unified-KB/04-api/modules/data-development-v2/APIs/listfactoryjobs-6-2-21.md)（`GET /v2/{project_id}/factory/jobs`，支持 `status` query 过滤）；签名 SDK [ApiGateway-python-sdk-2.0.7](../../huawei-sdk-test/ApiGateway-python-sdk-2.0.7/)（`apig_sdk.signer`，AK/SK HMAC-SHA256 签名）；签名文档 https://support.huaweicloud.com/devg-apisign/api-sign-sdk-python.html。

### 13.3 v2 API 契约

`GET https://dayu.<region>.myhuaweicloud.com/v2/{project_id}/factory/jobs`

**Query 参数**（[listfactoryjobs-6-2-21.md:45-88](../knowledgebase/DataArts-Agent-Unified-KB/04-api/modules/data-development-v2/APIs/listfactoryjobs-6-2-21.md#L45-L88)）：

| 参数 | 必选 | 类型 | 说明 | B2 用途 |
|---|---|---|---|---|
| `limit` | 否 | Integer | 每页条数 [1,1000]，默认 100 | 取 1000（最大化每页） |
| `offset` | 否 | Integer | **页码**（非记录偏移），默认 0，步长 1 | 0,1,2,... 翻页 |
| `job_type` | 否 | String | `REAL_TIME`/`BATCH`（默认） | `BATCH`（服务端过滤） |
| `status` | 否 | String | 作业状态（SCHEDULING/STOPPED/PAUSED 等） | `SCHEDULING`（服务端过滤） |
| `job_name` | 否 | String | 作业名 | 不用 |
| `tags` | 否 | String | 作业标签 | 不用 |
| `need_alarms` | 否 | Boolean | 是否返回告警配置 | 不用 |

**Header**：`workspace=<workspace_id>`（必填）。

**响应**：`{"total": <int>, "jobs": [{"name": ..., "job_type": ..., "status": ..., "last_instance_status": ..., "last_instance_end_time": ..., ...}]}`

**关键**：
- v2 有 `status` query 参数，可直接服务端过滤 `SCHEDULING`，无需客户端筛选。
- `last_instance_status` 无 query 参数，须客户端筛选（响应字段条件存在，见 §13.1）。
- `status` 是作业调度状态（非实例失败状态），`last_instance_status` 才是最近实例状态。

### 13.4 实测数据（profile `mb`，workspace `4e60...5168`，2026-08-05）

**B2 v2 REST 全量拉取 + 三重筛选**：

| 指标 | 值 |
|---|---|
| v2 total（SCHEDULING BATCH） | 3637 |
| 分页 | 4 页（1000+1000+1000+637），offset=0/1/2/3 |
| B2 耗时 | 9.1s（4 次 REST 调用） |
| `last_instance_status` 分布 | success: 3590, **fail: 41**, missing: 6 |
| **B2 产出（fail jobname 清单）** | **41 个** |
| 单次 RTT | ~2.7s（首页，含 TLS 握手） |

**B3 `ListFactoryJobInstancesByName` 实测**（KooCLI，`--status=fail`，按 `plan_time` 过滤当天）：

| 指标 | 值 |
|---|---|
| 单次 RTT | 122-408ms，平均 **194ms** |
| 41 个 fail 作业总耗时 | **8.7s**（串行，含 Chinese-name 签名重试） |
| 当天 fail 实例命中 | 23/41 作业有当天 fail 实例 |

**B2→B3 全量预估对比**：

| 策略 | B3 调用数 | 串行耗时 | 评估 |
|---|---|---|---|
| 全量 SCHEDULING（无预筛） | 3637 | **11.8 分钟** | ⚠️ 触发限流（实测 20 路并发 `APIGW.0301`，5 路仍有余波） |
| **三重筛选（本方案）** | **41** | **8 秒** | ✅ 无限流风险，77× 压缩 |

### 13.5 `call()` 签名草案

对齐 B3 [job_instances.py:52](../huawei-cloud-bigdata-failed-job-inspection/scripts/api/dataarts/job_instances.py#L52) 签名风格。新增 REST 签名通道（非 KooCLI），复用 `common/fallback.py` 的 `api_fn` 占位：

```python
"""B2 DataArts 作业发现 — v2 ListFactoryJobs REST 签名。

REST: GET https://dayu.<region>.myhuaweicloud.com/v2/{project_id}/factory/jobs
      ?limit=1000&offset=<page_num>&job_type=BATCH&status=SCHEDULING
      header: workspace=<ws_id>
用 ApiGateway signer 做 AK/SK HMAC-SHA256 签名，绕过 KooCLI 分页限制。
offset 是页码（非记录偏移），步长 1。

三重筛选：job_type=BATCH（服务端）+ status=SCHEDULING（服务端）
        + last_instance_status=fail（客户端，预筛压缩 B3 调用数）。
返回 fail jobname 清单作为中间结果，不直接进入 B3。
"""
from __future__ import annotations
import requests
from typing import Any
from common.credentials import Credentials
from common.config import Config
from common.fallback import execute_with_fallback, ExecutionMeta
from common.fields import value

from common.apig_signer import Signer, HttpRequest

OPERATION = "ListFactoryJobs"
PAGE_SIZE = 1000
TARGET_STATUS = "SCHEDULING"
TARGET_LAST_INSTANCE_STATUS = "fail"


def _rest_fn(config: Config, creds: Credentials, page_num: int) -> dict:
    host = f"dayu.{config.region}.myhuaweicloud.com"
    path = f"/v2/{config.project_id}/factory/jobs"
    query = f"limit={PAGE_SIZE}&offset={page_num}&job_type=BATCH&status={TARGET_STATUS}"
    url = f"https://{host}{path}?{query}"
    headers = {"host": host, "workspace": config.workspace_id}

    sig = Signer()
    sig.Key = creds.ak
    sig.Secret = creds.sk
    r = HttpRequest("GET", url, headers, "")
    sig.Sign(r)
    resp = requests.request("GET", url, headers=r.headers, data="", timeout=30)
    if resp.status_code != 200:
        raise RuntimeError(f"v2 ListFactoryJobs HTTP {resp.status_code}: {resp.text[:200]}")
    return resp.json()


def _extract_jobs(raw: Any) -> tuple[list[dict], int]:
    data = raw if isinstance(raw, dict) else {}
    jobs = data.get("jobs") or []
    if not isinstance(jobs, list):
        jobs = [jobs] if jobs else []
    total = value(data, "total", default=len(jobs))
    try:
        total = int(total)
    except (TypeError, ValueError):
        total = len(jobs)
    return jobs, total


def call(
    config: Config,
    executor: str,
    creds: Credentials,
    execution: list[ExecutionMeta],
    available_channels: set[str] | None = None,
) -> tuple[list[str], ExecutionMeta, bool]:
    """B2: 全量分页拉取 SCHEDULING BATCH 作业，客户端筛选 last_instance_status=fail。

    返回 (fail_job_names, meta, truncated)。
    - 服务端过滤：job_type=BATCH + status=SCHEDULING。
    - 客户端过滤：last_instance_status == "fail"（字段缺失视为非 fail，跳过）。
    - offset 是页码，步长 1，循环直到累计 >= total 或某页返回 0。
    - 需要 creds 持有真实 AK/SK（env 来源）；profile 来源的掩码不可用。
    - truncated=True 表示未拿全量（B2 失败或分页中断）。
    """
    fail_names: list[str] = []
    page = 0
    truncated = False
    last_meta = ExecutionMeta(operation=OPERATION, incomplete=True)

    while True:
        payload, meta = execute_with_fallback(
            f"{OPERATION}:page={page}", executor, creds,
            api_fn=lambda: _rest_fn(config, creds, page),
            available_channels=available_channels,
        )
        execution.append(meta)
        last_meta = meta
        if not payload:
            break
        jobs, total = _extract_jobs(payload)
        for j in jobs:
            name = value(j, "name", default="")
            lis = value(j, "last_instance_status", default="")
            if name and str(lis) == TARGET_LAST_INSTANCE_STATUS:
                fail_names.append(str(name))
        if not jobs or len(fail_names) >= total:
            break
        page += 1

    if last_meta.incomplete and not fail_names:
        return [], last_meta, False
    truncated = last_meta.incomplete
    return fail_names, last_meta, truncated
```

### 13.6 C1 编排接入点

`inspectors/dataarts.py` 第 76 行 `job_names = config.dataarts_job_names` 改为：

```python
job_names = config.dataarts_job_names
if not job_names and overview.get("fail", 0) > 0:
    # 无作业名但有失败实例：走 B2 三重筛选发现 fail jobname 清单
    job_names = _prompt_b2_then_b3(config, creds, cred_source, execution, available_channels)
    if not job_names:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:fail_without_job_names")
        return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}
```

`_prompt_b2_then_b3()` 逻辑：

```python
def _prompt_b2_then_b3(config, creds, cred_source, execution, available_channels):
    """无作业名时走 B2 三重筛选产出 fail jobname 清单，提示是否进入 B3。

    AK/SK 需求：B2 走 v2 REST 签名通道，需要真实 AK/SK（env 来源）。
    KooCLI profile 的掩码不可用于 HMAC-SHA256 签名，仅 KooCLI profile 时 B2 不可用。
    这道关卡由三层检查联合表达：
      1. creds is not None 且 cred_source == "env" → 有真实 AK/SK。
      2. available_channels 含 "api" → REST 通道未被凭证门关闭。
      3. executor in ("auto", "api") → 用户未显式锁定非 api 通道。

    1. 检查是否有真实 AK/SK（B2 REST 签名需要）。
    2. 调 B2.call() 拿 fail jobname 清单（中间结果）。
    3. 打印清单 + 预估 B3 耗时（0.194s/作业）。
    4. 交互式确认是否进入 B3；非交互式默认跳过（I01_YES=1 强制启用）。
    5. 用户确认 → 返回 fail jobname 清单；用户拒绝 → 返回 []。
    """
    import sys, os

    # B2 REST 签名需要真实 AK/SK：creds 非空且来源是 env（非 profile/missing）
    has_real_aksk = creds is not None and cred_source == "env"
    # REST 通道可用性：available_channels 含 "api" 且 executor 允许 api
    api_available = "api" in (available_channels or set()) and config.executor in ("auto", "api")
    if not has_real_aksk or not api_available:
        print(
            "检测到失败实例但未提供作业名。"
            "可通过 B2 自动发现 fail 作业（v2 ListFactoryJobs REST 签名），"
            "但需要真实 AK/SK 环境变量（KooCLI profile 的掩码不可用于 REST 签名）。",
            file=sys.stderr,
        )
        print(
            "请配置环境变量后重新运行：\n"
            "  export HUAWEICLOUD_SDK_AK=\"<your-ak>\"\n"
            "  export HUAWEICLOUD_SDK_SK=\"<your-sk>\"\n"
            "  python3 scripts/inspect_failed_jobs.py --config <config.json>",
            file=sys.stderr,
        )
        return []

    from api.dataarts import list_jobs as B2
    fail_names, b2_meta, b2_truncated = B2.call(
        config, config.executor, creds, execution,
        available_channels=available_channels,
    )
    if b2_meta.incomplete:
        return []
    if not fail_names:
        print("B2 未发现 last_instance_status=fail 的 SCHEDULING 批处理作业。", file=sys.stderr)
        return []

    # 打印 fail jobname 清单（中间结果）+ 预估 B3 耗时
    print(f"B2 发现 {len(fail_names)} 个 fail 作业（last_instance_status=fail）：", file=sys.stderr)
    for n in fail_names:
        print(f"  - {n}", file=sys.stderr)
    est_b3 = len(fail_names) * 0.194
    print(f"预估 B3 耗时：{est_b3:.1f}s（{len(fail_names)} 作业 × 0.194s/作业）", file=sys.stderr)

    # 交互式确认是否进入 B3
    if not sys.stdin.isatty() or os.environ.get("I01_YES"):
        if os.environ.get("I01_YES") != "1":
            print("非交互式环境，跳过 B3。设置 I01_YES=1 以启用。", file=sys.stderr)
            return []
    else:
        answer = input("是否对这些作业查询失败实例（B3）？[y/N] ")
        if answer.lower() not in ("y", "yes"):
            return []

    return fail_names[:config.max_jobs]
```

接入后 `dataarts_job_names` 变为可选：用户提供则直接用（跳过 B2），不提供且 fail>0 则走 B2 三重筛选产出 fail 清单 → 提示 → B3。`config.py` 无需改动（`dataarts_job_names` 已允许空）。

**AK/SK 需求的三层关卡**（B2 进入条件，三层同时成立才调 B2）：

| 关卡 | 检查 | env 完整 | 仅 KooCLI profile | 都没有 |
|---|---|---|---|---|
| 1 真实 AK/SK | `creds is not None and cred_source == "env"` | ✅ | ❌（creds=None） | ❌（creds=None） |
| 2 REST 通道可用 | `"api" in available_channels` | ✅（channels 含 api） | ❌（channels={"koocli"}） | ❌（channels=∅，exit 2 已拦截） |
| 3 executor 允许 | `config.executor in ("auto","api")` | 取决于配置 | 取决于配置 | — |

任一关卡不满足 → 打印环境变量配置提示 + `return []` → 标 `fail_without_job_names`（exit 3），**不调 B2、不调 B3**。

**交互式/非交互式兼容**：
- 交互式（stdin 是 tty）：B2 产出清单 → 打印 + 预估耗时 → 等待 `y/N` 确认进入 B3。
- 非交互式（stdin 非 tty，如 CI/脚本管道）：默认跳过 B3，标 `fail_without_job_names`（exit 3）。设 `I01_YES=1` 强制启用。
- AK/SK 不可用（仅 KooCLI profile 或无凭证）：打印环境变量配置提示，返回空（exit 3）。

### 13.7 输出契约影响

- `execution` 段新增 B2 分页调用记录 `{"operation": "ListFactoryJobs:page=0", "channel": "api", ...}`（每页一条）。
- `coverage.incomplete_sources` 新增 `dataarts:<ws>:jobs_discovery_failed` / `jobs_discovery_truncated` 标记。
- `anomalies`/`summary`/`diagnosis_routes` 不变——B2 只产 fail jobname 清单（中间结果），不产 anomaly。
- 退出码不变：B2 失败标 incomplete（exit 3），不 raise；B2 成功但无 fail 作业 → fail==0 短路（exit 0）。

### 13.8 测试要点

mock `requests.request` 返回 `{"jobs": [{"name": "job-a", "status": "SCHEDULING", "last_instance_status": "fail"}, ...], "total": N}`，断言：
1. `dataarts_job_names` 为空时触发 B2 调用，`job_names` 仅含 `last_instance_status=fail` 的作业。
2. `dataarts_job_names` 非空时跳过 B2，直接用配置值。
3. 分页循环：offset=0/1/2/...，步长 1，直到累计 >= total。
4. `last_instance_status` 缺失或非 `fail` 的作业被过滤掉。
5. B2 响应 `total > 已取` 且分页中断 → `truncated=True`，标 `jobs_discovery_truncated`。
6. B2 REST 失败 → `meta.incomplete=True`，标 `jobs_discovery_failed`，不 raise。
7. 签名头 `Authorization`/`X-Sdk-Date` 正确生成，`workspace` header 拼入。

### 13.9 边界与风险

- **R0 保持**：v2 `ListFactoryJobs` 是 GET 只读，不破坏 R0。
- **通道**：B2 走 REST 签名通道（`api`），非 KooCLI。需要 `creds` 持有真实 AK/SK（env 来源）；KooCLI profile 来源的掩码不可用于签名。`available_channels` 需含 `"api"`，否则 `execute_with_fallback` 抛 `CredentialConfigError`（exit 2）。
- **签名 SDK 依赖**：需将 `apig_sdk/`（ApiGateway-python-sdk-2.0.7）复制到 `scripts/common/apig_signer/` 或 vendor 路径，并添加 `requests` 依赖。签名代码见 [huawei-sdk-test/ApiGateway-python-sdk-2.0.7/apig_sdk/signer.py](../../huawei-sdk-test/ApiGateway-python-sdk-2.0.7/apig_sdk/signer.py)。
- **endpoint**：`https://dayu.<region>.myhuaweicloud.com`，由 region 决定。实测 `cn-east-3` 可用。
- **workspace header 必填**：不传报 `DLF.20913`（误导性"免费版不可用"），带 workspace 后正常。
- **offset 是页码**：步长 1（非记录偏移量）。实测 limit=1000 时 4 页拿完 3637 条。
- **`last_instance_status` 条件存在**：仅当作业有过至少一次实例时返回。字段缺失的作业不可能是 fail，安全跳过。
- **限流警告**：**切勿对全量 SCHEDULING 作业（3600+）无预筛跑 B3**——实测 20 路并发触发 `APIGW.0301`（"Incorrect IAM authentication information: AK ... failed to reach the limit, forbidden"），5 路仍有余波。三重筛选将 B3 调用数压缩到 fail 子集（实测 41），串行 8 秒完成，无限流风险。

### 13.10 探针脚本

实测探针位于 [huawei-sdk-test/list_factory_jobs_rest_probe.py](../../huawei-sdk-test/list_factory_jobs_rest_probe.py)，覆盖：
- U1：单页调用（offset=0, limit=1000, status=SCHEDULING）
- U2：offset 分页语义确认（limit=2, offset=0/1/2 对比）
- U3：全量分页拉取（offset 步长=1，直到累计 >= total）

运行：`cd huawei-sdk-test && HUAWEICLOUD_SDK_AK=... HUAWEICLOUD_SDK_SK=... python3 list_factory_jobs_rest_probe.py`

