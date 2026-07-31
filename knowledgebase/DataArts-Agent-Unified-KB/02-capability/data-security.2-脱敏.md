---
capability_id: data-security.2-脱敏
domain: data-security
relation: composite
evidence_type: source_document
---

# 2 脱敏

原文位置：`5.2 脱敏`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.CreateSecurityDynamicMaskingPolicy` → [CreateSecurityDynamicMaskingPolicy](../04-api/modules/data-security/APIs/createsecuritydynamicmaskingpolicy-12-14-2.md)（exact，风险：write）
- `DataArtsStudio.UpdateSecurityDynamicMaskingPolicy` → [UpdateSecurityDynamicMaskingPolicy](../04-api/modules/data-security/APIs/updatesecuritydynamicmaskingpolicy-12-14-4.md)（exact，风险：write）
- `DataArtsStudio.DeleteSecurityDynamicMaskingPolicies` → **待核验**（当前 API 事实层未找到可靠对应）
- `DataArtsStudio.ShowSecurityDynamicMaskingPolicy` → [ShowSecurityDynamicMaskingPolicy](../04-api/modules/data-security/APIs/showsecuritydynamicmaskingpolicy-12-14-3.md)（exact，风险：read）
- `DataArtsStudio.ListSecurityDynamicMaskingPolicies` → [ListSecurityDynamicMaskingPolicies](../04-api/modules/data-security/APIs/listsecuritydynamicmaskingpolicies-12-14-1.md)（exact，风险：read）
- `DataArtsStudio.ShowSecurityNoMaskingTableResult` → [ShowSecurityNoMaskingTableResult](../04-api/modules/data-security/APIs/showsecuritynomaskingtableresult-12-11-5.md)（exact，风险：read）
