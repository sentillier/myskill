# D-01 最小可闭环 Demo —— DataArts Studio 批作业失败诊断

> 依据：[运维场景整理.md](运维场景整理.md)（D-01 场景与执行链）+ [华为云MRS_DataArts_LTS_只读OpenAPI清单_KooCLI支持标注.md](华为云MRS_DataArts_LTS_只读OpenAPI清单_KooCLI支持标注.md)（API 通道支持矩阵）
>
> 本文档与 [I-01-最小可闭环demo-原子能力集-DataArts.md](I-01-最小可闭环demo-原子能力集-DataArts.md) 并列。I-01 产出失败实例清单并路由到 D-01；D-01 接收单个失败实例，下钻到失败节点、根因分类与恢复建议。两者构成"巡检发现 → 诊断定位"的 handoff。

> **评审结论（2026-08-03）：通过。** KooCLI 7.2.12 不提供 `OBS ShowObject`，B11 正式改用 `hcloud OBS cat <obs-uri>`。该命令读取 `~/.obsutilconfig`，不读取 KooCLI profile；因此 D-01 必须独立检查 OBS 配置与 region，并以目标对象实际读取结果验证能力。
>
> **后续修订（2026-08-03）**：`~/.obsutilconfig` 中的 AK/SK 为加密密文，无法与 KooCLI profile 的掩码 AK/SK 可靠比对。F2 取消 AK 指纹一致性要求，改为“region 静态检查 + `hcloud OBS cat <logPath>` 实际读取验证”；AK/SK 是否正确由用户通过 `hcloud obs config -interactive` 自行确认。

## 1. 什么叫"最小可闭环"

闭环指从单个失败实例输入到合规诊断产出的完整链路一次跑通，每一段都有对应原子能力支撑，不存在断点：

```text
配置校验 → 凭证门 → OBS 配置与 region 静态门 → 实例详情与节点清单 → 失败节点定位 → 目标日志实际读取验证(`hcloud OBS cat`) → 引擎边界判定 → 根因分类 → 恢复建议 → 诊断报告 + 退出码
```

最小指在保持闭环的前提下，裁掉一切非必需的服务下钻、通道与跨服务路由，使 demo 仍能体现 D-01 的核心价值——"由失败实例定位到失败节点、拉取直接错误堆栈、按节点类型判定引擎边界、给出根因分类与可恢复建议"，且只读边界（R0 查证据 + 下载 OBS 日志对象）与建议边界（R1 只建议不执行）可被验证。

**判据（四条同时成立）：**

1. 能接受一份真实配置 JSON（含 job_name + instance_id）并完成校验。
2. 能确认输入、显式 KooCLI profile（如有）与 OBS endpoint 的 region 一致，并用 `hcloud OBS cat` 成功取回真实失败节点日志正文。
3. 能把证据归一化为符合 D-01 输出契约的诊断报告（含根因类别、失败节点、引擎边界、错误堆栈、恢复建议）。
4. 报告中 `summary.confidence`、`evidence`、`service_boundary`、`recommended_actions` 四段语义正确，退出码符合契约（0 诊断完整 / 2 输入、配置、认证或授权错误 / 3 证据不完整）。

## 2. 选型决策

