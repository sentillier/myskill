---
capability_id: legacy-dgc.5-系统任务
domain: legacy-dgc
relation: composite
evidence_type: source_document
---

# 5 系统任务

原文位置：`10.5 系统任务`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DGC.ListJobs` → [ListJobs](../04-api/modules/data-development-v1/APIs/listjobs-5-3-3.md)（exact，风险：read）
- `DGC.RunOnce` → [RunOnce](../04-api/modules/data-development-v1/APIs/runonce-5-3-9.md)（exact，风险：execute）
- `DGC.ListJobInstances` → [ListJobInstances](../04-api/modules/data-development-v1/APIs/listjobinstances-5-3-16.md)（exact，风险：read）
- `DataArtsStudio.ListFactoryScripts` → [ListFactoryScripts](../04-api/modules/data-development-v2/APIs/listfactoryscripts-6-1-1.md)（exact，风险：read）
- `DataArtsStudio.ListSystemTasks` → [ListSystemTasks](../04-api/modules/data-development-v1/APIs/listsystemtasks-5-3-18.md)（exact，风险：read）
- `DataArtsStudio.ShowJob` → [ShowJob](../04-api/modules/data-development-v1/APIs/showjob-5-3-4.md)（exact，风险：read）
- `DataArtsStudio.ShowFactoryFullText` → [ShowFactoryFullText](../04-api/modules/data-development-v2/APIs/showfactoryfulltext-6-2-17.md)（exact，风险：read）
- `DataArtsStudio.RetryFactoryJobInstance` → [RetryFactoryJobInstance](../04-api/modules/data-development-v2/APIs/retryfactoryjobinstance-6-2-16.md)（exact，风险：execute）
- `DataArtsStudio.CreateFactorySupplementDataInstance` → [CreateFactorySupplementDataInstance](../04-api/modules/data-development-v2/APIs/createfactorysupplementdatainstance-6-2-1.md)（exact，风险：write）
