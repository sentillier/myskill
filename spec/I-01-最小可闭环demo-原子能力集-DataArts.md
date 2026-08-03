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
| 执行通道 | **仅 KooCLI**（A3+A4） | B1 `ListFactoryTaskOverview` 与 B3 `ListFactoryJobInstancesByName` 均被 KooCLI 7.2.12 原生支持，无需 SDK/REST fallback。**关键：B2 `ListFactoryJobs` 不被 KooCLI 支持，因此必须由用户直接提供作业名，跳过 B2，才能保持单 KooCLI 通道。** |
| 作业名来源 | **用户提供 `dataarts_job_names`**（可为空） | 作业没有"失败"状态，`ListFactoryTaskOverview` 只返回实例状态计数、不返回失败作业名，无法从总览反推需下钻的作业。跳过 B2 作业发现（KooCLI 不支持），由用户直接给作业名。为空时进入 overview-only 模式：B1 总览仍产出，fail>0 标覆盖不完整（exit 3），fail==0 覆盖完整（exit 0）。 |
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
| B2 DataArts 作业发现 | 业务原子 | KooCLI 不支持；用户直接提供作业名，跳过此步以保单通道。**这是 DataArts 最小集的关键裁剪——若未来要做"作业名自动发现"，必须引入 SDK 或 REST 通道，最小集不再成立。** |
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
    C1 --> B3[B3 ListFactoryJobInstancesByName<br/>×job --status=fail 拉失败实例]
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
| 3 | `dataarts_job_names` 为空且 B1 fail>0 → exit 3 标 `fail_without_job_names`；为空且 fail==0 → exit 0 overview-only | 判据 1、4 |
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
| 关键裁剪 | — | B2（KooCLI 不支持，靠用户提供作业名绕过） |
| 闭环步数 | 1 次 API | 1 + N 次 API（1 overview + N 作业×实例） |

DataArts 版多 1 项能力（B1）和 1 个必填输入（`dataarts_job_names`），但能体现 DataArts 独有的"取实例总览 → 拉失败实例反推失败作业"两步范式，且 `summary.dataarts_task_overview` 让输出更丰富。核心权衡是 **B2 的裁剪**：KooCLI 不支持 `ListFactoryJobs`，且 B1 只给实例计数不给失败作业名，必须由用户提供作业名才能保持单通道最小集。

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
  ├─ +B2 作业发现（需 SDK 或 REST 通道）→ dataarts_job_names 可选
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
6. **B2 占位**：`api/dataarts/list_jobs.py` 已保留 B2 调用位置并 `raise NotImplementedError("B2 ListFactoryJobs — KooCLI unsupported, requires SDK/REST fallback")`，便于后续扩展时直接接入。
