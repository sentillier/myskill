---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "运维管理接口"
operation_id: "UpdateQualityInstanceRecord"
method: "PUT"
path: "/v2/{project_id}/quality/instances/{instance_id}"
risk_level: "write"
deprecated: false
source_pages: [2970, 2971, 2972]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.5.3 数据质量运维管理操作处理&记录 - UpdateQualityInstanceRecord

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2970 -->

## 功能介绍
              该接口用于数据质量监控实例的问题处理，在控制台上可通过“更多>处理&记录”进
              入问题处理界面。

<!-- PDF page 2971 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/quality/instances/{instance_id}

**表 9-102 路径参数**

               参数              是否必选             参数类型             描述

               project_id      是                String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               instance_id     是                String           实例ID，获取方法请参见实例ID
                                                                 和工作空间ID。

## 请求参数

**表 9-103 请求 Header 参数**

               参数              是否必选             参数类型             描述

               workspace       是                String           DataArts Studio工作空间ID，
                                                                 获取方法请参见实例ID和工作空
                                                                 间ID。

               X-Auth-Token    是                String           IAM Token，Token获取请参见
                                                                 认证鉴权。

**表 9-104 请求 Body 参数**

               参数              是否必选             参数类型             描述

               detail          否                String           仅填写处理意见或者关闭问题时
                                                                 使用该字段，填写为相关意见或
                                                                 关闭说明。

               operator        否                String           仅问题移交他人时使用该字段，
                                                                 选择移交负责人。

<!-- PDF page 2972 -->

参数              是否必选            参数类型           描述

               open            否               Boolean        选择问题处理方式。false表示
                                                              关闭问题。 true表示问题处理
                                                              意见或移交他人。

               cancel_run      否               Boolean        是否取消该任务，取消则立即停
                                                              止运行该任务。false表示取消
                                                              运行该任务，true表示不取消该
                                                              任务。

## 响应参数
              状态码：200

**表 9-105 响应 Body 参数**
               参数                     参数类型               描述

               data                   String             返回信息。

              状态码：500

**表 9-106 响应 Body 参数**
               参数                     参数类型               描述

               error_code             String             错误码，如DQC.0000表示请求处理成
                                                         功。

               error_msg              String             错误信息。

## 请求示例
              无

## 响应示例
              无

## 状态码
               状态码          描述

               200          Success

               500          INTERNAL SERVER ERROR
