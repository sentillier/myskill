---
capability_id: legacy-dgc.3-script-脚本管理-6-个
domain: legacy-dgc
relation: composite
evidence_type: source_document
---

# 3 Script 脚本管理（6 个）

原文位置：`10.3 Script 脚本管理（6 个）`。本卡片用于能力选择；接口参数以 `04-api/` 中事实文件为准。

## Operation 映射

- `DataArtsStudio.ListScripts` → [ListScripts](../04-api/modules/data-development-v1/APIs/listscripts-5-1-4.md)（exact，风险：read）
- `DataArtsStudio.ShowScript` → [ShowScript](../04-api/modules/data-development-v1/APIs/showscript-5-1-3.md)（exact，风险：read）
- `DataArtsStudio.CreateScript` → [CreateScript](../04-api/modules/data-development-v1/APIs/createscript-5-1-1.md)（exact，风险：write）
- `DataArtsStudio.UpdateScript` → [UpdateScript](../04-api/modules/data-development-v1/APIs/updatescript-5-1-2.md)（exact，风险：write）
- `DataArtsStudio.DeleteScript` → [DeleteScript](../04-api/modules/data-development-v1/APIs/deletescript-5-1-6.md)（exact，风险：destructive）
- `DataArtsStudio.ExecuteScript` → [ExecuteScript](../04-api/modules/data-development-v1/APIs/executescript-5-1-7.md)（exact，风险：execute）
- `DataArtsStudio.CancelScript` → [CancelScript](../04-api/modules/data-development-v1/APIs/cancelscript-5-1-8.md)（exact，风险：destructive）
- `DataArtsStudio.ListScriptResults` → [ListScriptResults](../04-api/modules/data-development-v1/APIs/listscriptresults-5-1-5.md)（exact，风险：read）
