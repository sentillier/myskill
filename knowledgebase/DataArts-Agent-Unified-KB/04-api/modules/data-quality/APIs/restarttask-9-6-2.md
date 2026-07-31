---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "任务实例接口"
operation_id: "ReStartTask"
method: "POST"
path: "/v2/{project_id}/quality/instances/restart"
risk_level: "write"
deprecated: false
source_pages: [2975, 2976, 2977, 2978]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.6.2 重跑质量作业和对账作业 - ReStartTask

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2975 -->

## 功能介绍
              该接口用于重跑数据质量的质量作业和对账作业。

## 调用方法
              请参见如何调用API。

<!-- PDF page 2976 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/quality/instances/restart

**表 9-114 路径参数**

               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 9-115 请求 Header 参数**

               参数              是否必选             参数类型            描述

               workspace       是                String          DataArts Studio工作空间ID，
                                                                获取方法请参见实例ID和工作空
                                                                间ID。

               X-Auth-Token    是                String          IAM Token，Token获取请参见
                                                                认证鉴权。

**表 9-116 请求 Body 参数**

               参数              是否必选             参数类型            描述

               rule_type       否                Integer         作业类型, 1:质量作业，2:对账
                                                                作业。

               rule_id         否                String          作业ID，可以通过获取质量作业
                                                                列表或者过获取对账作业列表获
                                                                取作业ID。

## 响应参数
              状态码：200

<!-- PDF page 2977 -->

**表 9-117 响应 Body 参数**

                  参数                       参数类型                       描述

                  instance_id              String                     实例ID，可以通过获取质量作业列表获
                                                                      取作业实例ID。

              状态码：400

**表 9-118 响应 Body 参数**

                  参数                       参数类型                       描述

                  error_code               String                     错误码，如DQC.0000表示请求处理成
                                                                      功。

                  error_msg                String                     错误信息。

              状态码：500

**表 9-119 响应 Body 参数**

                  参数                       参数类型                       描述

                  error_code               String                     错误码，如DQC.0000表示请求处理成
                                                                      功。

                  error_msg                String                     错误信息。

## 请求示例
              重跑质量作业。
              POST https://{endpoint}/v2/{project_id}/quality/instances/restart

              {
                  "rule_type" : 1,
                  "rule_id" : "1440764172232392705"
              }

## 响应示例
              无

## 状态码
                  状态码            描述

                  200            Success

<!-- PDF page 2978 -->

状态码          描述

               400          BadRequest

               500          INTERNAL SERVER ERROR
