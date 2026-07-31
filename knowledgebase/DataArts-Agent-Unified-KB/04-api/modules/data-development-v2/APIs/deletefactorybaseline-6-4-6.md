---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "基线运维"
operation_id: "DeleteFactoryBaseline"
method: "DELETE"
path: "/v2/{project_id}/factory/aiops/{instance_id}/baseline/{baseline_id}"
risk_level: "write"
deprecated: false
source_pages: [657, 658]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.4.6 删除基线任务 - DeleteFactoryBaseline

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 657 -->

## 功能介绍
              删除基线任务。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              DELETE /v2/{project_id}/factory/aiops/{instance_id}/baseline/{baseline_id}

**表 6-157 路径参数**

               参数              是否必选             参数类型             描述

               project_id      是                String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               instance_id     是                String           DataArts Studio实例ID，获取
                                                                 方法请参见实例ID和工作空间
                                                                 ID。

               baseline_id     是                String           基线任务ID，可通过查询基线任
                                                                 务列表接口获取。

## 请求参数

**表 6-158 请求 Header 参数**

               参数              是否必选             参数类型             描述

               X-Auth-Token    否                String           IAM Token，通过调用IAM服务
                                                                 获取用户Token接口获取（响应
                                                                 消息头中X-Subject-Token的
                                                                 值），使用Token认证时必选，
                                                                 最小长度：0，最大长度：
                                                                 4096。

<!-- PDF page 658 -->

参数                    是否必选                  参数类型                  描述

                  X-Project-Id          否                     String                project_id，项目编号。获取方
                                                                                    法请参见项目ID和账号ID，
                                                                                    多project场景采用AK/SK认证的
                                                                                    接口请求，则该字段必选。

                  workspace             是                     String                工作空间ID，获取方法请参见实
                                                                                    例ID和工作空间ID。

## 响应参数
              状态码：200

              调用成功的响应体。

              状态码：400

**表 6-159 响应 Body 参数**

                  参数                         参数类型                        描述

                  error_code                 String                      错误码。

                  error_msg                  String                      错误描述。

## 请求示例
              删除基线任务。
              DELETE /v2/62099355b894428e8916573ae635f1f9/factory/aiops/65212faf-91e2-4914-a116-be71b1aaf49e/
              baseline/1241325900378950667

## 响应示例
              状态码：400

              调用失败的返回体。
              {
                  "error_msg" : "The value of parameter [baseline_id] does not exist, please check again its value.",
                  "error_code" : "DLF.21203"
              }

## 状态码
                  状态码             描述

                  200             调用成功的响应体。

                  400             调用失败的返回体。
