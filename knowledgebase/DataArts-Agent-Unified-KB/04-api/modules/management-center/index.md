# management-center

- API 数量：25
- 参考知识单元：0

## API 索引

- [7.1.1 删除数据连接 - DeleteDataconnection](APIs/deletedataconnection-7-1-1.md) — `DELETE /v1/{project_id}/data-connections/{data_connection_id}`
- [7.1.2 查询数据连接列表 - ListDataconnections](APIs/listdataconnections-7-1-2.md) — `GET /v1/{project_id}/data-connections`
- [7.1.3 创建数据连接 - CreateConnections](APIs/createconnections-7-1-3.md) — `POST /v1/{project_id}/data-connections`
- [7.1.4 测试创建数据连接 - DebugDataconnection](APIs/debugdataconnection-7-1-4.md) — `POST /v1/{project_id}/data-connections/validation`
- [7.1.5 查询单个数据连接信息 - ShowDataconnection](APIs/showdataconnection-7-1-5.md) — `GET /v1/{project_id}/data-connections/{data_connection_id}`
- [7.1.6 更新数据连接信息 - UpdateDataconnection](APIs/updatedataconnection-7-1-6.md) — `PUT /v1/{project_id}/data-connections/{data_connection_id}`
- [7.2.1 DataArtsStudio实例一键购买接口 - PayForDgcOneKey](APIs/payfordgconekey-7-2-1.md) — `POST /v1/{project_id}/instances/onekey-purchase`
- [7.3.1 获取工作空间列表 - ListManagerWorkSpaces](APIs/listmanagerworkspaces-7-3-1.md) — `GET /v1/{project_id}/workspaces/{instance_id}`
- [7.3.2 创建工作空间 - CreateManagerWorkSpace](APIs/createmanagerworkspace-7-3-2.md) — `POST /v1/{project_id}/workspaces/{instance_id}`
- [7.3.3 获取单个工作空间信息 - ShowWorkSpace](APIs/showworkspace-7-3-3.md) — `GET /v1/{project_id}/workspaces/{instance_id}/{workspace_id}`
- [7.3.4 冻结工作空间 - FreezeWorkspace](APIs/freezeworkspace-7-3-4.md) — `POST /v1/{project_id}/{instance_id}/workspace/{workspace_id}/frozen-workspace`
- [7.3.5 解冻工作空间 - UnfreezeWorkspace](APIs/unfreezeworkspace-7-3-5.md) — `POST /v1/{project_id}/{instance_id}/workspace/{workspace_id}/unfrozen-`
- [7.3.6 编辑工作空间 - UpdateWorkspace](APIs/updateworkspace-7-3-6.md) — `PUT /v1/{project_id}/{instance_id}/update-workspace/{workspace_id}`
- [7.3.7 根据userId获取对应的工作空间集合 - ListWorkspacesForUser](APIs/listworkspacesforuser-7-3-7.md) — `GET /v1/{project_id}/{instance_id}/workspaces/{user_id}`
- [7.4.1 获取实例列表 - ListDataArtsStudioInstances](APIs/listdataartsstudioinstances-7-4-1.md) — `GET /v1/{project_id}/instances`
- [7.5.1 获取工作空间用户角色 - ListWorkspaceRoles](APIs/listworkspaceroles-7-5-1.md) — `GET /v2/{project_id}/users/role`
- [7.5.2 编辑工作空间用户或用户组 - UpdateWorkSpaceUserOrGroup](APIs/updateworkspaceuserorgroup-7-5-2.md) — `PUT /v2/{project_id}/{workspace_id}/users/{user_id}`
- [7.5.3 获取工作空间用户信息 - ListWorkspaceusers](APIs/listworkspaceusers-7-5-3.md) — `GET /v2/{project_id}/{workspace_id}/users`
- [7.5.4 添加工作空间用户 - AddWorkSpaceUsers](APIs/addworkspaceusers-7-5-4.md) — `POST /v2/{project_id}/{workspace_id}/users`
- [7.5.5 删除工作空间用户 - DeleteWorkspaceusers](APIs/deleteworkspaceusers-7-5-5.md) — `POST /v2/{project_id}/{workspace_id}/delete-users`
- [7.6.1 获取数据库列表 - ListDatabases_offline](APIs/listdatabases_offline-7-6-1.md) — `GET /v2/{project_id}/{connection_id}/databases`
- [7.6.2 获取schemas - ListSchemas_offline](APIs/listschemas_offline-7-6-2.md) — `GET /v2/{project_id}/{connection_id}/schemas`
- [7.6.3 获取数据源中的表 - ListDataTables_offline](APIs/listdatatables_offline-7-6-3.md) — `GET /v2/{project_id}/{connection_id}/datatables`
- [7.6.4 获取数据源中表的字段 - ListColumns_offline](APIs/listcolumns_offline-7-6-4.md) — `GET /v2/{project_id}/{connection_id}/datatables/{table_id}/columns`
- [7.7.1 规格变更接口 - ChangeResource](APIs/changeresource-7-7-1.md) — `POST /v1/{project_id}/change-resource`
