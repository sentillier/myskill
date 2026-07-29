# 凭证配置

## 5 对环境变量名（优先级从高到低）

1. `HUAWEICLOUD_SDK_AK` / `HUAWEICLOUD_SDK_SK`
2. `HW_ACCESS_KEY` / `HW_SECRET_KEY`
3. `HUAWEI_CLOUD_AK` / `HUAWEI_CLOUD_SK`
4. `HWC_AK` / `HWC_SK`
5. `HUAWEI_AK` / `HUAWEI_SK`

第一对完整者胜出。

## Security Token（临时凭证）

支持 4 个别名：`HUAWEICLOUD_SDK_SECURITY_TOKEN` / `HW_SECURITY_TOKEN` / `HUAWEI_CLOUD_SECURITY_TOKEN` / `HWC_SECURITY_TOKEN`。

## 安全要求

- AK/SK 仅从环境读取，不进 argv、配置 JSON、日志、报告。
- KooCLI 子进程通过环境变量传递凭证，不在命令行暴露。
- 错误信息经 `redact()` 脱敏，凭证值替换为 `****`。
- TLS 校验默认开启。
