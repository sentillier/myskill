---
capability_id: data-service.1-api-管理
domain: data-service
relation: composite
evidence_type: source_document
---

# 1 API 管理

原文位置：`4.1 API 管理`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateApi` → [CreateApi](../04-api/modules/data-service/APIs/createapi-11-1-1.md)（exact，风险：write）
- `DataArtsStudio.UpdateApi` → [UpdateApi](../04-api/modules/data-service/APIs/updateapi-11-1-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteApi` → [DeleteApi](../04-api/modules/data-service/APIs/deleteapi-11-1-5.md)（exact，风险：destructive）
- `DataArtsStudio.ShowApi` → [ShowApi](../04-api/modules/data-service/APIs/showapi-11-1-4.md)（exact，风险：read）
- `DataArtsStudio.ListApis` → [ListApis](../04-api/modules/data-service/APIs/listapis-11-1-2.md)（exact，风险：read）
- `DataArtsStudio.MigrateApi` → [MigrateApi](../04-api/modules/data-service/APIs/migrateapi-11-5-9.md)（exact，风险：execute）
- `DataArtsStudio.PublishApiToInstance` → [PublishApiToInstance](../04-api/modules/data-service/APIs/publishapitoinstance-11-1-6.md)（exact，风险：write）
- `DataArtsStudio.UnpublishSecurityApplication` → [UnpublishSecurityApplication](../04-api/modules/data-security/APIs/unpublishsecurityapplication-12-16-1.md)（exact，风险：destructive）
- `DataArtsStudio.ExecuteApiToInstance` → [ExecuteApiToInstance](../04-api/modules/data-service/APIs/executeapitoinstance-11-1-7.md)（exact，风险：execute）
- `DataArtsStudio.AuthorizeActionApiToInstance` → [AuthorizeActionApiToInstance](../04-api/modules/data-service/APIs/authorizeactionapitoinstance-11-1-10.md)（exact，风险：privileged）
- `DataArtsStudio.AuthorizeApiToInstance` → [AuthorizeApiToInstance](../04-api/modules/data-service/APIs/authorizeapitoinstance-11-1-8.md)（exact，风险：privileged）
- `DataArtsStudio.SearchBindApi` → [SearchBindApi](../04-api/modules/data-service/APIs/searchbindapi-11-4-2.md)（exact，风险：read）
- `DataArtsStudio.SearchAuthorizeApp` → [SearchAuthorizeApp](../04-api/modules/data-service/APIs/searchauthorizeapp-11-4-1.md)（exact，风险：read）
