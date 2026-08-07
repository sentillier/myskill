# KooCLI 使用说明

> KooCLI（`hcloud`）是华为云命令行工具，本 Skill 的主执行通道。本文档整理配证、查询 profile、获取 region 等常用操作。

## 1. 安装

详见华为云官方文档。安装后验证：

```bash
hcloud --version
```

本 Skill 要求 7.2.12+。

### 1.1 ⚠️ 首要配置：开启中文区满血能力（必做）

本 Skill 在每次非 plan 执行开始时直接设置 `--cli-lang=cn`，否则 KooCLI 处于残缺状态，大量关键 Operation 不可用：

```bash
hcloud configure set --cli-lang=cn
```

**为什么必做**：`--cli-lang=cn` 直接改变 KooCLI 暴露的可用操作清单。实测对比（KooCLI 7.2.12）：

| 配置 | DataArtsStudio 操作数 | DGC 操作数 | 影响 |
|---|---|---|---|
| 未设 `--cli-lang=cn`（默认） | 330 | 6（仅 Connection） | DataArts 缺 56 个 Operation，DGC 的 Job/Script/Resource 全部不可用 |
| 已设 `--cli-lang=cn` | 386 | 31（Job/Script/Resource 全量） | 满血版，本 Skill 依赖的只读 Operation 全部可用 |

本 Skill 的接口研究矩阵、API 调用骨架均以 `--cli-lang=cn` 满血版为基准。未设置时调用会报 `不支持的operation`，导致巡检直接失败。

> 注意：`--cli-lang=cn` 是全局配置，与 profile 无关，且设置命令幂等。本 Skill 不读取旧值，也不在设置后调用 `hcloud configure show` 检查语言，以避免额外耗时。`--plan` 模式不执行该配置。

## 2. 配置凭证（profile 方式）

> 前置：已完成 §1.1 `hcloud configure set --cli-lang=cn`，否则后续调用的 Operation 清单不完整。

### 2.1 创建 AKSK profile

```bash
hcloud configure set \
  --cli-profile=myprofile \
  --cli-mode=AKSK \
  --cli-region=cn-east-3 \
  --cli-access-key=你的AK \
  --cli-secret-key=你的SK
```

- `--cli-profile`：profile 名称，自定义，后续用 `--profile myprofile` 引用。
- `--cli-mode=AKSK`：用 AK/SK 认证（也可用 `Token` 等其他模式）。
- `--cli-region`：默认区域 ID，配好后该 profile 的命令自动带此 region。
- `--cli-access-key` / `--cli-secret-key`：AK/SK，配好后存储在本地配置，不再出现在命令行。

### 2.2 查看已配置的 profile

```bash
hcloud configure list
```

列出当前所有已认证的 profile 名称与基本信息。用于确认 profile 是否配好、叫什么名字。

### 2.3 查看指定 profile 详情

```bash
hcloud configure show --cli-profile=myprofile --cli-output=json
```

以 JSON 输出 profile 的完整配置，包含 `access-key`、`secret-key`、`security-token`、`region` 等字段。本 Skill 的 G1（profile 凭证加载）即解析此输出。

## 3. 获取 Region ID

Region ID 可从两个途径获取：

### 3.1 从 profile 获取

```bash
hcloud configure show --cli-profile=myprofile --cli-output=json
```

返回 JSON 中的 `region` 字段即为该 profile 的默认区域。

### 3.2 常见 Region ID

| 区域 | Region ID |
|---|---|
| 华北-北京一 | cn-north-1 |
| 华北-北京四 | cn-north-4 |
| 华东-上海一 | cn-east-3 |
| 华南-广州 | cn-south-1 |
| 西南-贵阳一 | cn-southwest-2 |

完整列表以华为云官方为准。

## 4. 获取 Project ID

Project ID 与 region 绑定。配好 profile 后，可用 IAM 查询：

```bash
hcloud IAM KeystoneListAuthDomains --cli-profile=myprofile --cli-region=cn-east-3 --cli-output=json
```

或在华为云控制台「我的凭证」页面查看。

## 5. 调用云服务

### 5.1 基本调用

```bash
hcloud <Service> <Operation> --cli-profile=myprofile --cli-output=json
```

- `--cli-output=json`：JSON 输出，本 Skill 固定使用。
- `--cli-region=<region>`：覆盖 profile 默认 region（可选）。
- 不带 `--cli-profile` 时走默认 profile 或环境变量凭证。

### 5.2 查看 Operation 帮助

```bash
hcloud <Service> <Operation> --help
```

用于复核参数名、类型、是否必填。本 Skill 的接口研究矩阵在实现前须对每个 Operation 执行此命令。

### 5.3 本 Skill 用到的 Operation

```bash
# DataArts 任务总览
hcloud DataArtsStudio ListFactoryTaskOverview --workspace=<id> --query_days=today --cli-profile=myprofile --cli-output=json

# DataArts 作业实例查询
hcloud DataArtsStudio ListFactoryJobInstancesByName --workspace=<id> --job_name=<name> --status=fail --min_plan_time=<ms> --max_plan_time=<ms> --limit=1000 --cli-profile=myprofile --cli-output=json
```

## 6. 环境变量方式（无需 profile）

若不想配置 profile，也可设置环境变量：

```bash
# macOS / Linux
export HUAWEICLOUD_SDK_AK=你的AK
export HUAWEICLOUD_SDK_SK=你的SK
# 临时凭证时额外设置：
export HUAWEICLOUD_SDK_SECURITY_TOKEN=你的Token
```

```cmd
:: Windows CMD
set HUAWEICLOUD_SDK_AK=你的AK
set HUAWEICLOUD_SDK_SK=你的SK
set HUAWEICLOUD_SDK_SECURITY_TOKEN=你的Token
```

```powershell
# Windows PowerShell
$env:HUAWEICLOUD_SDK_AK = "你的AK"
$env:HUAWEICLOUD_SDK_SK = "你的SK"
$env:HUAWEICLOUD_SDK_SECURITY_TOKEN = "你的Token"
```

本 Skill 兼容 5 对变量名（见 [凭证配置](credential-configuration.md)），第一对完整者胜出。环境变量与 profile 二选一即可；若同时存在，`--profile` 指定时 profile 优先。

## 7. 常见问题

| 问题 | 排查 |
|---|---|
| `hcloud: command not found` | KooCLI 未安装或未加入 PATH。 |
| `不支持的operation` / `Operation ... is not supported` | 直接重新执行 `hcloud configure set --cli-lang=cn` 后重试，不先读取或检查当前语言。此项缺失会使 DataArts/DGC 大量 Operation 不可用（见 §1.1）。 |
| `exit 1` + `profile not found` | profile 名拼错或未配置，用 `hcloud configure list` 确认。 |
| 403 / Unauthorized | AK/SK 无效或 IAM 权限不足，确认 profile 的 AK/SK 与目标服务只读权限。 |
| region 不存在 | Region ID 拼错，见 §3 常见 Region ID。 |

## 8. 禁止业务 API 预检

凭证检测通过后默认 `hcloud` 可用，直接执行 Skill 所需的真实业务接口。禁止调用 `DataArtsStudio.ListWorkspaces` 或其他云业务接口检查 hcloud 安装、可用性、凭证、网络、权限或连通性；实际业务调用失败时按 coverage/incomplete 机制处理。
