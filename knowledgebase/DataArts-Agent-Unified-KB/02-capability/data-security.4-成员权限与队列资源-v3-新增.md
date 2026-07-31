---
capability_id: data-security.4-成员权限与队列资源-v3-新增
domain: data-security
relation: composite
evidence_type: source_document
---

# 4 成员权限与队列资源（v3 新增）

原文位置：`5.4 成员权限与队列资源（v3 新增）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListSecurityMemberPermission` → [ListSecurityMemberPermissions](../04-api/modules/data-security/APIs/listsecuritymemberpermissions-12-1-20.md)（alias，风险：read）
- `DataArtsStudio.ListSecurityMemberTablePermission` → [ListSecurityMemberTablePermission](../04-api/modules/data-security/APIs/listsecuritymembertablepermission-12-1-19.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityUserTablePermission` → [ListSecurityUserTablePermission](../04-api/modules/data-security/APIs/listsecurityusertablepermission-12-1-18.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityTableApprovers` → [ListSecurityTableApprovers](../04-api/modules/data-security/APIs/listsecuritytableapprovers-12-15-1.md)（exact，风险：read）
- `DataArtsStudio.UpdateSecurityMemberPermissionExpireTime` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.UpdateSecurityRuleEnableStatus` → [UpdateSecurityRuleEnableStatus](../04-api/modules/data-security/APIs/updatesecurityruleenablestatus-12-2-7.md)（exact，风险：write）
- `DataArtsStudio.ListSecurityMemberSyncTasks` → [ListSecurityMemberSyncTasks](../04-api/modules/data-security/APIs/listsecuritymembersynctasks-12-8-1.md)（exact，风险：read）
- `DataArtsStudio.ShowSecurityMemberSyncTask` → [ShowSecurityMemberSyncTask](../04-api/modules/data-security/APIs/showsecuritymembersynctask-12-8-2.md)（exact，风险：read）
- `DataArtsStudio.CreateSecurityAssignedQueue` → [CreateSecurityAssignedQueue](../04-api/modules/data-security/APIs/createsecurityassignedqueue-12-9-2.md)（exact，风险：write）
- `DataArtsStudio.DeleteSecurityAssignedQueue` → [DeleteSecurityAssignedQueue](../04-api/modules/data-security/APIs/deletesecurityassignedqueue-12-9-4.md)（exact，风险：destructive）
- `DataArtsStudio.ListSecurityAssignedQueues` → [ListSecurityAssignedQueues](../04-api/modules/data-security/APIs/listsecurityassignedqueues-12-9-1.md)（exact，风险：read）
- `DataArtsStudio.UpdateSecurityAssignedQueue` → [UpdateSecurityAssignedQueue](../04-api/modules/data-security/APIs/updatesecurityassignedqueue-12-9-3.md)（exact，风险：write）
- `DataArtsStudio.ApplySecurityTableAuthority` → [ApplySecurityTableAuthority](../04-api/modules/data-security/APIs/applysecuritytableauthority-12-15-2.md)（exact，风险：privileged）