| 决策点 | 选择 | 理由 |
|---|---|---|
| 服务 | **仅 DataArts Studio** | 用户指定。D-01 执行链前三步全在 DataArts 域内：实例详情与节点清单 → 失败节点日志 → 输入输出表。后续引擎侧下钻（DLI/DWS/MRS/CDM）为跨服务路由，裁掉。 |
| 执行通道 | **hcloud 双配置通道** | `DGC ShowJobInstance` 与 `DataArtsStudio ListJobInputOutputTables` 使用 KooCLI profile/env；节点日志使用 `hcloud OBS cat`。KooCLI 7.2.12 没有 `OBS ShowObject`，不得再把它作为真实执行命令。`OBS cat` 底层读取 `~/.obsutilconfig`，不继承 `--cli-profile`。SDK 调用与 fallback 编排暂不实现。 |
| 凭证来源 | **DataArts 身份 + 独立 OBS 配置** | DataArts 查询使用显式 KooCLI profile（提供 `--profile` 时）或 env AK/SK；OBS 日志读取使用默认 `~/.obsutilconfig`。OBS AK/SK 为加密密文，不做跨配置比对。仅静态检查 region，并以目标对象实际读取结果验证 OBS 能力。 |
| 诊断起点 | **用户提供 job_name + instance_id** | D-01 从单个失败实例出发。instance_id 由 I-01 报告的 `anomalies[].record_id` 提供（handoff），无需再调 B3 列实例。裁掉 B3。 |
| 状态范围 | **仅 `fail`** | 最小集只诊断失败实例。`running-exception / manual-stop / skip-by-depend` 为同链路附加状态，属扩展。 |
| 节点下钻 | **DGC ShowJobInstance → `hcloud OBS cat`** | `DGC ShowJobInstance` 取实例级 status/planTime/executeTime 及 nodes[]（各节点 nodeName/status/type/queue/logPath/retryTimes）；从 nodes[] 筛 status=fail 取 logPath；校验路径后执行 `hcloud OBS cat <logPath>`，从标准输出读取错误堆栈。节点 type 字段直接支撑 J4 引擎边界判定，无需 ShowJobDetail。 |
| 下游影响 | **ListJobInputOutputTables（KooCLI）** | 取作业输入输出表，识别受影响下游表。`DataArtsStudio ListJobInputOutputTables` 已通过 KooCLI 7.2.12 实机核验。裁掉 `ShowLineage` 血缘。 |
| 节点日志 | **`hcloud OBS cat`** | 从失败节点 `logPath` 读取 OBS 日志对象，取直接错误堆栈作为 E2 证据。路径必须是合法的 `obs://<bucket>/<object>` URI，bucket 与 object 均非空；对象名称及后缀不作限制。不满足时不得执行命令，按证据不完整 exit 3。参考命令（`.job` 仅为该样例的对象后缀，不是通用约束）：`hcloud OBS cat obs://bdp-dataarts-standard-obs/dataarts/cloud-product/inno/log/4xxxb705168/dm_inno.xxx_proportion_week_di/2026-07-31_14_21_51.132/dm_inno.xxx_proportion_week_di/dm_inno.xxx.job`。LTS 日志检索仍不做。 |
| 跨服务路由 | **只判定边界，不路由** | J4 按失败节点 type 判定引擎边界（DLISQL/DLISpark→DLI、DWSSQL→DWS、MRSSpark/MapReduce→MRS、CDMJob→CDM），但最小集不转 D-04/D-06（只标 `service_boundary`，`limitations` 注明"跨服务路由未实现"）。 |
| 恢复建议 | **重跑/补数/依赖解除三分类** | J3 按根因产出建议：SQL 错误→修复后重跑、数据缺失→补数、依赖失败→解除依赖后重跑。只产出建议（R1），不执行（不 W1）。 |
| 分页 | **单页安全模式** | B8 为单对象查询，无分页需求；B10 若返回多表，取首页并标 truncated；B11 读取单个 OBS 对象。 |
| 并发 | **串行** | 2 次 KooCLI 调用与 1 次 `hcloud OBS cat` 有依赖顺序（实例→节点日志→表），串行执行。 |

### 2.1 OBS 配置与读取能力门

静态门在配置校验与 DataArts 凭证门之后、任何云调用之前执行。显式提供 `--profile` 时，通过 `hcloud configure show --cli-profile=<profile> --cli-output=json` 读取明文 region；否则以输入 `region` 为当前 region。不允许静默切换身份。

| 条件 | 预期行为 |
|---|---|
| `~/.obsutilconfig` 不存在或不可读 | 中断，exit 2，不调云 |
| 显式 KooCLI profile 的 region 与输入 `region` 不一致 | 中断，exit 2，不调云 |
| 无法从 OBS endpoint 提取 region，或 OBS region 与当前 DataArts region 不一致 | 中断，exit 2，不调云 |
| 输入、显式 profile（如有）与 OBS endpoint 的 region 均一致 | 允许进入 B8；定位失败节点后由 B11 验证实际读取能力 |

