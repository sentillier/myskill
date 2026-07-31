---
capability_id: data-service.4-服务目录与统计
domain: data-service
relation: composite
evidence_type: source_document
---

# 4 服务目录与统计

原文位置：`4.4 服务目录与统计`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateServiceCatalog` → [CreateServiceCatalog](../04-api/modules/data-service/APIs/createservicecatalog-11-5-6.md)（exact，风险：write）
- `DataArtsStudio.DeleteServiceCatalog` → [DeleteServiceCatalog](../04-api/modules/data-service/APIs/deleteservicecatalog-11-5-7.md)（exact，风险：destructive）
- `DataArtsStudio.ListApiCatalogList` → [ListApiCatalogList](../04-api/modules/data-service/APIs/listapicataloglist-11-5-2.md)（exact，风险：read）
- `DataArtsStudio.ShowApiDashboard` → [ShowApiDashboard](../04-api/modules/data-service/APIs/showapidashboard-11-8-8.md)（exact，风险：read）
- `DataArtsStudio.ShowApisDashboard` → [ShowApisDashboard](../04-api/modules/data-service/APIs/showapisdashboard-11-8-7.md)（exact，风险：read）
- `DataArtsStudio.ShowApisDetail` → [ShowApisDetail](../04-api/modules/data-service/APIs/showapisdetail-11-8-5.md)（exact，风险：read）
- `DataArtsStudio.ShowApisOverview` → [ShowApisOverview](../04-api/modules/data-service/APIs/showapisoverview-11-8-1.md)（exact，风险：read）
- `DataArtsStudio.ShowAppsDashboard` → [ShowAppsDashboard](../04-api/modules/data-service/APIs/showappsdashboard-11-8-9.md)（exact，风险：read）
- `DataArtsStudio.ShowAppsDetail` → [ShowAppsDetail](../04-api/modules/data-service/APIs/showappsdetail-11-8-6.md)（exact，风险：read）
- `DataArtsStudio.ShowAppsOverview` → [ShowAppsOverview](../04-api/modules/data-service/APIs/showappsoverview-11-8-2.md)（exact，风险：read）
- `DataArtsStudio.ListApisTop` → [ListApisTop](../04-api/modules/data-service/APIs/listapistop-11-8-3.md)（exact，风险：read）
- `DataArtsStudio.ListApiTopN` → [ListApiTopN](../04-api/modules/data-service/APIs/listapitopn-11-8-10.md)（exact，风险：read）
- `DataArtsStudio.ListAppsTop` → [ListAppsTop](../04-api/modules/data-service/APIs/listappstop-11-8-4.md)（exact，风险：read）
- `DataArtsStudio.ExportDataServiceExcel` → [ExportDataServiceExcel](../04-api/modules/data-service/APIs/exportdataserviceexcel-11-1-15.md)（exact，风险：write）
- `DataArtsStudio.ExportDataServiceExcelTemplate` → [ExportDataServiceExcelTemplate](../04-api/modules/data-service/APIs/exportdataserviceexceltemplate-11-1-17.md)（exact，风险：write）
- `DataArtsStudio.ExportDataServiceZip` → [ExportDataServiceZip](../04-api/modules/data-service/APIs/exportdataservicezip-11-1-16.md)（exact，风险：write）
- `DataArtsStudio.ImportDataServiceExcel` → [ImportDataServiceExcel](../04-api/modules/data-service/APIs/importdataserviceexcel-11-1-14.md)（exact，风险：write）
