---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "工作空间管理"
operation_id: "FreezeWorkspace"
method: "POST"
path: "/v1/{project_id}/{instance_id}/workspace/{workspace_id}/frozen-workspace"
risk_level: "write"
deprecated: false
source_pages: [732, 733, 734]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.3.4 冻结工作空间 - FreezeWorkspace

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 732 -->

## 功能介绍
              冻结工作空间。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/{instance_id}/workspace/{workspace_id}/frozen-workspace

**表 7-59 路径参数**
               参数                是否必选            参数类型         描述

               project_id        是               String       项目ID，获取方法请参见项目ID
                                                              和账号ID。

               instance_id       是               String       DataArts Studio实例ID，获取
                                                              方法请参见实例ID和工作空间
                                                              ID。

               workspace_id      是               String       工作空间ID ，获取方法请参见
                                                              实例ID和工作空间ID。

<!-- PDF page 733 -->

## 请求参数

**表 7-60 请求 Header 参数**
                  参数                   是否必选                  参数类型              描述

                  X-Auth-Token         是                     String            用户Token，使用Token认证时
                                                                               必选。通过调用IAM服务的“获
                                                                               取用户Token”接口获取响应消
                                                                               息头中X-Subject-Token的值。

## 响应参数
              状态码：200
              Success，冻结工作空间成功。
              状态码：400

**表 7-61 响应 Body 参数**
                  参数                         参数类型                         描述

                  error_msg                  String                       返回的错误信息。

                  error_code                 String                       返回的错误码。

              状态码：500

**表 7-62 响应 Body 参数**
                  参数                         参数类型                         描述

                  error_msg                  String                       返回的错误信息。

                  error_code                 String                       返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",
                  "error_msg" : "The operation failed， detail msg {0}."
              }

<!-- PDF page 734 -->

状态码：500

              Internal Server Error。
              {
                  "error_code" : "DAYU.3531",
                  "error_msg" : "Internal server error: {0}"
              }

## 状态码
                  状态码              描述

                  200              Success，冻结工作空间成功。

                  400              BadRequest。

                  500              Internal Server Error。
