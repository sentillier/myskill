---
capability_id: data-assets-lineage.数据资产与血缘-asset-lineage
domain: data-assets-lineage
relation: composite
evidence_type: source_document
---

# 数据资产与血缘 Asset / Lineage

原文位置：`7. 数据资产与血缘 Asset / Lineage`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ShowLineage` → [ShowLineage](../04-api/modules/data-catalog/APIs/showlineage-10-8-2.md)（exact，风险：read）
- `DataArtsStudio.ShowLineageBulk` → [ShowLineageBulk](../04-api/modules/data-catalog/APIs/showlineagebulk-10-10-9.md)（exact，风险：read）
- `DataArtsStudio.CreateLineageInfo` → [CreateLineageInfo](../04-api/modules/data-catalog/APIs/createlineageinfo-10-8-4.md)（exact，风险：write）
- `DataArtsStudio.ImportLineage` → [ImportLineage](../04-api/modules/data-catalog/APIs/importlineage-10-8-3.md)（exact，风险：write）
- `DataArtsStudio.ImportDataMapLineage` → [ImportDataMapLineage](../04-api/modules/data-catalog/APIs/importdatamaplineage-10-10-18.md)（exact，风险：write）
- `DataArtsStudio.ShowDatamapLineage` → [ShowDatamapLineage](../04-api/modules/data-catalog/APIs/showdatamaplineage-10-10-8.md)（exact，风险：read）
- `DataArtsStudio.CreateOrUpdateAsset` → [CreateOrUpdateAsset](../04-api/modules/data-catalog/APIs/createorupdateasset-10-4-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteAsset` → [DeleteAsset](../04-api/modules/data-catalog/APIs/deleteasset-10-4-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowBusinessAssets` → [ShowBusinessAssets](../04-api/modules/data-catalog/APIs/showbusinessassets-10-1-1.md)（exact，风险：read）
- `DataArtsStudio.ShowBusinessAssetsStatistic` → [ShowBusinessAssetsStatistic](../04-api/modules/data-catalog/APIs/showbusinessassetsstatistic-10-3-2.md)（exact，风险：read）
- `DataArtsStudio.ShowBusinessAssetsTree` → [ShowBusinessAssetsTree](../04-api/modules/data-catalog/APIs/showbusinessassetstree-10-1-2.md)（exact，风险：read）
- `DataArtsStudio.ShowTechnicalAssetsStatistic` → [ShowTechnicalAssetsStatistic](../04-api/modules/data-catalog/APIs/showtechnicalassetsstatistic-10-3-1.md)（exact，风险：read）
- `DataArtsStudio.CreateOrUpdateEntities` → [CreateOrUpdateEntities](../04-api/modules/data-catalog/APIs/createorupdateentities-10-10-5.md)（exact，风险：write）
- `DataArtsStudio.ShowEntities` → [ShowEntities](../04-api/modules/data-catalog/APIs/showentities-10-4-1.md)（exact，风险：read）
- `DataArtsStudio.ShowEntityInfoByGuid` → [ShowEntityInfoByGuid](../04-api/modules/data-catalog/APIs/showentityinfobyguid-10-4-2.md)（exact，风险：read）
- `DataArtsStudio.DeleteEntity` → [DeleteEntity](../04-api/modules/data-catalog/APIs/deleteentity-10-10-7.md)（exact，风险：destructive）
- `DataArtsStudio.ListEntityDetails` → [ListEntityDetails](../04-api/modules/data-catalog/APIs/listentitydetails-10-10-15.md)（exact，风险：read）
- `DataArtsStudio.UpdateEntityAttribute` → [UpdateEntityAttribute](../04-api/modules/data-catalog/APIs/updateentityattribute-10-4-5.md)（exact，风险：write）
- `DataArtsStudio.AddDesignEntityTags` → [AddDesignEntityTags](../04-api/modules/data-architecture/APIs/adddesignentitytags-8-25-1.md)（exact，风险：write）
- `DataArtsStudio.RemoveDesignEntityTags` → [RemoveDesignEntityTags](../04-api/modules/data-architecture/APIs/removedesignentitytags-8-25-2.md)（exact，风险：destructive）
- `DataArtsStudio.AddTagToAsset` → [AddTagToAsset](../04-api/modules/data-catalog/APIs/addtagtoasset-10-11-2.md)（exact，风险：write）
- `DataArtsStudio.BatchTag` → [BatchTag](../04-api/modules/data-catalog/APIs/batchtag-10-10-12.md)（exact，风险：write）
- `DataArtsStudio.ShowTags` → [ShowTags](../04-api/modules/data-catalog/APIs/showtags-10-10-2.md)（exact，风险：read）
- `DataArtsStudio.ShowGlossaryList` → [ShowGlossaryList](../04-api/modules/data-catalog/APIs/showglossarylist-10-11-1.md)（exact，风险：read）
- `DataArtsStudio.ListRelations` → [ListRelations](../04-api/modules/data-architecture/APIs/listrelations-8-22-5.md)（exact，风险：read）
- `DataArtsStudio.ShowRelationById` → [ShowRelationById](../04-api/modules/data-architecture/APIs/showrelationbyid-8-22-6.md)（exact，风险：read）
- `DataArtsStudio.ShowPathById` → [ShowPathById](../04-api/modules/data-service/APIs/showpathbyid-11-5-11.md)（exact，风险：read）
- `DataArtsStudio.ShowPathObjectById` → [ShowPathObjectById](../04-api/modules/data-service/APIs/showpathobjectbyid-11-5-12.md)（exact，风险：read）
- `DataArtsStudio.ListLogicEntities` → [ListLogicEntities](../04-api/modules/data-catalog/APIs/listlogicentities-10-10-17.md)（exact，风险：read）
- `DataArtsStudio.ShowDataDetail` → [ShowDataDetail](../04-api/modules/data-catalog/APIs/showdatadetail-10-10-6.md)（exact，风险：read）
- `DataArtsStudio.ShowDataSets` → [ShowDataSets](../04-api/modules/data-catalog/APIs/showdatasets-10-10-4.md)（exact，风险：read）
- `DataArtsStudio.ShowUnrelatedTable` → [ShowUnrelatedTable](../04-api/modules/data-catalog/APIs/showunrelatedtable-10-8-1.md)（exact，风险：read）
- `DataArtsStudio.ShowMetricAssets` → [ShowMetricAssets](../04-api/modules/data-catalog/APIs/showmetricassets-10-2-2.md)（exact，风险：read）
- `DataArtsStudio.ShowMetricTree` → [ShowMetricTree](../04-api/modules/data-catalog/APIs/showmetrictree-10-2-1.md)（exact，风险：read）
- `DataArtsStudio.ListMetricRelations` → [ListMetricRelations](../04-api/modules/data-architecture/APIs/listmetricrelations-8-20-8.md)（exact，风险：read）
- `DataArtsStudio.SearchDwByType` → [SearchDwByType](../04-api/modules/data-architecture/APIs/searchdwbytype-8-4-1.md)（exact，风险：read）
- `DataArtsStudio.SearchIdByPath` → [SearchIdByPath](../04-api/modules/data-service/APIs/searchidbypath-11-5-10.md)（exact，风险：read）
- `DataArtsStudio.SearchFieldsForRelation` → [SearchFieldsForRelation](../04-api/modules/data-architecture/APIs/searchfieldsforrelation-8-22-14.md)（exact，风险：read）
- `DataArtsStudio.ListAllTables` → [ListAllTables](../04-api/modules/data-architecture/APIs/listalltables-8-2-1.md)（exact，风险：read）
- `DataArtsStudio.ListDataTables` → **待核验**（当前 API 事实层未找到可靠对应）
