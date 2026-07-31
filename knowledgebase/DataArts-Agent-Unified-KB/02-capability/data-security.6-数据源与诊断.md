---
capability_id: data-security.6-数据源与诊断
domain: data-security
relation: composite
evidence_type: source_document
---

# 6 数据源与诊断

原文位置：`5.6 数据源与诊断`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListSecurityDatasourceConfigurations` → [ListSecurityDatasourceConfigurations](../04-api/modules/data-security/APIs/listsecuritydatasourceconfigurations-12-1-15.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityDatasourceUrls` → [ListSecurityDatasourceUrls](../04-api/modules/data-security/APIs/listsecuritydatasourceurls-12-1-16.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityDlfDataWareHouses` → [ListSecurityDlfDataWareHouses](../04-api/modules/data-security/APIs/listsecuritydlfdatawarehouses-12-6-1.md)（exact，风险：read）
- `DataArtsStudio.BatchUpdateSecurityDlfDataWareHouses` → [BatchUpdateSecurityDlfDataWareHouses](../04-api/modules/data-security/APIs/batchupdatesecuritydlfdatawarehouses-12-6-2.md)（exact，风险：write）
- `DataArtsStudio.ExecuteSecurityDiagnose` → [ExecuteSecurityDiagnose](../04-api/modules/data-security/APIs/executesecuritydiagnose-12-11-1.md)（exact，风险：execute）
- `DataArtsStudio.ShowSecurityDatasourceProtectionDiagnoseResult` → [ShowSecurityDatasourceProtectionDiagnoseResult](../04-api/modules/data-security/APIs/showsecuritydatasourceprotectiondiagnoseresult-12-11-6.md)（exact，风险：read）
- `DataArtsStudio.ShowSecurityPermissionManagementDiagnoseResult` → [ShowSecurityPermissionManagementDiagnoseResult](../04-api/modules/data-security/APIs/showsecuritypermissionmanagementdiagnoseresult-12-11-3.md)（exact，风险：read）
- `DataArtsStudio.ShowSecuritySensitiveDataDiagnoseResult` → [ShowSecuritySensitiveDataDiagnoseResult](../04-api/modules/data-security/APIs/showsecuritysensitivedatadiagnoseresult-12-11-4.md)（exact，风险：read）
- `DataArtsStudio.ListSecuritySensitiveDataOverviews` → [ListSecuritySensitiveDataOverviews](../04-api/modules/data-security/APIs/listsecuritysensitivedataoverviews-12-7-1.md)（exact，风险：read）
- `DataArtsStudio.ListSecuritySensitiveDataDetails` → [ListSecuritySensitiveDataDetails](../04-api/modules/data-security/APIs/listsecuritysensitivedatadetails-12-7-2.md)（exact，风险：read）
- `DataArtsStudio.ShowSecurityAdmin` → [ShowSecurityAdmin](../04-api/modules/data-security/APIs/showsecurityadmin-12-13-1.md)（exact，风险：read）
