---
capability_id: data-development.1-作业与脚本
domain: data-development
relation: composite
evidence_type: source_document
---

# 1 作业与脚本

原文位置：`2.1 作业与脚本`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListFactoryJobs` → [ListFactoryJobs](../04-api/modules/data-development-v2/APIs/listfactoryjobs-6-2-21.md)（REST API 事实已存在；KooCLI/Huawei SDK 无对应 Operation 时使用 [AK/SK 自签名 REST 兜底](../04-api/rest-api-aksk-fallback.md)，风险：read）
- `DataArtsStudio.ListFactoryScripts` → [ListFactoryScripts](../04-api/modules/data-development-v2/APIs/listfactoryscripts-6-1-1.md)（exact，风险：read）
- `DataArtsStudio.ShowFactoryFullText` → [ShowFactoryFullText](../04-api/modules/data-development-v2/APIs/showfactoryfulltext-6-2-17.md)（exact，风险：read）
- `DataArtsStudio.UpdateFactoryJobName` → [UpdateFactoryJobName](../04-api/modules/data-development-v2/APIs/updatefactoryjobname-6-2-4.md)（exact，风险：write）
- `DataArtsStudio.SetFactoryJobTags` → [SetFactoryJobTags](../04-api/modules/data-development-v2/APIs/setfactoryjobtags-6-2-9.md)（exact，风险：write）
