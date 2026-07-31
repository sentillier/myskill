---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "主题管理接口"
operation_id: "ShowDesignSubject"
method: "GET"
path: "/v2/{project_id}/design/subjects/{id}"
risk_level: "read"
deprecated: false
source_pages: [1349, 1350, 1351, 1352]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.9.5 查找主题详情 - ShowDesignSubject

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1349 -->

## 功能介绍
              查找主题详情

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/subjects/{id}

**表 8-519 路径参数**

               参数              是否必选             参数类型      描述

               project_id      是                String    项目ID，获取方法请参见项目ID
                                                          和账号ID。

               id              是                String    实体ID，ID字符串。

<!-- PDF page 1350 -->

**表 8-520 Query 参数**

               参数              是否必选         参数类型           描述

               latest          否            Boolean        是否查询最新的。

               with_relation   否            Boolean        概念模型是否带关系

## 请求参数
              无

## 响应参数
              状态码：200

**表 8-521 响应 Body 参数**

               参数                  参数类型               描述

               data                Object             返回的数据信息。

              状态码：400

**表 8-522 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：401

**表 8-523 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：403

<!-- PDF page 1351 -->

**表 8-524 响应 Body 参数**

                  参数                     参数类型                     描述

                  error_code             String                   错误码，如DS.6000，请求处理失败。

                  error_msg              String                   错误信息。

                  data                   Object                   返回的数据信息。

              状态码：404

**表 8-525 响应 Body 参数**

                  参数                     参数类型                     描述

                  error_code             String                   错误码，如DS.6000，请求处理失败。

                  error_msg              String                   错误信息。

                  data                   Object                   返回的数据信息。

## 请求示例
              查看主题id为1367232768567803904的主题详情。
              GET https://{endpoint}/v2/{project_id}/design/subjects/1367232768567803904

## 响应示例
              状态码：200
              Success，返回data数据是CatalogVO详情
              {
               "data" : {
                "value" : {
                 "name_ch" : "测试模型",
                 "name_en" : "BO000005",
                 "description" : "无",
                 "qualified_name" : "wgtest.wgtest_sync.BO000005@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-eeb055e69c624311b6b9cfee89a4ec70",
                 "guid" : null,
                 "code" : null,
                 "status" : "DRAFT",
                 "new_biz" : null,
                 "alias" : "",
                 "data_owner" : "test_user",
                 "data_owner_list" : "[\"ei_dayu_01_01\"]",
                 "data_department" : null,
                 "path" : "wgtest/wgtest同步/测试概念模型",
                 "level" : 3,
                 "ordinal" : 3,
                 "owner" : "test_user",
                 "parent_id" : "1323295154400018432",
                 "swap_order_id" : null,
                 "id" : "1367232768567803904",
                 "qualified_id" : null,

<!-- PDF page 1352 -->

"from_public" : false,
                          "create_by" : "test_user",
                          "update_by" : "test_user",
                          "create_time" : "2025-04-30T20:14:54+08:00",
                          "update_time" : "2025-05-06T19:45:49+08:00",
                          "self_defined_fields" : null,
                          "children_num" : null,
                          "children" : null,
                          "relations" : null
                      }
                  }
              }

              状态码：400

              BadRequest
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user request is illegal."
              }

              状态码：401

              Unauthorized
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "User authentication failed."
              }

              状态码：403

              Forbidden
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

              状态码：404

              Not Found
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The User Request API does not exist."
              }

## 状态码
                  状态码                 描述

                  200                 Success，返回data数据是CatalogVO详情

                  400                 BadRequest

                  401                 Unauthorized

                  403                 Forbidden

                  404                 Not Found
