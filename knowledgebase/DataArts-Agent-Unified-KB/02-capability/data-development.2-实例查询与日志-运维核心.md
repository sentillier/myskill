---
capability_id: data-development.2-实例查询与日志-运维核心
domain: data-development
relation: composite
evidence_type: source_document
---

# 2 实例查询与日志（运维核心）

原文位置：`2.2 实例查询与日志（运维核心）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DGC.ListJobInstances` → [ListJobInstances](../04-api/modules/data-development-v1/APIs/listjobinstances-5-3-16.md)（exact，风险：read）
- `DataArtsStudio.ListFactoryJobInstancesByName` → [ListFactoryJobInstancesByName](../04-api/modules/data-development-v2/APIs/listfactoryjobinstancesbyname-6-2-15.md)（exact，风险：read）
- `DataArtsStudio.ShowInstanceInfos` → [ShowInstanceInfos](../04-api/modules/data-catalog/APIs/showinstanceinfos-10-10-11.md)（exact，风险：read）
- `DataArtsStudio.ShowInstanceLog` → [ShowInstanceLog](../04-api/modules/data-catalog/APIs/showinstancelog-10-9-7.md)（exact，风险：read）
- `DataArtsStudio.ShowInstanceResult` → [ShowInstanceResult](../04-api/modules/data-quality/APIs/showinstanceresult-9-5-2.md)（exact，风险：read）
- `DataArtsStudio.ListFactoryTaskOverview` → [ListFactoryTaskOverview](../04-api/modules/data-development-v2/APIs/listfactorytaskoverview-6-2-13.md)（exact，风险：read）
- `DataArtsStudio.ListFactoryTaskCompletion` → [ListFactoryTaskCompletion](../04-api/modules/data-development-v2/APIs/listfactorytaskcompletion-6-2-14.md)（exact，风险：read）
- `DataArtsStudio.ListInstanceList` → [ListInstanceList](../04-api/modules/data-service/APIs/listinstancelist-11-1-12.md)（exact，风险：read）
- `DataArtsStudio.ListInstances` → [ListInstances](../04-api/modules/data-quality/APIs/listinstances-9-5-1.md)（exact，风险：read）