- 默认从 `~/.obsutilconfig` 读取配置，仅提取 endpoint 中的 region；不得读取、解密、比较或输出其中的 AK/SK。
- OBS endpoint 接受可无损规范化的 `obs.<region>.myhuaweicloud.com` 形式（可带 `http://`/`https://` 和尾部 `/`），region 从该主机名中提取；不得忽略区域差异。
- `SKILL.md` 必须在进入诊断/巡检、检查 `hcloud OBS` 配置时提示用户运行 `hcloud obs config -interactive`，自行确认 OBS AK/SK 配置准确；Skill 不自动执行该命令，也不根据密文推断凭证一致性。
- 本地 OBS 配置或 region 检查失败时，提示用户修正 endpoint，并同时提示运行 `hcloud obs config -interactive` 检查 AK/SK。
- D-01 **不得自动执行** `hcloud OBS config`。该命令会修改本地 `~/.obsutilconfig`，超出诊断只读边界；用户完成配置后重新运行诊断。

`hcloud OBS cat <logPath>` 是最终能力验证，错误必须分类处理：

| 结果 | 处理 |
|---|---|
| 读取成功且正文非空 | OBS 配置可用于本次诊断，继续解析日志 |
| 认证失败或拒绝访问 | 中断，exit 2；提示重新执行 `hcloud OBS config -i=你的AK -k=你的SK -e=obs.<region>.myhuaweicloud.com`，并提示 `hcloud obs config -interactive` |
| 对象不存在 | exit 3；报告 `logPath`/对象不存在，不得表述为凭证不一致 |
| endpoint/region 错误 | exit 2；给出 region/endpoint 修正提示，并提示 `hcloud obs config -interactive` |
| DNS、连接或超时等网络错误 | exit 3；给出网络配置提示，并提示 `hcloud obs config -interactive` |
| 正文为空或其他读取错误 | exit 3；标记 OBS 日志证据不完整 |

## 3. 最小原子能力集

共 **22 项**，按层分组。编号沿用 [I-01-原子能力梳理与拆分.md] 体系，新增 J 系列（诊断逻辑）与 B8/B10/B11（业务原子）、D5/D6（计划文档与诊断报告装配），并新增 F2（OBS 配置与 region 静态门）。

### 3.1 凭证与安全门（6 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| A1 | 环境变量凭证加载 | 凭证闭环起点：env 完整时 KooCLI 可用 env 注入签名。仅 profile 时 hcloud 自读 profile，A1 不产出 Credentials 但通道仍可用。 |
| A2 | 凭证脱敏 | R0/R1 安全基线：诊断报告与日志不得含 AK/SK/token，evidence 段也要脱敏。 |
| F1 | 凭证 fail-fast 门 | 第一个运行时身份检查，当前 DataArts 凭证缺失即 exit 2，避免后续无意义云调用。 |
| G2 | KooCLI profile 存在性检测 | 用于区分"有 env"vs"仅 profile"。两者均可运行 D-01（KooCLI 通道），仅 profile 时 hcloud 自读 profile。 |
| G3 | 凭证统一入口 | `resolve_credentials()` 返回 `(Credentials\|None, source, channels)`。D-01 要求 `channels` 含 `koocli`；env 完整→`{koocli, sdk, api}`；仅 profile→`{koocli}`；皆无→`set()` → exit 2。 |
| F2 | OBS 配置与 region fail-closed 门 | 确认默认 `~/.obsutilconfig` 存在且可读；比较输入 region、显式 KooCLI profile region 与 OBS endpoint region。缺失、不可解析或不一致时 exit 2，不执行云调用。不得读取或比较 OBS AK/SK；`SKILL.md` 须提示用户以 `hcloud obs config -interactive` 自行确认 AK/SK。 |

### 3.2 执行通道（1 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| A3 | hcloud 子进程调用 | DataArts 命令为 `hcloud DGC ShowJobInstance`、`hcloud DataArtsStudio ListJobInputOutputTables`，使用 KooCLI profile/env 及 JSON 输出；OBS 日志命令为 `hcloud OBS cat <obs-uri>`，读取 `~/.obsutilconfig` 并以标准输出作为日志正文。B11 不追加 `--cli-profile`、`--cli-output=json` 或 AK/SK 命令行参数。执行元数据由各调用点记录，不做 fallback 编排。 |

