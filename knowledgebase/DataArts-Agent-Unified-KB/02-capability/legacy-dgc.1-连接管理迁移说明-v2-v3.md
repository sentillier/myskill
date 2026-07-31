---
capability_id: legacy-dgc.1-连接管理迁移说明-v2-v3
domain: legacy-dgc
relation: composite
evidence_type: source_document
---

# 1 连接管理迁移说明（v2 → v3）

原文位置：`10.1 连接管理迁移说明（v2 → v3）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListDataconnections` → [ListDataconnections](../04-api/modules/management-center/APIs/listdataconnections-7-1-2.md)（exact，风险：read）
- `DGC.DeleteConnction` → [DeleteDataconnection](../04-api/modules/management-center/APIs/deletedataconnection-7-1-1.md)（alias，风险：destructive）
