---
capability_id: workspace-management.3-工作空间用户与角色-v3-新增
domain: workspace-management
relation: composite
evidence_type: source_document
---

# 3 工作空间用户与角色（v3 新增）

原文位置：`1.3 工作空间用户与角色（v3 新增）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListManagerWorkSpaces` → [ListManagerWorkSpaces](../04-api/modules/management-center/APIs/listmanagerworkspaces-7-3-1.md)（exact，风险：read）
- `DataArtsStudio.AddWorkSpaceUsers` → [AddWorkSpaceUsers](../04-api/modules/management-center/APIs/addworkspaceusers-7-5-4.md)（exact，风险：privileged）
- `DataArtsStudio.DeleteWorkspaceusers` → [DeleteWorkspaceusers](../04-api/modules/management-center/APIs/deleteworkspaceusers-7-5-5.md)（exact，风险：destructive）
- `DataArtsStudio.UpdateWorkSpaceUserOrGroup` → [UpdateWorkSpaceUserOrGroup](../04-api/modules/management-center/APIs/updateworkspaceuserorgroup-7-5-2.md)（exact，风险：write）
- `DataArtsStudio.ListWorkspacesForUser` → [ListWorkspacesForUser](../04-api/modules/management-center/APIs/listworkspacesforuser-7-3-7.md)（exact，风险：read）
- `DataArtsStudio.ListWorkspaceRoles` → [ListWorkspaceRoles](../04-api/modules/management-center/APIs/listworkspaceroles-7-5-1.md)（exact，风险：read）
- `DataArtsStudio.ListWorkspaceusers` → [ListWorkspaceusers](../04-api/modules/management-center/APIs/listworkspaceusers-7-5-3.md)（exact，风险：read）
