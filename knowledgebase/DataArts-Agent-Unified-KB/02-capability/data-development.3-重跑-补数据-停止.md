---
capability_id: data-development.3-重跑-补数据-停止
domain: data-development
relation: composite
evidence_type: source_document
---

# 3 重跑 / 补数据 / 停止

原文位置：`2.3 重跑 / 补数据 / 停止`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.RetryFactoryJobInstance` → [RetryFactoryJobInstance](../04-api/modules/data-development-v2/APIs/retryfactoryjobinstance-6-2-16.md)（exact，风险：execute）
- `DataArtsStudio.CreateFactorySupplementDataInstance` → [CreateFactorySupplementDataInstance](../04-api/modules/data-development-v2/APIs/createfactorysupplementdatainstance-6-2-1.md)（exact，风险：write）
- `DataArtsStudio.ShowFactorySupplementData` → [ShowFactorySupplementData](../04-api/modules/data-development-v2/APIs/showfactorysupplementdata-6-2-2.md)（exact，风险：read）
- `DataArtsStudio.StopFactorySupplementDataInstance` → [StopFactorySupplementDataInstance](../04-api/modules/data-development-v2/APIs/stopfactorysupplementdatainstance-6-2-3.md)（exact，风险：execute）
- `DataArtsStudio.ExecuteTaskAction` → [ExecuteTaskAction](../04-api/modules/data-catalog/APIs/executetaskaction-10-9-6.md)（exact，风险：execute）
