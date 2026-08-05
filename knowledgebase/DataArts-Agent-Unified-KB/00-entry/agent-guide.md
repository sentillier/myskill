# Agent 读取指南

1. 根据用户意图读取 `intent-routing.json`。
2. 加载一个能力卡，确认业务语义与候选 Operation。
3. 多步任务读取相应 workflow。
4. 优先通过 operation-map 定位 API 文件；若 Operation 因客户端能力缺口不在映射中，则在 `../04-api/catalog.json` 按 `operation_id` 查找已核验的 REST API 事实。
5. 先检查 KooCLI/Huawei SDK 是否真实支持该 Operation；不能仅因 REST API 文档存在就假定 SDK/CLI 可用。
6. REST API 已支持、但 KooCLI/Huawei SDK 不支持时，转读 `../04-api/rest-api-aksk-fallback.md`，从 API 事实文件构造 AK/SK 自签名请求。每次发送前必须重新执行 `sig.Sign(r)`。
7. 执行前检查风险、版本、项目、区域和 workspace 上下文。
8. 根据返回结果继续规划；不得对 unresolved 映射盲调，也不得猜测 Method、URI、参数或请求头。