### 3.3 业务原子（3 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| B8 | 实例详情与节点清单（`DGC ShowJobInstance`） | **诊断入口**（KooCLI）：按 job_name + instance_id 取实例级 status/planTime/startTime/endTime/executeTime/instanceType 及 nodes[]（各节点 nodeName/status/type/queue/logPath/retryTimes/inputRowCount）。支撑 J1 失败节点定位 + J4 引擎边界判定（type 字段）。 |
| B11 | 节点日志读取（`hcloud OBS cat`） | **E2 证据与最终能力验证**：输入 B8 失败节点的 `logPath`；只接受 bucket 与 object 均非空的合法 `obs://<bucket>/<object>` URI，不限制 object 后缀，并以参数数组执行，不得通过 shell 拼接。成功则继续 J2；认证失败/拒绝访问或 endpoint 错误 exit 2；对象不存在、网络错误、正文为空或其他读取错误 exit 3，并按 §2.1 分类提示。 |
| B10 | 作业输入输出表（`ListJobInputOutputTables`） | 取作业输入表与输出表，识别受影响下游。支撑 `affected_objects` 段。`DataArtsStudio ListJobInputOutputTables` 走 KooCLI。 |

### 3.4 诊断逻辑（4 项，新增 J 系列）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| J1 | 失败节点定位 | 从 B8 nodes[] 筛 status=fail，提取 nodeName + type + logPath + queue。若 nodes[] 为空或未含失败节点，标 evidence 不完整（exit 3）。 |
| J2 | 根因分类 | 按节点 type（B8）+ 错误堆栈（B11 OBS 日志正文）分类根因：`sql-error` / `resource-insufficient` / `dependency-failed` / `data-quality` / `cdm-link-failure` / `mrs-job-failure` / `unknown`。错误堆栈来自 OBS 日志，比 error_message 更直接。不凭单一关键词下唯一结论（D-01 非目标）。 |
| J3 | 恢复建议生成 | 按根因 + 状态产出建议：`rerun`（修复后重跑）/ `backfill`（补数）/ `dependency-release`（解除依赖后重跑）。每条含 `eligible` + `prerequisite`。只建议不执行（R1）。 |
| J4 | 引擎边界判定 | 按失败节点 type 字段定界：`DLISQL`/`DLISpark`→`DLI`、`DWSSQL`→`DWS`、`MRSSpark`/`MapReduce`→`MRS`（标边界，不转 D-04/D-05）、`CDMJob`→`CDM`（标边界，不转 D-06）、其他→`DataArtsStudio`。最小集只判定不路由。 |

### 3.5 归一化与报告（4 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| D2 | ISO 时间转换 | 报告 evidence 段需 Asia/Shanghai ISO 时间。复用 I-01 实现。 |
| D3 | 时长计算 | 实例执行时长 `duration_ms` 用于 severity 判定与建议。复用 I-01 实现。 |
| D5 | 执行计划文档（`--plan`） | 不调云即可打印诊断执行计划，用于无凭证环境演示链路、CI 冒烟。实现成本极低，且能证明"不调云"边界。 |
| D6 | 诊断报告装配 | **D-01 闭环终点**：装配 `scene_id/scope/summary/affected_objects/evidence/service_boundary/recommended_actions/write_actions_executed/limitations`，apply evidence 脱敏，产出合法 JSON。与 I-01 的 D4（巡检报告）不同。 |

### 3.6 入口与编排（4 项）

| # | 原子能力 | 为什么最小集必须有 |
|---|---|---|
| E1 | 配置加载 | 闭环入口：读诊断配置 JSON。 |
| E2 | 配置校验 | 校验 region/project_id/workspace_id/job_name/instance_id，非法即 exit 2。instance_id 必填（诊断起点）。 |
| E3 | CLI 参数解析 | 接受 `--config/--executor/--profile/--output`，demo 的用户界面。 |
| E4 | 主编排 | 把上述所有能力串成状态机：配置→F1 凭证门→F2 OBS 配置与 region 静态门→B8→J1→logPath 校验→B11 实际读取验证→B10→J2→J3→J4→D6→退出码。 |

### 3.7 能力清单速查

```text
A1  A2  A3
B8  B10  B11
J1  J2  J3  J4
D2  D3  D5  D6
E1  E2  E3  E4
F1  F2  G2  G3
```

## 4. 推荐附带（非最小，但低成本高收益）

