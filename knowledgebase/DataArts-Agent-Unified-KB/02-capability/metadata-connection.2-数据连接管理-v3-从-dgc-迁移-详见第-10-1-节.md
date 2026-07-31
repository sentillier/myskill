---
capability_id: metadata-connection.2-数据连接管理-v3-从-dgc-迁移-详见第-10-1-节
domain: metadata-connection
relation: composite
evidence_type: source_document
---

# 2 数据连接管理（v3 从 DGC 迁移，详见第 10.1 节）

原文位置：`9.2 数据连接管理（v3 从 DGC 迁移，详见第 10.1 节）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateConnections` → [CreateConnections](../04-api/modules/management-center/APIs/createconnections-7-1-3.md)（exact，风险：write）
- `DataArtsStudio.ListDataconnections` → [ListDataconnections](../04-api/modules/management-center/APIs/listdataconnections-7-1-2.md)（exact，风险：read）
- `DataArtsStudio.ShowDataconnection` → [ShowDataconnection](../04-api/modules/management-center/APIs/showdataconnection-7-1-5.md)（exact，风险：read）
- `DataArtsStudio.UpdateDataconnection` → [UpdateDataconnection](../04-api/modules/management-center/APIs/updatedataconnection-7-1-6.md)（exact，风险：write）
- `DataArtsStudio.DeleteDataconnection` → [DeleteDataconnection](../04-api/modules/management-center/APIs/deletedataconnection-7-1-1.md)（exact，风险：destructive）
- `DataArtsStudio.AuthorizeDataConnection` → **待核验**（当前 API 事实层未找到可靠对应）
