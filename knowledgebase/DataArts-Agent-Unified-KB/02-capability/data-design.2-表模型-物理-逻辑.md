---
capability_id: data-design.2-表模型-物理-逻辑
domain: data-design
relation: composite
evidence_type: source_document
---

# 2 表模型（物理 + 逻辑）

原文位置：`3.2 表模型（物理 + 逻辑）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateTableModel` → [CreateTableModel](../04-api/modules/data-architecture/APIs/createtablemodel-8-22-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateTableModel` → [UpdateTableModel](../04-api/modules/data-architecture/APIs/updatetablemodel-8-22-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteTableModel` → [DeleteTableModel](../04-api/modules/data-architecture/APIs/deletetablemodel-8-22-4.md)（exact，风险：destructive）
- `DataArtsStudio.ListTableModels` → [ListTableModels](../04-api/modules/data-architecture/APIs/listtablemodels-8-22-1.md)（exact，风险：read）
- `DataArtsStudio.ShowTableModelById` → [ShowTableModelById](../04-api/modules/data-architecture/APIs/showtablemodelbyid-8-22-8.md)（exact，风险：read）
- `DataArtsStudio.ListTableModelRelations` → [ListTableModelRelations](../04-api/modules/data-architecture/APIs/listtablemodelrelations-8-22-7.md)（exact，风险：read）
- `DataArtsStudio.CountTableModels` → [CountTableModels](../04-api/modules/data-architecture/APIs/counttablemodels-8-1-2.md)（exact，风险：read）
- `DataArtsStudio.BatchCreateDesignTableModelsFromLogic` → [BatchCreateDesignTableModelsFromLogic](../04-api/modules/data-architecture/APIs/batchcreatedesigntablemodelsfromlogic-8-22-16.md)（exact，风险：write）
- `DataArtsStudio.ListFactLogicTables` → [ListFactLogicTables](../04-api/modules/data-architecture/APIs/listfactlogictables-8-18-1.md)（exact，风险：read）
- `DataArtsStudio.ShowFactLogicTableById` → [ShowFactLogicTableById](../04-api/modules/data-architecture/APIs/showfactlogictablebyid-8-18-3.md)（exact，风险：read）
- `DataArtsStudio.DeleteDesignFactLogicTable` → [DeleteDesignFactLogicTable](../04-api/modules/data-architecture/APIs/deletedesignfactlogictable-8-18-2.md)（exact，风险：destructive）
- `DataArtsStudio.CheckFactLogicTableStatus` → [CheckFactLogicTableStatus](../04-api/modules/data-architecture/APIs/checkfactlogictablestatus-8-18-4.md)（exact，风险：read）
- `DataArtsStudio.ListDimensionLogicTables` → [ListDimensionLogicTables](../04-api/modules/data-architecture/APIs/listdimensionlogictables-8-17-1.md)（exact，风险：read）
- `DataArtsStudio.ShowDimensionLogicTableById` → [ShowDimensionLogicTableById](../04-api/modules/data-architecture/APIs/showdimensionlogictablebyid-8-17-3.md)（exact，风险：read）
- `DataArtsStudio.DeleteDesignDimensionLogicTable` → [DeleteDesignDimensionLogicTable](../04-api/modules/data-architecture/APIs/deletedesigndimensionlogictable-8-17-2.md)（exact，风险：destructive）
- `DataArtsStudio.ListDesignDataLayers` → [ListDesignDataLayers](../04-api/modules/data-architecture/APIs/listdesigndatalayers-8-27-1.md)（exact，风险：read）
- `DataArtsStudio.SearchCustomizedFields` → [SearchCustomizedFields](../04-api/modules/data-architecture/APIs/searchcustomizedfields-8-24-1.md)（exact，风险：read）
- `DataArtsStudio.ListLogicEntities` → [ListLogicEntities](../04-api/modules/data-catalog/APIs/listlogicentities-10-10-17.md)（exact，风险：read）
- `DataArtsStudio.CreateDesignAggregationLogicTable` → [CreateDesignAggregationLogicTable](../04-api/modules/data-architecture/APIs/createdesignaggregationlogictable-8-19-2.md)（exact，风险：write）
- `DataArtsStudio.CreateDesignDimension` → [CreateDesignDimension](../04-api/modules/data-architecture/APIs/createdesigndimension-8-15-2.md)（exact，风险：write）
- `DataArtsStudio.CreateDesignAtomicIndex` → [CreateDesignAtomicIndex](../04-api/modules/data-architecture/APIs/createdesignatomicindex-8-12-2.md)（exact，风险：write）
