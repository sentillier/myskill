"""基础设施层：与华为云业务无关的通用能力。

模块：
- credentials: 环境变量凭证加载 + 脱敏（A1, A2）
- koocli: KooCLI 子进程执行 + 环境注入（A3, A4）
- fields: 安全字段读取（A13）
- fallback: 三通道 fallback 编排（A12）
- config: 配置加载与校验（E1, E2）

签名 REST 通道（A6-A11）与分页（G4）、并发（G5-G7）为后续扩展，本框架暂不实现。
"""
