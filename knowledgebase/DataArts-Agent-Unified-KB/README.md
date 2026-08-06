# DataArts Agent 统一分层知识包

本包将 hcloud 能力总览与 DataArts Studio API 事实层连接起来，面向 Agent 的推荐读取顺序为：

`00-entry → 01-domain → 02-capability → 03-workflow → 05-governance/operation-map.json → 04-api`

## 目录

- `00-entry/`：入口、能力目录和意图路由
- `01-domain/`：业务域导航
- `02-capability/`：面向任务的能力卡
- `03-workflow/`：高价值多步流程模板
- `04-api/`：上一轮已核验的完整 API 事实层，以及 KooCLI/Huawei SDK 缺口场景的 AK/SK 签名 REST 兜底指南与 SDK
- `05-governance/`：映射、版本、风险、约束和校验报告
- `source/`：原始能力文档，供审计回溯

## 使用原则

Agent 不应一次加载全部文件。先选能力，再按 Operation 映射读取少量 API 文件。`unresolved` 条目不可猜测执行。REST API 有事实文件、但所选 KooCLI 或 Huawei SDK 无对应 Operation 时，读取 [`04-api/rest-api-aksk-fallback.md`](04-api/rest-api-aksk-fallback.md)，按事实文件逐项构造并对每次请求重新签名。

统计：35 个能力卡、413 个 Operation、478 个 API 事实单元。
