---
capability_id: data-development.5-告警与基线
domain: data-development
relation: composite
evidence_type: source_document
---

# 5 告警与基线

原文位置：`2.5 告警与基线`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListFactoryAlarmInfo` → [ListFactoryAlarmInfo](../04-api/modules/data-development-v2/APIs/listfactoryalarminfo-6-2-10.md)（exact，风险：read）
- `DataArtsStudio.ListFactoryAlarmRules` → [ListFactoryAlarmRules](../04-api/modules/data-development-v2/APIs/listfactoryalarmrules-6-3-1.md)（exact，风险：read）
- `DataArtsStudio.CreateFactoryBaseline` → [CreateFactoryBaseline](../04-api/modules/data-development-v2/APIs/createfactorybaseline-6-4-4.md)（exact，风险：write）
- `DataArtsStudio.ListSearchFactoryBaselines` → [ListSearchFactoryBaselines](../04-api/modules/data-development-v2/APIs/listsearchfactorybaselines-6-4-2.md)（exact，风险：read）
- `DataArtsStudio.ListFactorySearchBaselineInstances` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.ListSearchFactoryEvents` → [ListSearchFactoryEvents](../04-api/modules/data-development-v2/APIs/listsearchfactoryevents-6-4-1.md)（exact，风险：read）