当前最小集已纳入 D5（`--plan`）。暂无其他推荐附带项。

## 5. 裁剪集（最小 demo 不含）

| 能力 | 归属层 | 裁剪理由 |
|---|---|---|
| A4 KooCLI 环境注入 | 执行通道 | A3 已含子进程调用；env 注入复用 I-01 实现，不单列。 |
| A5 SDK 调用 | 执行通道 | 暂不实现 SDK 通道。当前三个 API 均走 KooCLI。 |
| A6-A11 endpoint 校验/解析/HMAC 签名/REST GET | 基础设施 | 不走签名 REST 通道。 |
| A12 fallback 编排 | 执行通道 | 暂不实现多通道 fallback。单 KooCLI 通道，调用点直接记录元数据。 |
| B3 ListFactoryJobInstancesByName | 业务原子 | 用户直接提供 instance_id（来自 I-01 handoff），无需列实例。 |
| B9 ShowJobDetail | 业务原子 | `DGC ShowJobInstance` 的 nodes[] 已含节点 type 字段，直接支撑 J4 引擎边界判定，无需再调 ShowJobDetail。 |
| ShowLineage / 血缘查询 | 业务原子 | 邀测能力，且最小集只需表级影响（B10 足够），不需全血缘图。 |
| LTS 日志检索 | 业务原子 | 最小集从 OBS 节点日志（B11）取直接错误堆栈，证据比 LTS 更直接；LTS 检索为扩展。 |
| 跨服务路由（D-04/D-06） | 编排层 | J4 只判定引擎边界，不转诊断。 |
| 多状态诊断（running-exception/manual-stop/skip-by-depend） | 诊断逻辑 | 最小集仅 `fail`。 |
| 多实例批量诊断 | 编排层 | 最小集单实例。 |
| G4 分页驱动 | 基础设施 | 单对象查询无分页；B10 多表取首页标 truncated。 |
| G5-G7 并发/确认门/有界执行 | 基础设施 | 2 次 KooCLI + 1 次 `hcloud OBS cat` 串行，无 fan-out。 |
| H1-H3 I1-I3 名称→ID 解析 | 解析层 | workspace_id/job_name/instance_id 均由用户直接给。 |

## 6. 最小数据流

