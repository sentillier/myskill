---
capability_id: data-security.5-申请与审批
domain: data-security
relation: composite
evidence_type: source_document
---

# 5 申请与审批

原文位置：`5.5 申请与审批`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.AcceptSecurityApplication` → [AcceptSecurityApplication](../04-api/modules/data-security/APIs/acceptsecurityapplication-12-15-3.md)（exact，风险：privileged）
- `DataArtsStudio.BatchApproveSecurityApplications` → [BatchApproveSecurityApplications](../04-api/modules/data-security/APIs/batchapprovesecurityapplications-12-15-6.md)（exact，风险：privileged）
- `DataArtsStudio.BatchRejectSecurityApplications` → [BatchRejectSecurityApplications](../04-api/modules/data-security/APIs/batchrejectsecurityapplications-12-15-7.md)（exact，风险：privileged）
- `DataArtsStudio.UnpublishSecurityApplication` → [UnpublishSecurityApplication](../04-api/modules/data-security/APIs/unpublishsecurityapplication-12-16-1.md)（exact，风险：destructive）
- `DataArtsStudio.ListSecurityApprovals` → [ListSecurityApprovals](../04-api/modules/data-security/APIs/listsecurityapprovals-12-15-5.md)（exact，风险：read）
