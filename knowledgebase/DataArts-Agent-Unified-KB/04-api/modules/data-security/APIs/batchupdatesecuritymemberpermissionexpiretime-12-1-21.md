---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "BatchUpdateSecurityMemberPermissionExpireTime"
method: "PUT"
path: "/v1/{project_id}/security/permission-governance/batch-update-expire-time"
risk_level: "write"
deprecated: false
source_pages: [3825, 3826, 3827]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.21 批量变更权限有效期 - BatchUpdateSecurityMemberPermissionExpireTime

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3825 -->

## 功能介绍
              批量变更权限有效期

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v1/{project_id}/security/permission-governance/batch-update-expire-time

**表 12-105 路径参数**
               参数              是否必选           参数类型            描述

               project_id      是              String          项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 12-106 请求 Header 参数**
               参数              是否必选           参数类型            描述

               workspace       是              String          工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Auth-Token    是              String          IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）使用Token认证时必选。

<!-- PDF page 3826 -->

**表 12-107 请求 Body 参数**

                  参数                 是否必选                参数类型               描述

                  ids                否                   Array of           权限id列表。获取方法请参见查
                                                         strings            询我的权限。

                  expire_time        否                   Long               到期时间

## 响应参数
              状态码：200

**表 12-108 响应 Body 参数**

                  参数                      参数类型                      描述

                  results                 Array of results          更新有效期结果响应
                                          objects

**表 12-109 results**

                  参数                      参数类型                      描述

                  id                      String                    权限id

                  message                 String                    更新有效期结果信息

                  status                  Long                      更新结果状态。1成功 0失败

              状态码：400

**表 12-110 响应 Body 参数**

                  参数                      参数类型                      描述

                  error_code              String                    错误码。

                  error_msg               String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-governance/my-permissions?
              datasource_type=HIVE&offset=0&limit=10

              {
                  "ids" : [ "2de2408f26c548749c626d98198c72b5", "4b207b31601344839a9c95e04897b070" ],
                  "expire_time" : 1746171604873
              }

<!-- PDF page 3827 -->

## 响应示例
              状态码：200
              ok
              {
                  "results" : [ {
                    "id" : "d8663da89c9a43efae8b6a8fa7a3892e",
                    "message" : null,
                    "status" : 1
                  }]
              }

## 状态码
                  状态码            描述

                  200            ok

                  400            Bad Request
