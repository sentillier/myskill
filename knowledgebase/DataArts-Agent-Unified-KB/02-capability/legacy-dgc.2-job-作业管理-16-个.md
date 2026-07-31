---
capability_id: legacy-dgc.2-job-作业管理-16-个
domain: legacy-dgc
relation: composite
evidence_type: source_document
---

# 2 Job 作业管理（16 个）

原文位置：`10.2 Job 作业管理（16 个）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListFactoryJobInstancesByName` → [ListFactoryJobInstancesByName](../04-api/modules/data-development-v2/APIs/listfactoryjobinstancesbyname-6-2-15.md)（exact，风险：read）
- `DGC.ListJobs` → [ListJobs](../04-api/modules/data-development-v1/APIs/listjobs-5-3-3.md)（exact，风险：read）
- `DataArtsStudio.ShowJob` → [ShowJob](../04-api/modules/data-development-v1/APIs/showjob-5-3-4.md)（exact，风险：read）
- `DataArtsStudio.CreateJob` → [CreateJob](../04-api/modules/data-integration/APIs/createjob-4-2-6.md)（exact，风险：write）
- `DataArtsStudio.CreateJob` → [CreateJob](../04-api/modules/data-development-v1/APIs/createjob-5-3-1.md)（exact，风险：write）
- `DataArtsStudio.UpdateJob` → [UpdateJob](../04-api/modules/data-integration/APIs/updatejob-4-2-3.md)（exact，风险：write）
- `DataArtsStudio.UpdateJob` → [UpdateJob](../04-api/modules/data-development-v1/APIs/updatejob-5-3-2.md)（exact，风险：write）
- `DataArtsStudio.DeleteJob` → [DeleteJob](../04-api/modules/data-integration/APIs/deletejob-4-2-2.md)（exact，风险：destructive）
- `DataArtsStudio.DeleteJob` → [DeleteJob](../04-api/modules/data-development-v1/APIs/deletejob-5-3-12.md)（exact，风险：destructive）
- `DataArtsStudio.StartJob` → [StartJob](../04-api/modules/data-integration/APIs/startjob-4-2-7.md)（exact，风险：execute）
- `DataArtsStudio.StartJob` → [StartJob](../04-api/modules/data-development-v1/APIs/startjob-5-3-10.md)（exact，风险：execute）
- `DataArtsStudio.StopJob` → [StopJob](../04-api/modules/data-integration/APIs/stopjob-4-2-5.md)（exact，风险：execute）
- `DataArtsStudio.StopJob` → [StopJob](../04-api/modules/data-development-v1/APIs/stopjob-5-3-11.md)（exact，风险：execute）
- `DGC.RunOnce` → [RunOnce](../04-api/modules/data-development-v1/APIs/runonce-5-3-9.md)（exact，风险：execute）
- `DGC.ListJobInstances` → [ListJobInstances](../04-api/modules/data-development-v1/APIs/listjobinstances-5-3-16.md)（exact，风险：read）
- `DGC.ShowJobInstance` → [ShowJobInstance](../04-api/modules/data-development-v1/APIs/showjobinstance-5-3-17.md)（exact，风险：read）
- `DataArtsStudio.ShowJobStatus` → [ShowJobStatus](../04-api/modules/data-integration/APIs/showjobstatus-4-2-8.md)（exact，风险：read）
- `DataArtsStudio.ShowJobStatus` → [ShowJobStatus](../04-api/modules/data-development-v1/APIs/showjobstatus-5-3-15.md)（exact，风险：read）
- `DataArtsStudio.StopJobInstance` → [StopJobInstance](../04-api/modules/data-development-v1/APIs/stopjobinstance-5-3-13.md)（exact，风险：execute）
- `DataArtsStudio.RestoreJobInstance` → [RestoreJobInstance](../04-api/modules/data-development-v1/APIs/restorejobinstance-5-3-14.md)（exact，风险：execute）
- `DataArtsStudio.ExportJob` → [ExportJob](../04-api/modules/data-development-v1/APIs/exportjob-5-3-6.md)（exact，风险：write）
- `DataArtsStudio.ExportJobList` → [ExportJobList](../04-api/modules/data-development-v1/APIs/exportjoblist-5-3-7.md)（exact，风险：write）
- `DataArtsStudio.ImportJob` → [ImportJob](../04-api/modules/data-development-v1/APIs/importjob-5-3-8.md)（exact，风险：write）
