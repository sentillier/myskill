---
capability_id: data-design.5-审批-发布-导入导出
domain: data-design
relation: composite
evidence_type: source_document
---

# 5 审批 / 发布 / 导入导出

原文位置：`3.5 审批 / 发布 / 导入导出`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.BatchPublish` → [BatchPublish](../04-api/modules/data-architecture/APIs/batchpublish-8-8-4.md)（exact，风险：write）
- `DataArtsStudio.BatchOffline` → [BatchOffline](../04-api/modules/data-architecture/APIs/batchoffline-8-8-5.md)（exact，风险：write）
- `DataArtsStudio.BatchApproveApply` → [BatchApproveApply](../04-api/modules/data-service/APIs/batchapproveapply-11-2-2.md)（exact，风险：privileged）
- `DataArtsStudio.SearchPublishInfo` → [SearchPublishInfo](../04-api/modules/data-service/APIs/searchpublishinfo-11-1-11.md)（exact，风险：read）
- `DataArtsStudio.SearchDesignLatestApprovalDiff` → [SearchDesignLatestApprovalDiff](../04-api/modules/data-architecture/APIs/searchdesignlatestapprovaldiff-8-8-10.md)（exact，风险：read）
- `DataArtsStudio.DeleteDesignLatestApproval` → [DeleteDesignLatestApproval](../04-api/modules/data-architecture/APIs/deletedesignlatestapproval-8-8-9.md)（exact，风险：destructive）
- `DataArtsStudio.ConfirmApprovals` → [ConfirmApprovals](../04-api/modules/data-architecture/APIs/confirmapprovals-8-8-3.md)（exact，风险：write）
- `DataArtsStudio.RollbackApproval` → [RollbackApproval](../04-api/modules/data-architecture/APIs/rollbackapproval-8-8-2.md)（exact，风险：execute）
- `DataArtsStudio.ListApply` → [ListApply](../04-api/modules/data-service/APIs/listapply-11-2-1.md)（exact，风险：read）
- `DataArtsStudio.ShowApplyDetail` → [ShowApplyDetail](../04-api/modules/data-service/APIs/showapplydetail-11-2-3.md)（exact，风险：read）
- `DataArtsStudio.SearchApprovals` → [SearchApprovals](../04-api/modules/data-architecture/APIs/searchapprovals-8-8-1.md)（exact，风险：read）
- `DataArtsStudio.ExportDesignModels` → [ExportDesignModels](../04-api/modules/data-architecture/APIs/exportdesignmodels-8-23-4.md)（exact，风险：write）
- `DataArtsStudio.ExportDesignModelTableDdl` → [ExportDesignModelTableDdl](../04-api/modules/data-architecture/APIs/exportdesignmodeltableddl-8-22-15.md)（exact，风险：write）
- `DataArtsStudio.ExportDesignResult` → [ExportDesignResult](../04-api/modules/data-architecture/APIs/exportdesignresult-8-23-5.md)（exact，风险：write）
- `DataArtsStudio.ImportModels` → [ImportModels](../04-api/modules/data-architecture/APIs/importmodels-8-23-1.md)（exact，风险：write）
- `DataArtsStudio.ImportResult` → [ImportResult](../04-api/modules/data-architecture/APIs/importresult-8-23-3.md)（exact，风险：write）
- `DataArtsStudio.CompareDesignVersions` → [CompareDesignVersions](../04-api/modules/data-architecture/APIs/comparedesignversions-8-21-2.md)（exact，风险：read）
- `DataArtsStudio.ShowDesignOperationResult` → [ShowDesignOperationResult](../04-api/modules/data-architecture/APIs/showdesignoperationresult-8-22-17.md)（exact，风险：read）
- `DataArtsStudio.CountAllModels` → [CountAllModels](../04-api/modules/data-architecture/APIs/countallmodels-8-1-3.md)（exact，风险：read）
- `DataArtsStudio.CountOverviews` → [CountOverviews](../04-api/modules/data-architecture/APIs/countoverviews-8-1-1.md)（exact，风险：read）
- `DataArtsStudio.CreateApprover` → [CreateApprover](../04-api/modules/data-architecture/APIs/createapprover-8-8-6.md)（exact，风险：write）
- `DataArtsStudio.DeleteApprover` → [DeleteApprover](../04-api/modules/data-architecture/APIs/deleteapprover-8-8-8.md)（exact，风险：destructive）
- `DataArtsStudio.ListApprovers` → [ListApprovers](../04-api/modules/data-architecture/APIs/listapprovers-8-8-7.md)（exact，风险：read）
- `DataArtsStudio.SearchDebugInfo` → [SearchDebugInfo](../04-api/modules/data-service/APIs/searchdebuginfo-11-1-13.md)（exact，风险：read）
- `DataArtsStudio.SearchSgcComputeDimensions` → **待核验**（当前 API 事实层未找到可靠对应）
