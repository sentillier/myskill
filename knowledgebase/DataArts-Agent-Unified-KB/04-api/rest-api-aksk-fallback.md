# KooCLI / Huawei SDK 缺口场景：AK/SK 自签名 REST API

## 何时切换

仅在以下条件同时满足时使用本路径：

1. `catalog.json` 或 `modules/**/APIs/*.md` 中存在已核验的 REST API 事实；
2. 当前选用的 KooCLI 或 Huawei SDK 没有对应 Operation，或其版本尚未覆盖该接口；
3. 已从事实文件确认 Method、URI、Query、Headers、Body、Endpoint、权限与风险等级。

客户端不支持不等于服务端 REST API 不支持。此时建议转为 API Gateway AK/SK 自签名 REST 请求。若 REST API 事实本身为 unresolved、邀测、区域不支持或已废弃，不得用本指南绕过约束。

## 选择与构造流程

1. 在 `catalog.json` 按 `operation_id` 查找接口事实文件。
2. 从事实文件原样提取 HTTP Method、URI 路径参数、Query 参数、必需 Headers 和 Body；不得根据 KooCLI 参数名猜测 REST 字段。
3. 从 `common/1.4-endpoint.md` 选择目标区域和模块对应的 HTTPS Endpoint。DataArts 数据开发 V2 使用 `https://dayu.{region_id}.myhuaweicloud.com`。
4. 仅从环境变量读取 AK/SK；使用临时 AK/SK 时，同时在签名前加入 `X-Security-Token`。
5. 先构造完整请求，再调用 `sig.Sign(r)`。签名后不得再修改 URI、Query、已签名 Headers 或 Body。
6. 立即发送该请求。重试、翻页、修改过滤条件或发送下一个接口时，重新构造并重新签名。
7. 根据事实文件校验状态码和响应结构；日志与报错必须脱敏，不输出 AK、SK、Token 或完整 `Authorization`。

## 签名与请求的绑定关系

签名由 Method + URI + Query + Headers + Body + Timestamp 六个维度共同决定。实现会规范化 URI、Query 和 Headers，对 Body 做哈希，并把 `X-Sdk-Date` 纳入签名请求。

| 问题 | 答案 |
|------|------|
| 签名基于什么？ | Method + URI + Query + Headers + Body + Timestamp，6 维度共同决定 |
| 能跨接口复用？ | ❌ 不能，不同接口的维度必然不同 |
| 能同接口复用？ | ❌ 不能，`X-Sdk-Date` 每次自动变，且请求签名只有约 15 分钟时效 |
| 能单独拿出来用？ | ❌ 不能，签名与原请求绑定，离开原请求无效 |
| 每次需要重新生成？ | ✅ 是，每个请求独立签名 |

正确用法是在每次发送请求前，对最终请求对象执行 `sig.Sign(r)`。签名计算是纯内存 HMAC 运算，通常为微秒级，不需要缓存签名。

以下变化都必须触发重新签名：

- 更换接口、HTTP Method、Endpoint、路径参数；
- 新增、删除或修改 Query 参数；
- 新增、删除或修改参与签名的 Header，包括 `workspace`、`Content-Type`、`X-Project-Id`、`X-Security-Token`；
- 修改 Body，哪怕只改变空格、编码或 JSON 序列化结果；
- 翻页、重试或超时后再次发送。

## SDK 与 demo

- 签名 SDK：`sdk/ApiGateway-python-sdk-2.0.7/`
- 通用请求 demo：`examples/signed_rest_request.py`
- 运行依赖：Python 3、`requests`
- 凭证变量：`HUAWEICLOUD_SDK_AK`、`HUAWEICLOUD_SDK_SK`
- 临时凭证可选变量：`HUAWEICLOUD_SDK_SECURITY_TOKEN`

不要修改 SDK 的 `CanonicalURI`、`CanonicalQueryString` 或 Header 规范化逻辑，也不要自行拼接 `Authorization`。

## 示例：ListFactoryJobs

接口事实：[6.2.21 查询作业列表 - ListFactoryJobs](modules/data-development-v2/APIs/listfactoryjobs-6-2-21.md)

```bash
export HUAWEICLOUD_SDK_AK='<AK>'
export HUAWEICLOUD_SDK_SK='<SK>'

python3 examples/signed_rest_request.py \
  --method GET \
  --url 'https://dayu.cn-north-4.myhuaweicloud.com/v2/<project_id>/factory/jobs?limit=100&offset=0'
```

该接口事实文件的“请求参数”为“无”，不要凭空添加 `workspace`。对于事实文件明确要求 `workspace` 请求头的其他接口，必须在签名前添加：

```bash
python3 examples/signed_rest_request.py \
  --method GET \
  --url 'https://dayu.cn-north-4.myhuaweicloud.com/<按事实文件填写完整URI>' \
  --header 'workspace:<workspace_id>'
```

多 project 场景若事实文件要求 `X-Project-Id`，同样通过 `--header 'X-Project-Id:<project_id>'` 在签名前加入。

## POST/PUT Body 示例

JSON Body 建议放入文件，避免 shell 转义改变待签名字节：

```bash
python3 examples/signed_rest_request.py \
  --method POST \
  --url 'https://dayu.cn-north-4.myhuaweicloud.com/<按事实文件填写完整URI>' \
  --header 'workspace:<workspace_id>' \
  --header 'Content-Type:application/json;charset=UTF-8' \
  --body-file request.json
```

`--body-file` 按 UTF-8 读取，SDK 内部编码得到的同一组字节会同时用于签名和发送；签名完成后脚本不再修改请求。
