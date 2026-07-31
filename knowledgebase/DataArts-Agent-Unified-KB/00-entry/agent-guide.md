# Agent 读取指南

1. 根据用户意图读取 `intent-routing.json`。
2. 加载一个能力卡，确认业务语义与候选 Operation。
3. 多步任务读取相应 workflow。
4. 通过 operation-map 定位 API 文件。
5. 执行前检查风险、版本、项目、区域和 workspace 上下文。
6. 根据返回结果继续规划；不得对 unresolved 映射盲调。
