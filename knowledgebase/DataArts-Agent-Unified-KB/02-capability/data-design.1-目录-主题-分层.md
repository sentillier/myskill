---
capability_id: data-design.1-目录-主题-分层
domain: data-design
relation: composite
evidence_type: source_document
---

# 1 目录 / 主题 / 分层

原文位置：`3.1 目录 / 主题 / 分层`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListCatalogList` → [ListCatalogList](../04-api/modules/data-service/APIs/listcataloglist-11-5-3.md)（exact，风险：read）
- `DataArtsStudio.ListAllCatalogList` → [ListAllCatalogList](../04-api/modules/data-service/APIs/listallcataloglist-11-5-1.md)（exact，风险：read）
- `DataArtsStudio.ListCatalogTree` → [ListCatalogTree](../04-api/modules/data-architecture/APIs/listcatalogtree-8-6-1.md)（exact，风险：read）
- `DataArtsStudio.ShowCatalogDetail` → [ShowCatalogDetail](../04-api/modules/data-service/APIs/showcatalogdetail-11-5-5.md)（exact，风险：read）
- `DataArtsStudio.CreateCatalog` → [CreateCatalog](../04-api/modules/data-architecture/APIs/createcatalog-8-6-3.md)（exact，风险：write）
- `DataArtsStudio.UpdateCatalog` → [UpdateCatalog](../04-api/modules/data-service/APIs/updatecatalog-11-5-4.md)（exact，风险：write）
- `DataArtsStudio.DeleteCatalog` → [DeleteCatalog](../04-api/modules/data-architecture/APIs/deletecatalog-8-6-5.md)（exact，风险：destructive）
- `DataArtsStudio.ChangeCatalog` → [ChangeCatalog](../04-api/modules/data-architecture/APIs/changecatalog-8-6-4.md)（exact，风险：write）
- `DataArtsStudio.MigrateCatalog` → [MigrateCatalog](../04-api/modules/data-service/APIs/migratecatalog-11-5-8.md)（exact，风险：execute）
- `DataArtsStudio.ImportCatalogs` → [ImportCatalogs](../04-api/modules/data-architecture/APIs/importcatalogs-8-23-2.md)（exact，风险：write）
- `DataArtsStudio.SearchCatalogs` → [SearchCatalogs](../04-api/modules/data-architecture/APIs/searchcatalogs-8-6-2.md)（exact，风险：read）
- `DataArtsStudio.ListCategoriesTree` → [ListCategoriesTree](../04-api/modules/data-catalog/APIs/listcategoriestree-10-10-16.md)（exact，风险：read）
- `DataArtsStudio.ListCategory` → [ListCategory](../04-api/modules/data-quality/APIs/listcategory-9-1-1.md)（exact，风险：read）
- `DataArtsStudio.ListBusiness` → [ListBusiness](../04-api/modules/data-architecture/APIs/listbusiness-8-9-6.md)（exact，风险：read）
- `DataArtsStudio.ShowBizCatalogDetail` → [ShowBizCatalogDetail](../04-api/modules/data-architecture/APIs/showbizcatalogdetail-8-6-6.md)（exact，风险：read）
- `DataArtsStudio.CreateSubject` → [CreateSubject](../04-api/modules/data-architecture/APIs/createsubject-8-9-3.md)（exact，风险：write）
- `DataArtsStudio.CreateSubjectNew` → [CreateSubjectNew](../04-api/modules/data-architecture/APIs/createsubjectnew-8-9-9.md)（exact，风险：write）
- `DataArtsStudio.UpdateSubject` → [UpdateSubject](../04-api/modules/data-architecture/APIs/updatesubject-8-9-4.md)（exact，风险：write）
- `DataArtsStudio.UpdateSubjectNew` → [UpdateSubjectNew](../04-api/modules/data-architecture/APIs/updatesubjectnew-8-9-10.md)（exact，风险：write）
- `DataArtsStudio.DeleteSubject` → [DeleteSubject](../04-api/modules/data-architecture/APIs/deletesubject-8-9-2.md)（exact，风险：destructive）
- `DataArtsStudio.DeleteSubjectNew` → [DeleteSubjectNew](../04-api/modules/data-architecture/APIs/deletesubjectnew-8-9-8.md)（exact，风险：destructive）
- `DataArtsStudio.ListSubjectLevels` → [ListSubjectLevels](../04-api/modules/data-architecture/APIs/listsubjectlevels-8-10-1.md)（exact，风险：read）
- `DataArtsStudio.SearchSubject` → [SearchSubject](../04-api/modules/data-architecture/APIs/searchsubject-8-9-1.md)（exact，风险：read）
- `DataArtsStudio.SearchSubjectNew` → [SearchSubjectNew](../04-api/modules/data-architecture/APIs/searchsubjectnew-8-9-7.md)（exact，风险：read）
- `DataArtsStudio.ChangeSubjects` → [ChangeSubjects](../04-api/modules/data-architecture/APIs/changesubjects-8-10-2.md)（exact，风险：write）
- `DataArtsStudio.ListDesignDataLayers` → [ListDesignDataLayers](../04-api/modules/data-architecture/APIs/listdesigndatalayers-8-27-1.md)（exact，风险：read）
- `DataArtsStudio.UpdateDesignDataLayers` → [UpdateDesignDataLayers](../04-api/modules/data-architecture/APIs/updatedesigndatalayers-8-27-2.md)（exact，风险：write）
- `DataArtsStudio.CreateDirectory` → [CreateDirectory](../04-api/modules/data-architecture/APIs/createdirectory-8-11-2.md)（exact，风险：write）
- `DataArtsStudio.ListDirectories` → [ListDirectories](../04-api/modules/data-architecture/APIs/listdirectories-8-11-1.md)（exact，风险：read）
- `DataArtsStudio.UpdateDirectory` → [UpdateDirectory](../04-api/modules/data-architecture/APIs/updatedirectory-8-11-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteDirectory` → [DeleteDirectory](../04-api/modules/data-architecture/APIs/deletedirectory-8-11-4.md)（exact，风险：destructive）
