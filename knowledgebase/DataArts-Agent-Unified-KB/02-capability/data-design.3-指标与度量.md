---
capability_id: data-design.3-指标与度量
domain: data-design
relation: composite
evidence_type: source_document
---

# 3 指标与度量

原文位置：`3.3 指标与度量`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateDesignAtomicIndex` → [CreateDesignAtomicIndex](../04-api/modules/data-architecture/APIs/createdesignatomicindex-8-12-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateDesignAtomicIndex` → [UpdateDesignAtomicIndex](../04-api/modules/data-architecture/APIs/updatedesignatomicindex-8-12-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteDesignAtomicIndex` → [DeleteDesignAtomicIndex](../04-api/modules/data-architecture/APIs/deletedesignatomicindex-8-12-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowAtomicIndexById` → [ShowAtomicIndexById](../04-api/modules/data-architecture/APIs/showatomicindexbyid-8-12-5.md)（exact，风险：read）
- `DataArtsStudio.SearchAtomicIndexes` → [SearchAtomicIndexes](../04-api/modules/data-architecture/APIs/searchatomicindexes-8-12-1.md)（exact，风险：read）
- `DataArtsStudio.CreateDesignDerivativeIndex` → [CreateDesignDerivativeIndex](../04-api/modules/data-architecture/APIs/createdesignderivativeindex-8-13-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateDesignDerivativeIndex` → [UpdateDesignDerivativeIndex](../04-api/modules/data-architecture/APIs/updatedesignderivativeindex-8-13-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteDesignDerivativeIndex` → [DeleteDesignDerivativeIndex](../04-api/modules/data-architecture/APIs/deletedesignderivativeindex-8-13-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowDerivativeIndexById` → [ShowDerivativeIndexById](../04-api/modules/data-architecture/APIs/showderivativeindexbyid-8-13-5.md)（exact，风险：read）
- `DataArtsStudio.ListDerivativeIndexes` → [ListDerivativeIndexes](../04-api/modules/data-architecture/APIs/listderivativeindexes-8-13-1.md)（exact，风险：read）
- `DataArtsStudio.CreateDesignCompoundMetric` → [CreateDesignCompoundMetric](../04-api/modules/data-architecture/APIs/createdesigncompoundmetric-8-14-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateDesignCompoundMetric` → [UpdateDesignCompoundMetric](../04-api/modules/data-architecture/APIs/updatedesigncompoundmetric-8-14-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteDesignCompoundMetric` → [DeleteDesignCompoundMetric](../04-api/modules/data-architecture/APIs/deletedesigncompoundmetric-8-14-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowCompoundMetricById` → [ShowCompoundMetricById](../04-api/modules/data-architecture/APIs/showcompoundmetricbyid-8-14-5.md)（exact，风险：read）
- `DataArtsStudio.ListCompoundMetrics` → [ListCompoundMetrics](../04-api/modules/data-architecture/APIs/listcompoundmetrics-8-14-1.md)（exact，风险：read）
- `DataArtsStudio.CreateDesignAggregationLogicTable` → [CreateDesignAggregationLogicTable](../04-api/modules/data-architecture/APIs/createdesignaggregationlogictable-8-19-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateDesignAggregationLogicTable` → [UpdateDesignAggregationLogicTable](../04-api/modules/data-architecture/APIs/updatedesignaggregationlogictable-8-19-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteDesignAggregationLogicTable` → [DeleteDesignAggregationLogicTable](../04-api/modules/data-architecture/APIs/deletedesignaggregationlogictable-8-19-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowAggregationLogicTableById` → [ShowAggregationLogicTableById](../04-api/modules/data-architecture/APIs/showaggregationlogictablebyid-8-19-5.md)（exact，风险：read）
- `DataArtsStudio.ListAggregationLogicTables` → [ListAggregationLogicTables](../04-api/modules/data-architecture/APIs/listaggregationlogictables-8-19-1.md)（exact，风险：read）
- `DataArtsStudio.ListBizMetrics` → [ListBizMetrics](../04-api/modules/data-architecture/APIs/listbizmetrics-8-20-1.md)（exact，风险：read）
- `DataArtsStudio.CreateBizMetric` → [CreateBizMetric](../04-api/modules/data-architecture/APIs/createbizmetric-8-20-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateBizMetric` → [UpdateBizMetric](../04-api/modules/data-architecture/APIs/updatebizmetric-8-20-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteBizMetric` → [DeleteBizMetric](../04-api/modules/data-architecture/APIs/deletebizmetric-8-20-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowBizMetricById` → [ShowBizMetricById](../04-api/modules/data-architecture/APIs/showbizmetricbyid-8-20-5.md)（exact，风险：read）
- `DataArtsStudio.ListBizMetricDimensions` → [ListBizMetricDimensions](../04-api/modules/data-architecture/APIs/listbizmetricdimensions-8-20-6.md)（exact，风险：read）
- `DataArtsStudio.ListBizMetricOwners` → [ListBizMetricOwners](../04-api/modules/data-architecture/APIs/listbizmetricowners-8-20-7.md)（exact，风险：read）
- `DataArtsStudio.ListMetricRelations` → [ListMetricRelations](../04-api/modules/data-architecture/APIs/listmetricrelations-8-20-8.md)（exact，风险：read）
- `DataArtsStudio.ShowMetricAssets` → [ShowMetricAssets](../04-api/modules/data-catalog/APIs/showmetricassets-10-2-2.md)（exact，风险：read）
- `DataArtsStudio.ShowMetricTree` → [ShowMetricTree](../04-api/modules/data-catalog/APIs/showmetrictree-10-2-1.md)（exact，风险：read）
