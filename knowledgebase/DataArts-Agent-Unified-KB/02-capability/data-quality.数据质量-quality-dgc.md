---
capability_id: data-quality.数据质量-quality-dgc
domain: data-quality
relation: composite
evidence_type: source_document
---

# 数据质量 Quality（DGC）

原文位置：`6. 数据质量 Quality（DGC）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListQualityTask` → [ListQualityTask](../04-api/modules/data-quality/APIs/listqualitytask-9-3-2.md)（exact，风险：read）
- `DataArtsStudio.ShowQualityTaskDetail` → [ShowQualityTaskDetail](../04-api/modules/data-quality/APIs/showqualitytaskdetail-9-3-3.md)（exact，风险：read）
- `DataArtsStudio.ListQualityTaskLists` → [ListQualityTaskLists](../04-api/modules/data-quality/APIs/listqualitytasklists-9-3-1.md)（exact，风险：read）
- `DataArtsStudio.ListQualityTemplates` → [ListQualityTemplates](../04-api/modules/data-quality/APIs/listqualitytemplates-9-2-1.md)（exact，风险：read）
- `DataArtsStudio.ShowTemplatesDetail` → [ShowTemplatesDetail](../04-api/modules/data-quality/APIs/showtemplatesdetail-9-2-3.md)（exact，风险：read）
- `DataArtsStudio.CreateTemplate` → [CreateTemplate](../04-api/modules/data-quality/APIs/createtemplate-9-2-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateTemplate` → [UpdateTemplate](../04-api/modules/data-quality/APIs/updatetemplate-9-2-4.md)（exact，风险：write）
- `DataArtsStudio.BatchDeleteTemplates` → [BatchDeleteTemplates](../04-api/modules/data-quality/APIs/batchdeletetemplates-9-2-5.md)（exact，风险：write）
- `DataArtsStudio.CreateTask` → [CreateTask](../04-api/modules/data-catalog/APIs/createtask-10-9-2.md)（exact，风险：write）
- `DataArtsStudio.DeleteTaskInfo` → [DeleteTaskInfo](../04-api/modules/data-catalog/APIs/deletetaskinfo-10-9-5.md)（exact，风险：destructive）
- `DataArtsStudio.UpdateTaskInfo` → [UpdateTaskInfo](../04-api/modules/data-catalog/APIs/updatetaskinfo-10-9-4.md)（exact，风险：write）
- `DataArtsStudio.ShowTaskInfo` → [ShowTaskInfo](../04-api/modules/data-catalog/APIs/showtaskinfo-10-9-3.md)（exact，风险：read）
- `DataArtsStudio.ShowTaskList` → [ShowTaskList](../04-api/modules/data-catalog/APIs/showtasklist-10-9-1.md)（exact，风险：read）
- `DataArtsStudio.ListConsistencyTask` → [ListConsistencyTask](../04-api/modules/data-quality/APIs/listconsistencytask-9-4-1.md)（exact，风险：read）
- `DataArtsStudio.ShowConsistencyTaskDetail` → [ShowConsistencyTaskDetail](../04-api/modules/data-quality/APIs/showconsistencytaskdetail-9-4-2.md)（exact，风险：read）
- `DataArtsStudio.ListCondition` → [ListCondition](../04-api/modules/data-architecture/APIs/listcondition-8-16-1.md)（exact，风险：read）
- `DataArtsStudio.ShowConditionById` → [ShowConditionById](../04-api/modules/data-architecture/APIs/showconditionbyid-8-16-2.md)（exact，风险：read）
- `DataArtsStudio.RemoveDesignQualityInfos` → [RemoveDesignQualityInfos](../04-api/modules/data-architecture/APIs/removedesignqualityinfos-8-26-2.md)（exact，风险：destructive）
- `DataArtsStudio.UpdateDesignTableQuality` → [UpdateDesignTableQuality](../04-api/modules/data-architecture/APIs/updatedesigntablequality-8-26-1.md)（exact，风险：write）
- `DataArtsStudio.CountOverviews` → [CountOverviews](../04-api/modules/data-architecture/APIs/countoverviews-8-1-1.md)（exact，风险：read）