```mermaid
flowchart TD
    U[用户: --config d-01-demo.json<br/>job_name + instance_id] --> E3[E3 参数解析]
    E3 --> E1[E1 配置加载]
    E1 --> E2[E2 配置校验<br/>workspace_id + job_name + instance_id 必填]
    E2 --> F1{F1 DataArts 凭证门}
    F1 -- 缺失 --> X2[exit 2<br/>无任何可用通道]
    F1 -- env 或 profile --> A1[A1 当前 DataArts 身份<br/>环境凭证或 profile]
    A1 --> F2{F2 OBS 配置与 region 静态门}
    F2 -- 缺失/不可解析/region 不一致 --> X3[exit 2<br/>提示 endpoint 修正<br/>提示 interactive 检查 AK/SK]
    F2 -- region 一致 --> B8[B8 DGC ShowJobInstance<br/>KooCLI 取实例详情+nodes]
    B8 --> A3a[A3 KooCLI 调用]
    A3a --> Inst[实例: status/planTime/executeTime<br/>nodes: name/status/type/queue/logPath]
    Inst --> J1[J1 失败节点定位<br/>筛 status=fail 取 logPath]
    J1 --> P{logPath 合法?<br/>obs://bucket/object}
    P -- 否 --> X4[exit 3<br/>证据不完整]
    P -- 是 --> B11[B11 hcloud OBS cat<br/>读取节点日志]
    B11 --> A3b{A3 hcloud OBS 调用<br/>实际读取验证}
    A3b -- 成功且非空 --> Log[日志正文: 错误堆栈]
    A3b -- 认证失败/拒绝访问/endpoint 错误 --> X5[exit 2<br/>提示重新配置 OBS<br/>提示 interactive]
    A3b -- 对象不存在/网络错误/空正文 --> X6[exit 3<br/>按错误类型报告]
    Log --> J2[J2 根因分类<br/>按节点 type + 错误堆栈]
    Inst --> J4[J4 引擎边界判定<br/>按节点 type 定界]
    A1 --> B10[B10 ListJobInputOutputTables<br/>KooCLI 取输入输出表]
    B10 --> A3c[A3 KooCLI 调用]
    A3c --> Tables[输入输出表列表]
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
    A3a --> Meta[执行元数据]
    A3b --> Meta
    A3c --> Meta
    Meta --> D6
    D6 --> E4[E4 退出码]
    E4 --> R[D-01 诊断报告 JSON<br/>根因+错误堆栈+引擎边界+建议]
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
- `executor`：固定 `koocli`，表示 DataArts API 走 KooCLI；B11 固定调用 `hcloud OBS cat`。保留参数以与 I-01 CLI 形态一致，目前仅 `koocli` 有效。
- **DataArts 凭证要求**：环境变量 `HUAWEI_CLOUD_ACCESS_KEY_ID` + `HUAWEI_CLOUD_SECRET_ACCESS_KEY`（或等价名）或 KooCLI profile 至少一项。两者皆无 → exit 2。
- **OBS 配置要求**：默认 `~/.obsutilconfig` 必须存在且可读；输入 region、显式 KooCLI profile region 与 OBS endpoint region 必须一致。OBS AK/SK 为加密密文，不读取、不解密、不比较。
- **用户确认要求**：`SKILL.md` 必须在执行前提示用户运行 `hcloud obs config -interactive`，自行确认 OBS AK/SK 配置准确；Skill 不自动修改 OBS 配置。
- **能力验证要求**：B11 以 `hcloud OBS cat <logPath>` 的实际结果判定 OBS 能力，并严格按 §2.1 区分认证、拒绝访问、对象不存在、endpoint/region、网络及空正文错误。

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
    "failed_node_type": "DLISQL",
    "engine_boundary": "DLI"
  },
  "affected_objects": [
    { "type": "table", "name": "db.output_table", "role": "output" },
    { "type": "table", "name": "db.input_table", "role": "input" }
  ],
  "evidence": [
    { "source": "DGC.ShowJobInstance", "key": "instance.status", "value": "fail" },
    { "source": "DGC.ShowJobInstance", "key": "node.status", "value": "fail", "node_name": "sql-node-1" },
    { "source": "DGC.ShowJobInstance", "key": "node.type", "value": "DLISQL", "node_name": "sql-node-1" },
    { "source": "DGC.ShowJobInstance", "key": "node.logPath", "value": "obs://bucket/path/sql-node-1.log", "node_name": "sql-node-1" },
    { "source": "hcloud OBS cat", "key": "log_excerpt", "value": "SyntaxError: ...", "node_name": "sql-node-1" },
    { "source": "DataArtsStudio.ListJobInputOutputTables", "key": "input_tables", "value": ["db.input_table"] },
    { "source": "DataArtsStudio.ListJobInputOutputTables", "key": "output_tables", "value": ["db.output_table"] }
  ],
  "service_boundary": "DLI",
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
- `summary.failed_node_name` / `failed_node_type`：J1 从 B8 nodes[] 提取的失败节点名与原始 type（如 `DLISQL`/`DWSSQL`/`MRSSpark`/`CDMJob`）。
- `summary.engine_boundary`：J4 按 type 映射的引擎边界（`DLI`/`DWS`/`MRS`/`CDM`/`DataArtsStudio`）。
- `evidence`：R0 证据链，每条标注来源命令/API + 字段名 + 值。B8 证据来自 `DGC.ShowJobInstance`，B11 证据来自 `hcloud OBS cat`（错误堆栈摘录），B10 证据来自 `DataArtsStudio.ListJobInputOutputTables`。**必须经 A2 脱敏**（无 AK/SK/token；OBS 日志正文需截断并脱敏）。
- `service_boundary`：J4 判定（`DLI`/`DWS`/`MRS`/`CDM`/`DataArtsStudio`）。最小集只判定不路由。
- `recommended_actions`：J3 产出的 R1 恢复建议，每条含 `action`/`eligible`/`prerequisite` 或 `reason`。**不执行**（`write_actions_executed` 恒空）。
- `limitations`：显式标注最小集未做的项（LTS 未检索、跨服务路由未实现），不静默隐瞒。
- 退出码：`0` 诊断完整；`2` 输入、凭证、OBS 本地配置、region、认证或授权错误；`3` 云端证据不完整（含对象不存在、网络错误、空正文、nodes[] 无失败节点或 logPath 非法）。

## 9. demo 必须验证的断言

| # | 断言 | 对应判据 |
|---|---|---|
| 1 | DataArts 凭证完全缺失 → exit 2，不调云 | 判据 1 |
| 2 | 配置缺 `workspace_id`/`job_name`/`instance_id` → exit 2 | 判据 1 |
| 3 | 输入 region、显式 profile region 与 OBS endpoint region 一致，且 `hcloud OBS cat` 成功读取真实日志 → 继续全链路；诊断完整时 exit 0 | 判据 2、3 |
| 4 | `evidence` 每条仅含脱敏值，无 AK/SK/Token/原始 payload；OBS 日志摘录已截断脱敏 | 判据 3、R0 |
| 5 | `service_boundary` ∈ {DataArtsStudio, DLI, DWS, MRS, CDM}，与失败节点 type 映射一致 | 判据 4 |
| 6 | `recommended_actions` 每条含 `action`/`eligible`，`write_actions_executed` 恒空 | 判据 4、R1 |
| 7 | OBS 对象不存在 → exit 3，报告 `logPath`/对象问题且不表述为凭证不一致；网络错误 → exit 3，给出网络提示并提示 `hcloud obs config -interactive` | 判据 4 |
| 8 | `summary.confidence` = `evidence-backed`（有 OBS 错误堆栈）或 `partial`（exit 3 时） | 判据 4 |
| 9 | 所有云操作均只读（含 `hcloud OBS cat`），命令行/日志/报告无云上写操作 | R0/R1 |
| 10 | `--plan`（D5）不调云、exit 0 | 边界 |
| 11 | `~/.obsutilconfig` 缺失/不可读，或 profile/OBS endpoint region 缺失、不可解析或与输入 region 不一致 → exit 2、不调云；给出 region/endpoint 修正提示并提示 `hcloud obs config -interactive` | 判据 1、安全门 |
| 12 | B11 对任意合法 `obs://<bucket>/<object>`（包括但不限于 `.job` 后缀）组装的命令严格为参数数组 `["hcloud", "OBS", "cat", "<logPath>"]`，不追加 `--cli-profile`，不经 shell 拼接 | R0、安全门 |
| 13 | B11 认证失败/拒绝访问 → exit 2，提示重新执行 `hcloud OBS config -i=你的AK -k=你的SK -e=obs.<region>.myhuaweicloud.com` 和 `hcloud obs config -interactive`；endpoint/region 错误与网络错误按 §2.1 分别提示 | 判据 2、安全门 |

