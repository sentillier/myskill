---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "任务实例接口"
operation_id: "BatchStopQualityInstances"
method: "POST"
path: "/v2/{project_id}/quality/instances/batch-stop"
risk_level: "write"
deprecated: false
source_pages: [2973, 2974, 2975]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.6.1 批量停止实例 - BatchStopQualityInstances

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2973 -->

## 功能介绍
              批量停止实例

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/quality/instances/batch-stop

**表 9-107 路径参数**

               参数              是否必选            参数类型                描述

               project_id      是               String              项目ID，获取方法请参见项目ID
                                                                   和账号ID。

## 请求参数

**表 9-108 请求 Header 参数**

               参数              是否必选            参数类型                描述

               workspace       是               String              DataArts Studio工作空间ID，
                                                                   获取方法请参见实例ID和工作空
                                                                   间ID。

               X-Auth-Token    是               String              IAM Token，Token获取请参见
                                                                   认证鉴权。

<!-- PDF page 2974 -->

**表 9-109 请求 Body 参数**
               参数           是否必选         参数类型             描述

               [数组元素]       是            Array of longs   批量停止的作业实例id

## 响应参数
              状态码：200

**表 9-110 响应 Body 参数**
               参数               参数类型             描述

               error_code       String           错误码，如DQC.0000表示请求处理成
                                                 功。

               error_msg        String           错误信息。

               data             Object           返回的数据信息。

              状态码：400

**表 9-111 响应 Body 参数**
               参数               参数类型             描述

               error_code       String           错误码，如DQC.0000表示请求处理成
                                                 功。

               error_msg        String           错误信息。

               data             Object           返回的数据信息。

              状态码：406

**表 9-112 响应 Body 参数**
               参数               参数类型             描述

               error_code       String           错误码，如DQC.0000表示请求处理成
                                                 功。

               error_msg        String           错误信息。

               data             Object           返回的数据信息。

              状态码：500

<!-- PDF page 2975 -->

**表 9-113 响应 Body 参数**

                  参数                            参数类型                 描述

                  error_code                    String               错误码，如DQC.0000表示请求处理成
                                                                     功。

                  error_msg                     String               错误信息。

                  data                          Object               返回的数据信息。

## 请求示例
              停止ID为1317151269261262848、1317151258234322945的实例。
              POST https://{endpoint}/v2/{project_id}/quality/instances/batch-stop

              [ 1317151269261262848, 1317151258234322945 ]

## 响应示例
              状态码：200

              Success 返回的是InstanceVO
              {
                  "error_code" : "DLG.2700",
                  "error_msg" : "Successful."
              }

## 状态码
                  状态码             描述

                  200             Success 返回的是InstanceVO

                  400             BadRequest

                  406             NOT ACCEPTABLE

                  500             INTERNAL SERVER ERROR
