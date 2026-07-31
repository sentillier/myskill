---
capability_id: workspace-management.2-工作空间-crud
domain: workspace-management
relation: composite
evidence_type: source_document
---

# 2 工作空间 CRUD

原文位置：`1.2 工作空间 CRUD`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListWorkspaces` → [ListWorkspaces](../04-api/modules/data-architecture/APIs/listworkspaces-8-22-9.md)（exact，风险：read）
- `DataArtsStudio.CreateWorkspace` → [CreateWorkspace](../04-api/modules/data-architecture/APIs/createworkspace-8-22-10.md)（exact，风险：write）
- `DataArtsStudio.UpdateWorkspace` → [UpdateWorkspace](../04-api/modules/management-center/APIs/updateworkspace-7-3-6.md)（exact，风险：write）
- `DataArtsStudio.UpdateWorkspace` → [UpdateWorkspace](../04-api/modules/data-architecture/APIs/updateworkspace-8-22-11.md)（exact，风险：write）
- `DataArtsStudio.DeleteWorkspaces` → [DeleteWorkspaces](../04-api/modules/data-architecture/APIs/deleteworkspaces-8-22-12.md)（exact，风险：destructive）
- `DataArtsStudio.ShowWorkspaceDetailById` → [ShowWorkspaceDetailById](../04-api/modules/data-architecture/APIs/showworkspacedetailbyid-8-22-13.md)（exact，风险：read）
- `DataArtsStudio.CreateManagerWorkSpace` → [CreateManagerWorkSpace](../04-api/modules/management-center/APIs/createmanagerworkspace-7-3-2.md)（exact，风险：write）
- `DataArtsStudio.ListManagerWorkSpaces` → [ListManagerWorkSpaces](../04-api/modules/management-center/APIs/listmanagerworkspaces-7-3-1.md)（exact，风险：read）
- `DataArtsStudio.ShowWorkSpace` → [ShowWorkSpace](../04-api/modules/management-center/APIs/showworkspace-7-3-3.md)（exact，风险：read）
