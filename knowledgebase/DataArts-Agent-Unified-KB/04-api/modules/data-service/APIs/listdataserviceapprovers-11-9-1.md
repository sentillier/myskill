---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "审核人管理接口"
operation_id: "ListDataServiceApprovers"
method: "GET"
path: "/v1/{project_id}/service/authorizeapply/approver"
risk_level: "read"
deprecated: false
source_pages: [3686, 3687, 3688, 3689]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.9.1 获取审批人列表 - ListDataServiceApprovers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3686 -->

## 功能介绍
              获取审批人列表

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/authorizeapply/approver

**表 11-314 路径参数**
               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

**表 11-315 Query 参数**
               参数              是否必选            参数类型            描述

               page            否               Integer         页码

               size            否               Integer         每页记录数

               approver_nam    否               String          审批人名字
               e

<!-- PDF page 3687 -->

## 请求参数

**表 11-316 请求 Header 参数**

               参数              是否必选           参数类型           描述

               X-Auth-Token    是              String         用户Token，使用Token认证时
                                                             必选。通过调用IAM服务的“获
                                                             取用户Token”接口获取响应消
                                                             息头中X-Subject-Token的值。

               workspace       是              String         工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

               Dlm-Type        否              String         数据服务的版本类型，指定
                                                             SHARED共享版或EXCLUSIVE专
                                                             享版。

               Content-Type    是              String         消息体的类型（格式），有
                                                             Body体的情况下必选，没有
                                                             Body体无需填写。如果请求消
                                                             息体中含有中文字符，则需要通
                                                             过charset=utf8指定中文字符
                                                             集，例如取值为：application/
                                                             json;charset=utf8。

## 响应参数
              状态码：200

**表 11-317 响应 Body 参数**

               参数                  参数类型                描述

               total_records       String              总记录数

               size                Integer             单页记录数

               total_pages         Integer             总页数

               approvers           Array of            审批人列表信息
                                   approvers objects

**表 11-318 approvers**

               参数                  参数类型                描述

               id                  String              审核人ID

               email               String              邮箱

               department          String              部门

<!-- PDF page 3688 -->

参数                       参数类型                     描述

                  description              String                   描述信息

                  character                String                   角色

                  approver_name            String                   审核人名字

                  user_id                  String                   用户ID

                  user_name                String                   用户名

                  phone_number             String                   电话号码

                  create_by                String                   创建人

                  create_time              Integer                  创建时间

                  app_name                 String                   app_name

                  topic_urn                String                   topic_urn

                  template_id              String                   template_id

                  project_id               String                   项目ID

                  approver_type            Integer                  审核人类型

              状态码：400

**表 11-319 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码。

                  error_msg                String                   错误描述。

## 请求示例
              查询审批人列表
              /v1/0833a5737480d53b2f25c010dc1a7b88/service/authorizeapply/approver?page=1&size=10

              {
                  "total_records" : 2,
                  "size" : 2,
                  "total_pages" : 1,
                  "approvers" : [ {
                    "id" : "49517",
                    "approver_name" : "pub_ei_dayu",
                    "userId" : "08840179ee00d20a1f14c010a9c87b58",
                    "user_name" : "pub_ei_dayu",
                    "email" : null,
                    "phone_number" : null,
                    "create_by" : "08840179ee00d20a1f14c010a9c87b58",
                    "create_time" : 1732589446000,
                    "app_name" : "dlg_dlm",

<!-- PDF page 3689 -->

"topic_urn" : null,
                    "templateId" : null,
                    "project_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-27edbfb4c0c04f9d8381e0f915e1df57",
                    "department" : null,
                    "description" : null,
                    "character" : null,
                    "approver_type" : 0
                  }, {
                    "id" : "51278",
                    "approver_name" : "ei_dayu_y00321344_01",
                    "userId" : "0833a573fe80d5401f6dc010a775569a",
                    "user_name" : "ei_dayu_y00321344_01",
                    "email" : null,
                    "phone_number" : null,
                    "create_by" : "0833a573fe80d5401f6dc010a775569a",
                    "create_time" : 1752051809000,
                    "app_name" : "dlg_dlm",
                    "topic_urn" : null,
                    "template_id" : null,
                    "project_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-27edbfb4c0c04f9d8381e0f915e1df57",
                    "department" : null,
                    "description" : null,
                    "character" : null,
                    "approver_type" : 0
                  }]
              }

## 响应示例
              无

## 状态码
                  状态码           描述

                  200           Success。

                  400           BadRequest。
