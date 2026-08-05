# DataArts Studio Agent Knowledge Base

本知识包由《数据治理中心 DataArts Studio API参考》（文档版本 01，发布日期 2026-07-30，共 4247 个物理页）重构而成。

## 推荐读取顺序

1. 根据任务读取 `routing.md`，或在 `catalog.json` 中按标题、`operation_id`、HTTP 方法、URI 检索。
2. 读取相关模块的 `modules/<module>/index.md`。
3. 仅加载需要的 `APIs/*.md`；参数、响应、示例和错误码位于同一文件。
4. 认证、公共约束等信息从 `common/` 补充。
5. 使用每个文件的 `source_pages` 和正文分页标记回溯 PDF。
6. REST API 已支持、但所选 KooCLI 或 Huawei SDK 没有对应 Operation 时，使用 [AK/SK 自签名 REST 兜底指南](rest-api-aksk-fallback.md)和 [`examples/signed_rest_request.py`](examples/signed_rest_request.py)；签名实现位于 `sdk/ApiGateway-python-sdk-2.0.7/`。

## 内容边界

- 原文事实：接口说明、URI、参数、响应、示例、状态码、错误码及约束。
- Agent 增强：模块 slug、读写风险、任务路由和机器索引；增强字段不应覆盖原文。
- `risk_level` 仅是基于 HTTP 方法和操作名称的导航性分类，执行写操作前仍需按实际权限与影响进行确认。

## 规模

- 知识单元：536
- API 单元：478
- 参考/公共单元：58
