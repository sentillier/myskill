---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "对账作业接口"
operation_id: "BatchDeleteQualityConsistencyTasks"
method: "POST"
path: "/v2/{project_id}/quality/consistency-tasks/batch-delete"
risk_level: "write"
deprecated: false
source_pages: [2957, 2958, 2959, 2960]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.4.3 批量删除对账作业 - BatchDeleteQualityConsistencyTasks

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2957 -->

## 功能介绍
              批量删除对账作业

<!-- PDF page 2958 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/quality/consistency-tasks/batch-delete

**表 9-83 路径参数**

               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 9-84 请求 Header 参数**

               参数              是否必选            参数类型             描述

               workspace       是               String           DataArts Studio工作空间ID，
                                                                获取方法请参见实例ID和工作空
                                                                间ID。

               X-Auth-Token    是               String           IAM Token，Token获取请参见
                                                                认证鉴权。

**表 9-85 请求 Body 参数**

               参数              是否必选            参数类型             描述

               [数组元素]          是               Array of longs   批量删除的对账作业id

## 响应参数
              状态码：200

<!-- PDF page 2959 -->

**表 9-86 响应 Body 参数**

                  参数                            参数类型                 描述

                  error_code                    String               错误码，如DQC.0000表示请求处理成
                                                                     功。

                  error_msg                     String               错误信息。

              状态码：400

**表 9-87 响应 Body 参数**

                  参数                            参数类型                 描述

                  error_code                    String               错误码，如DQC.0000表示请求处理成
                                                                     功。

                  error_msg                     String               错误信息。

              状态码：500

**表 9-88 响应 Body 参数**

                  参数                            参数类型                 描述

                  error_code                    String               错误码，如DQC.0000表示请求处理成
                                                                     功。

                  error_msg                     String               错误信息。

## 请求示例
              删除ID为1283480044387540993、1279033542491521025的对账作业。
              POST https://{endpoint}/v2/{project_id}/quality/consistency-tasks/batch-delete

              [ 1283480044387540993, 1279033542491521025 ]

## 响应示例
              状态码：200

              Success
              {
                  "error_code" : "DLG.2700",
                  "error_msg" : "Successful."
              }

<!-- PDF page 2960 -->

## 状态码
               状态码          描述

               200          Success

               400          BadRequest

               500          INTERNAL SERVER ERROR