## 10. D-01 vs I-01 对比

| 维度 | I-01（巡检） | D-01（诊断） |
|---|---|---|
| 场景类型 | 巡检 R0 | 诊断 R0/R1 |
| 输入 | 时间窗口 + 作业名列表 | 单个失败实例（job_name + instance_id） |
| 通道 | 仅 KooCLI | DataArts 使用 KooCLI；OBS 日志使用 `hcloud OBS cat` |
| 凭证要求 | env 或 profile 均可 | env/profile + 默认 `~/.obsutilconfig`；region 必须一致，OBS 能力以实际读取验证 |
| 核心业务原子 | B1 + B3（2 个 KooCLI API） | B8 + B10（KooCLI API）+ B11（`hcloud OBS cat`） |
| 诊断逻辑 | 无 | J1 + J2 + J3 + J4（4 项新增） |
| 产出 | anomaly 列表 + 路由建议 | 单实例根因 + 错误堆栈 + 引擎边界 + 恢复建议 |
| 输出契约 | `anomalies`/`coverage`/`execution`/`diagnosis_routes` | `evidence`/`affected_objects`/`service_boundary`/`recommended_actions`/`limitations` |
| 报告装配 | D4（巡检报告） | D6（诊断报告） |
| 闭环步数 | 1 + N 次 KooCLI（overview + N 作业×实例） | 1 次本地 region 静态门 + 2 次 KooCLI + 1 次 `hcloud OBS cat` |
| 前置依赖 | 无 | I-01 产出失败实例（handoff: `record_id` → `instance_id`） |
| 原子能力数 | 20 | 22（新增 J1-J4、B8、B10、B11、D5、D6、F2；裁掉 B1、B3、B9） |

