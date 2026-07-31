---
capability_id: data-service.2-app-消费方
domain: data-service
relation: composite
evidence_type: source_document
---

# 2 App（消费方）

原文位置：`4.2 App（消费方）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateApp` → [CreateApp](../04-api/modules/data-service/APIs/createapp-11-7-1.md)（exact，风险：write）
- `DataArtsStudio.UpdateApp` → [UpdateApp](../04-api/modules/data-service/APIs/updateapp-11-7-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteApp` → [DeleteApp](../04-api/modules/data-service/APIs/deleteapp-11-7-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowAppInfo` → [ShowAppInfo](../04-api/modules/data-service/APIs/showappinfo-11-7-5.md)（exact，风险：read）
- `DataArtsStudio.ListApps` → [ListApps](../04-api/modules/data-service/APIs/listapps-11-7-2.md)（exact，风险：read）
- `DataArtsStudio.SearchAuthorizeApp` → [SearchAuthorizeApp](../04-api/modules/data-service/APIs/searchauthorizeapp-11-4-1.md)（exact，风险：read）
