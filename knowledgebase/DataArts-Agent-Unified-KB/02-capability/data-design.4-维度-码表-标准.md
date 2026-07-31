---
capability_id: data-design.4-维度-码表-标准
domain: data-design
relation: composite
evidence_type: source_document
---

# 4 维度 / 码表 / 标准

原文位置：`3.4 维度 / 码表 / 标准`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateDesignDimension` → [CreateDesignDimension](../04-api/modules/data-architecture/APIs/createdesigndimension-8-15-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateDesignDimension` → [UpdateDesignDimension](../04-api/modules/data-architecture/APIs/updatedesigndimension-8-15-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteDesignDimension` → [DeleteDesignDimension](../04-api/modules/data-architecture/APIs/deletedesigndimension-8-15-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowDimensionById` → [ShowDimensionById](../04-api/modules/data-architecture/APIs/showdimensionbyid-8-15-5.md)（exact，风险：read）
- `DataArtsStudio.ListDimensions` → [ListDimensions](../04-api/modules/data-architecture/APIs/listdimensions-8-15-1.md)（exact，风险：read）
- `DataArtsStudio.ListDimensionGroups` → [ListDimensionGroups](../04-api/modules/data-architecture/APIs/listdimensiongroups-8-15-6.md)（exact，风险：read）
- `DataArtsStudio.CheckDimensionStatus` → [CheckDimensionStatus](../04-api/modules/data-architecture/APIs/checkdimensionstatus-8-15-7.md)（exact，风险：read）
- `DataArtsStudio.CreateCodeTable` → [CreateCodeTable](../04-api/modules/data-architecture/APIs/createcodetable-8-5-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateCodeTable` → [UpdateCodeTable](../04-api/modules/data-architecture/APIs/updatecodetable-8-5-4.md)（exact，风险：write）
- `DataArtsStudio.DeleteCodeTable` → [DeleteCodeTable](../04-api/modules/data-architecture/APIs/deletecodetable-8-5-3.md)（exact，风险：destructive）
- `DataArtsStudio.SearchCodeTables` → [SearchCodeTables](../04-api/modules/data-architecture/APIs/searchcodetables-8-5-1.md)（exact，风险：read）
- `DataArtsStudio.SearchCodeTableValues` → [SearchCodeTableValues](../04-api/modules/data-architecture/APIs/searchcodetablevalues-8-5-6.md)（exact，风险：read）
- `DataArtsStudio.UpdateCodeTableValues` → [UpdateCodeTableValues](../04-api/modules/data-architecture/APIs/updatecodetablevalues-8-5-7.md)（exact，风险：write）
- `DataArtsStudio.ShowCodeTableById` → [ShowCodeTableById](../04-api/modules/data-architecture/APIs/showcodetablebyid-8-5-5.md)（exact，风险：read）
- `DataArtsStudio.CreateStandard` → [CreateStandard](../04-api/modules/data-architecture/APIs/createstandard-8-3-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateStandard` → [UpdateStandard](../04-api/modules/data-architecture/APIs/updatestandard-8-3-4.md)（exact，风险：write）
- `DataArtsStudio.DeleteStandard` → [DeleteStandard](../04-api/modules/data-architecture/APIs/deletestandard-8-3-3.md)（exact，风险：destructive）
- `DataArtsStudio.ShowStandardById` → [ShowStandardById](../04-api/modules/data-architecture/APIs/showstandardbyid-8-3-5.md)（exact，风险：read）
- `DataArtsStudio.ListAllStandards` → [ListAllStandards](../04-api/modules/data-architecture/APIs/listallstandards-8-3-1.md)（exact，风险：read）
- `DataArtsStudio.CountStandards` → [CountStandards](../04-api/modules/data-architecture/APIs/countstandards-8-1-4.md)（exact，风险：read）
- `DataArtsStudio.CreateStandardTemplate` → [CreateStandardTemplate](../04-api/modules/data-architecture/APIs/createstandardtemplate-8-7-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateStandardTemplate` → [UpdateStandardTemplate](../04-api/modules/data-architecture/APIs/updatestandardtemplate-8-7-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteStandardTemplate` → [DeleteStandardTemplate](../04-api/modules/data-architecture/APIs/deletestandardtemplate-8-7-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowStandardTemplate` → [ShowStandardTemplate](../04-api/modules/data-architecture/APIs/showstandardtemplate-8-7-1.md)（exact，风险：read）
- `DataArtsStudio.SearchVersions` → [SearchVersions](../04-api/modules/data-architecture/APIs/searchversions-8-21-1.md)（exact，风险：read）