**核心权衡**：D-01 的 DataArts 查询仍与 I-01 复用 KooCLI 通道，但日志读取因 KooCLI 7.2.12 缺少 `OBS ShowObject`，必须切换为读取独立配置的 `hcloud OBS cat`。F2 只校验可可靠比较的 region；OBS AK/SK 由用户交互确认，读取能力由目标对象实际访问结果验证。

## 11. 从最小到全量的扩展路径

每一步都是在最小集上叠加，不回头改契约：

```text
最小 demo（22 项，DataArts only, hcloud 双配置通道, 单实例 fail）
  │
  ├─ +多状态（running-exception / manual-stop / skip-by-depend）
  │     → 覆盖 D-01 全异常语义
  ├─ +LTS 日志检索（ListLogs / ListLogHistogram）
  │     → 错误证据增强，OBS 堆栈 + LTS 上下文
  ├─ +ShowLineage 血缘查询
  │     → 全血缘图，下游影响从表级到字段级
  ├─ +跨服务路由（J4 判定后转 D-04/D-06）
  │     → CDM 节点转 D-06，MRS 节点转 D-04/D-05，DLI/DWS 节点转对应引擎诊断
  ├─ +多实例批量诊断
  │     → 接 I-01 多 anomaly，批量下钻
  ├─ +A5 SDK 通道 + A12 fallback 编排
  │     → 双通道 fallback（KooCLI→SDK），为未来 KooCLI 不支持的 API 预留
  ├─ +R-01/R-02 恢复执行（W1，--dryrun + 确认）
  │     → 从建议到执行，闭环延伸到恢复
  └─ +Markdown 摘要 → 完整交付
```

## 12. 落地建议

1. **前置**：DataArts 查询走 KooCLI；OBS 日志读取走 `hcloud OBS cat <logPath>`。F2 仅检查 OBS 配置存在性与 region；`SKILL.md` 在执行前提示 `hcloud obs config -interactive`，由用户确认 AK/SK。B11 按 §2.1 验证并分类报告实际读取结果。
2. **目录**：新建 `huawei-cloud-dataarts-job-diagnosis/` skill 目录（D-01 是新场景码 + 新风险级 R1，触发 skill 拆分）。复制 `common/`（credentials/config/koocli/fields），新增 `common/obs_config.py`（F2）、`api/dataarts/job_instance_detail.py`（KooCLI B8）、`api/obs/cat_object.py`（`hcloud OBS cat` B11）、`api/dataarts/input_output_tables.py`（KooCLI B10）、`inspectors/diagnose.py`（J1-J4 诊断逻辑）、`report.py`（D6 诊断报告）、`plan.py`（D5 计划文档）。
3. **配置**：在 `templates/` 增加 `diagnosis-input.example.json`，只含 §7 字段，预填一个真实失败实例（可从 I-01 报告取 `record_id`）。
4. **handoff**：I-01 报告 `anomalies[].record_id` → D-01 配置 `instance_id`，`anomalies[].job_name` → D-01 `job_name`。文档化此对接。
5. **验证**：按 §9 的 13 条断言写最小冒烟脚本，至少覆盖 region 一致/不一致、配置缺失、认证失败、拒绝访问、对象不存在、endpoint 错误、网络错误和读取成功；真实环境跑一次完整链路才视为闭环成立。
6. **边界**：demo 仍须遵守 R0/R1——不执行任何写操作，`write_actions_executed` 恒空，`redact()` 覆盖所有 evidence 输出（含 OBS 日志摘录）。
7. **J2 根因分类占位**：最小集可先实现粗分类（按节点 type + 错误堆栈关键词前缀），`unknown` 作为兜底。精细分类规则随真实案例迭代。
8. **OBS 日志脱敏与截断**：B11 下载的日志正文可能含数据样本或敏感信息，evidence 中只保留错误堆栈摘录（首尾各 N 行），并经 A2 脱敏。
9. **`--plan` 实现**：D5 打印 §1 链路 + §7 配置 + 将调用的命令（B8/B10 使用 KooCLI，B11 使用 `hcloud OBS cat`），不读取或展示真实 AK/SK、不调云、exit 0，用于 CI 冒烟与无凭证演示。
