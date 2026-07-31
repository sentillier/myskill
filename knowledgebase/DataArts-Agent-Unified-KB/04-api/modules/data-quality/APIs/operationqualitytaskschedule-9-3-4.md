---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "质量作业接口"
operation_id: "OperationQualityTaskSchedule"
method: "POST"
path: "/v2/{project_id}/quality/quality-tasks/action"
risk_level: "write"
deprecated: false
source_pages: [2940, 2941, 2942]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.3.4 操作质量作业调度 - OperationQualityTaskSchedule

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2940 -->

## 功能介绍
              该接口用于数据质量的质量作业操作，可通过该接口开启质量作业调度或者停止调
              度。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/quality/quality-tasks/action

<!-- PDF page 2941 -->

**表 9-58 路径参数**
               参数             是否必选         参数类型          描述

               project_id     是            String        项目ID，获取方法请参见项目ID
                                                         和账号ID。

## 请求参数

**表 9-59 请求 Header 参数**
               参数             是否必选         参数类型          描述

               workspace      是            String        DataArts Studio工作空间ID，
                                                         获取方法请参见实例ID和工作空
                                                         间ID。

               X-Auth-Token   是            String        IAM Token，Token获取请参见
                                                         认证鉴权。

**表 9-60 请求 Body 参数**
               参数             是否必选         参数类型          描述

               action         否            String        操作动作，start：开启调度，
                                                         stop：停止调度。

               rule_id        否            String        质量作业ID，可以通过获取质量
                                                         作业列表获取质量作业ID。

## 响应参数
              状态码：200

**表 9-61 响应 Body 参数**
               参数                 参数类型              描述

               message            String            请求返回的提示信息

              状态码：400

<!-- PDF page 2942 -->

**表 9-62 响应 Body 参数**

                  参数                       参数类型                       描述

                  error_code               String                     错误码，如DQC.0000表示请求处理成
                                                                      功。

                  error_msg                String                     错误信息。

              状态码：500

**表 9-63 响应 Body 参数**

                  参数                       参数类型                       描述

                  error_code               String                     错误码，如DQC.0000表示请求处理成
                                                                      功。

                  error_msg                String                     错误信息。

## 请求示例
              开启调度。
              POST https://{endpoint}/v2/{project_id}/quality/quality-tasks/action

              {
                  "action" : "start",
                  "rule_id" : 1200372516590559232
              }

## 响应示例
              无

## 状态码
                  状态码            描述

                  200            Success

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
