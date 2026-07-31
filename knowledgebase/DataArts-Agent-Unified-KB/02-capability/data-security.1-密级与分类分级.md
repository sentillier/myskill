---
capability_id: data-security.1-密级与分类分级
domain: data-security
relation: composite
evidence_type: source_document
---

# 1 密级与分类分级

原文位置：`5.1 密级与分类分级`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateSecuritySecrecyLevel` → [CreateSecuritySecrecyLevel](../04-api/modules/data-security/APIs/createsecuritysecrecylevel-12-5-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecuritySecrecyLevel` → [UpdateSecuritySecrecyLevel](../04-api/modules/data-security/APIs/updatesecuritysecrecylevel-12-5-5.md)（exact，风险：write）
- `DataArtsStudio.DeleteSecuritySecrecyLevels` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.ShowSecuritySecrecyLevel` → [ShowSecuritySecrecyLevel](../04-api/modules/data-security/APIs/showsecuritysecrecylevel-12-5-3.md)（exact，风险：read）
- `DataArtsStudio.ListSecuritySecrecyLevels` → [ListSecuritySecrecyLevels](../04-api/modules/data-security/APIs/listsecuritysecrecylevels-12-5-1.md)（exact，风险：read）
- `DataArtsStudio.CreateSecurityDataCategory` → [CreateSecurityDataCategory](../04-api/modules/data-security/APIs/createsecuritydatacategory-12-10-3.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecurityDataCategories` → [UpdateSecurityDataCategories](../04-api/modules/data-security/APIs/updatesecuritydatacategories-12-10-5.md)（exact，风险：write）
- `DataArtsStudio.BatchDeleteSecurityDataCategories` → [BatchDeleteSecurityDataCategories](../04-api/modules/data-security/APIs/batchdeletesecuritydatacategories-12-10-4.md)（exact，风险：write）
- `DataArtsStudio.ListSecurityDataCategories` → [ListSecurityDataCategories](../04-api/modules/data-security/APIs/listsecuritydatacategories-12-10-2.md)（exact，风险：read）
- `DataArtsStudio.CreateSecurityDataClassificationRule` → [CreateSecurityDataClassificationRule](../04-api/modules/data-security/APIs/createsecuritydataclassificationrule-12-2-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecurityDataClassificationRule` → [UpdateSecurityDataClassificationRule](../04-api/modules/data-security/APIs/updatesecuritydataclassificationrule-12-2-5.md)（exact，风险：write）
- `DataArtsStudio.DeleteSecurityDataClassificationRule` → [DeleteSecurityDataClassificationRule](../04-api/modules/data-security/APIs/deletesecuritydataclassificationrule-12-2-4.md)（exact，风险：destructive）
- `DataArtsStudio.ShowSecurityDataClassificationRule` → [ShowSecurityDataClassificationRule](../04-api/modules/data-security/APIs/showsecuritydataclassificationrule-12-2-3.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityDataClassificationRules` → [ListSecurityDataClassificationRules](../04-api/modules/data-security/APIs/listsecuritydataclassificationrules-12-2-1.md)（exact，风险：read）
- `DataArtsStudio.CreateSecurityDataClassificationRuleGroup` → [CreateSecurityDataClassificationRuleGroup](../04-api/modules/data-security/APIs/createsecuritydataclassificationrulegroup-12-3-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecurityDataClassificationRuleGroup` → [UpdateSecurityDataClassificationRuleGroup](../04-api/modules/data-security/APIs/updatesecuritydataclassificationrulegroup-12-3-3.md)（exact，风险：write）
- `DataArtsStudio.DeleteSecurityDataClassificationRuleGroup` → [DeleteSecurityDataClassificationRuleGroup](../04-api/modules/data-security/APIs/deletesecuritydataclassificationrulegroup-12-3-5.md)（exact，风险：destructive）
- `DataArtsStudio.ShowSecurityDataClassificationRuleGroup` → [ShowSecurityDataClassificationRuleGroup](../04-api/modules/data-security/APIs/showsecuritydataclassificationrulegroup-12-3-4.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityDataClassificationRuleGroups` → [ListSecurityDataClassificationRuleGroups](../04-api/modules/data-security/APIs/listsecuritydataclassificationrulegroups-12-3-1.md)（exact，风险：read）
- `DataArtsStudio.ImportSecurityBuiltinCategoryGroups` → [ImportSecurityBuiltinCategoryGroups](../04-api/modules/data-security/APIs/importsecuritybuiltincategorygroups-12-10-1.md)（exact，风险：write）
- `DataArtsStudio.CheckSecurityDataClassificationCombineRule` → [CheckSecurityDataClassificationCombineRule](../04-api/modules/data-security/APIs/checksecuritydataclassificationcombinerule-12-2-10.md)（exact，风险：read）
- `DataArtsStudio.UpdateSecurityDataClassificationCombineRule` → [UpdateSecurityDataClassificationCombineRule](../04-api/modules/data-security/APIs/updatesecuritydataclassificationcombinerule-12-2-9.md)（exact，风险：write）
- `DataArtsStudio.CreateSecurityDataClassificationCombineRule` → [CreateSecurityDataClassificationCombineRule](../04-api/modules/data-security/APIs/createsecuritydataclassificationcombinerule-12-2-8.md)（exact，风险：write）
- `DataArtsStudio.AssociateClassificationToEntity` → [AssociateClassificationToEntity](../04-api/modules/data-catalog/APIs/associateclassificationtoentity-10-5-2.md)（exact，风险：write）
- `DataArtsStudio.BatchAssociateClassificationToEntities` → [BatchAssociateClassificationToEntities](../04-api/modules/data-catalog/APIs/batchassociateclassificationtoentities-10-5-1.md)（exact，风险：write）
- `DataArtsStudio.DeleteClassificationFromEntities` → [DeleteClassificationFromEntities](../04-api/modules/data-catalog/APIs/deleteclassificationfromentities-10-5-3.md)（exact，风险：destructive）
