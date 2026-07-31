---
capability_id: data-security.3-权限集与资源策略
domain: data-security
relation: composite
evidence_type: source_document
---

# 3 权限集与资源策略

原文位置：`5.3 权限集与资源策略`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateSecurityPermissionSet` → [CreateSecurityPermissionSet](../04-api/modules/data-security/APIs/createsecuritypermissionset-12-1-1.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecurityPermissionSet` → [UpdateSecurityPermissionSet](../04-api/modules/data-security/APIs/updatesecuritypermissionset-12-1-5.md)（exact，风险：write）
- `DataArtsStudio.DeleteSecurityPermissionSet` → [DeleteSecurityPermissionSet](../04-api/modules/data-security/APIs/deletesecuritypermissionset-12-1-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowSecurityPermissionSet` → [ShowSecurityPermissionSet](../04-api/modules/data-security/APIs/showsecuritypermissionset-12-1-3.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityPermissionSets` → [ListSecurityPermissionSets](../04-api/modules/data-security/APIs/listsecuritypermissionsets-12-1-2.md)（exact，风险：read）
- `DataArtsStudio.CreateSecurityPermissionSetMember` → [CreateSecurityPermissionSetMember](../04-api/modules/data-security/APIs/createsecuritypermissionsetmember-12-1-6.md)（exact，风险：write）
- `DataArtsStudio.BatchCreateSecurityPermissionSetMembers` → [BatchCreateSecurityPermissionSetMembers](../04-api/modules/data-security/APIs/batchcreatesecuritypermissionsetmembers-12-1-8.md)（exact，风险：write）
- `DataArtsStudio.BatchDeleteSecurityPermissionSetMembers` → [BatchDeleteSecurityPermissionSetMembers](../04-api/modules/data-security/APIs/batchdeletesecuritypermissionsetmembers-12-1-9.md)（exact，风险：write）
- `DataArtsStudio.ListSecurityPermissionSetMembers` → [ListSecurityPermissionSetMembers](../04-api/modules/data-security/APIs/listsecuritypermissionsetmembers-12-1-7.md)（exact，风险：read）
- `DataArtsStudio.CreateSecurityPermissionSetPermission` → [CreateSecurityPermissionSetPermission](../04-api/modules/data-security/APIs/createsecuritypermissionsetpermission-12-1-10.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecurityPermissionSetPermission` → [UpdateSecurityPermissionSetPermission](../04-api/modules/data-security/APIs/updatesecuritypermissionsetpermission-12-1-14.md)（exact，风险：write）
- `DataArtsStudio.BatchCreateSecurityPermissionSetPermissions` → [BatchCreateSecurityPermissionSetPermissions](../04-api/modules/data-security/APIs/batchcreatesecuritypermissionsetpermissions-12-1-12.md)（exact，风险：write）
- `DataArtsStudio.BatchDeleteSecurityPermissionSetPermissions` → [BatchDeleteSecurityPermissionSetPermissions](../04-api/modules/data-security/APIs/batchdeletesecuritypermissionsetpermissions-12-1-13.md)（exact，风险：write）
- `DataArtsStudio.ListSecurityPermissionSetPermissions` → [ListSecurityPermissionSetPermissions](../04-api/modules/data-security/APIs/listsecuritypermissionsetpermissions-12-1-11.md)（exact，风险：read）
- `DataArtsStudio.CreateSecurityResourcePermissionPolicy` → [CreateSecurityResourcePermissionPolicy](../04-api/modules/data-security/APIs/createsecurityresourcepermissionpolicy-12-12-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecurityResourcePermissionPolicy` → [UpdateSecurityResourcePermissionPolicy](../04-api/modules/data-security/APIs/updatesecurityresourcepermissionpolicy-12-12-4.md)（exact，风险：write）
- `DataArtsStudio.BatchDeleteSecurityResourcePermissionPolicies` → [BatchDeleteSecurityResourcePermissionPolicies](../04-api/modules/data-security/APIs/batchdeletesecurityresourcepermissionpolicies-12-12-5.md)（exact，风险：write）
- `DataArtsStudio.ShowSecurityResourcePermissionPolicy` → [ShowSecurityResourcePermissionPolicy](../04-api/modules/data-security/APIs/showsecurityresourcepermissionpolicy-12-12-3.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityResourcePermissions` → [ListSecurityResourcePermissions](../04-api/modules/data-security/APIs/listsecurityresourcepermissions-12-12-1.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityRoleActions` → [ListSecurityRoleActions](../04-api/modules/data-security/APIs/listsecurityroleactions-12-4-1.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityDatasourceActions` → [ListSecurityDatasourceActions](../04-api/modules/data-security/APIs/listsecuritydatasourceactions-12-1-17.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityUnreasonablePermissions` → [ListSecurityUnreasonablePermissions](../04-api/modules/data-security/APIs/listsecurityunreasonablepermissions-12-11-2.md)（exact，风险：read）
- `DataArtsStudio.AssociateSecurityLevelToEntitie` → [AssociateSecurityLevelToEntitie](../04-api/modules/data-catalog/APIs/associatesecurityleveltoentitie-10-6-2.md)（exact，风险：write）
- `DataArtsStudio.BatchAssociateSecurityLevelToEntities` → [BatchAssociateSecurityLevelToEntities](../04-api/modules/data-catalog/APIs/batchassociatesecurityleveltoentities-10-6-1.md)（exact，风险：write）
- `DataArtsStudio.DeleteSecurityLevelFromEntity` → [DeleteSecurityLevelFromEntity](../04-api/modules/data-catalog/APIs/deletesecuritylevelfromentity-10-6-3.md)（exact，风险：destructive）
