---
capability_id: data-development.4-发布包
domain: data-development
relation: composite
evidence_type: source_document
---

# 4 发布包

原文位置：`2.4 发布包`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListFactoryReleasePackages` → [ListFactoryReleasePackages](../04-api/modules/data-development-v2/APIs/listfactoryreleasepackages-6-2-7.md)（exact，风险：read）
- `DataArtsStudio.ShowFactoryPackageDetail` → [ShowFactoryPackageDetail](../04-api/modules/data-development-v2/APIs/showfactorypackagedetail-6-2-8.md)（exact，风险：read）
- `DataArtsStudio.CancelFactoryPackages` → [CancelFactoryPackages](../04-api/modules/data-development-v2/APIs/cancelfactorypackages-6-2-12.md)（exact，风险：destructive）
- `DataArtsStudio.CreateFactoryPendingItemsPackage` → [CreateFactoryPendingItemsPackage](../04-api/modules/data-development-v2/APIs/createfactorypendingitemspackage-6-2-6.md)（exact，风险：write）
- `DataArtsStudio.ListFactoryPendingItems` → [ListFactoryPendingItems](../04-api/modules/data-development-v2/APIs/listfactorypendingitems-6-2-5.md)（exact，风险：read）
- `DataArtsStudio.ConfirmApprovals` → [ConfirmApprovals](../04-api/modules/data-architecture/APIs/confirmapprovals-8-8-3.md)（exact，风险：write）
- `DataArtsStudio.ConfirmMessage` → [ConfirmMessage](../04-api/modules/data-service/APIs/confirmmessage-11-3-2.md)（exact，风险：write）
- `DataArtsStudio.RollbackApproval` → [RollbackApproval](../04-api/modules/data-architecture/APIs/rollbackapproval-8-8-2.md)（exact，风险：execute）
