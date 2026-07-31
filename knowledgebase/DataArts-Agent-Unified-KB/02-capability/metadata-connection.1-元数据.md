---
capability_id: metadata-connection.1-元数据
domain: metadata-connection
relation: composite
evidence_type: source_document
---

# 1 元数据

原文位置：`9.1 元数据`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListDatabases` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.ListSchemas` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.ListAllTables` → [ListAllTables](../04-api/modules/data-architecture/APIs/listalltables-8-2-1.md)（exact，风险：read）
- `DataArtsStudio.ListDataTables` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.ListColumns` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.ShowQueues` → [ShowQueues](../04-api/modules/data-catalog/APIs/showqueues-10-10-13.md)（exact，风险：read）
- `DataArtsStudio.ShowNodes` → [ShowNodes](../04-api/modules/data-catalog/APIs/shownodes-10-10-10.md)（exact，风险：read）
- `DataArtsStudio.BatchSyncMetadata` → [BatchSyncMetadata](../04-api/modules/data-catalog/APIs/batchsyncmetadata-10-10-1.md)（exact，风险：write）
