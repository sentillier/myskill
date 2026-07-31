---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "导入导出接口"
operation_id: "PostQualityResourceUpload"
method: "POST"
path: "/v2/{project_id}/quality/resource/upload"
risk_level: "write"
deprecated: false
source_pages: [3006, 3007, 3008, 3009]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.8.4 上传导入的文件接口 - PostQualityResourceUpload

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3006 -->

## 功能介绍
              该接口用于数据质量导入文件使用。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/quality/resource/upload

<!-- PDF page 3007 -->

**表 9-180 路径参数**

               参数               是否必选             参数类型          描述

               project_id       是                String        项目ID，获取方法请参见项目ID
                                                               和账号ID。

## 请求参数

**表 9-181 请求 Header 参数**

               参数               是否必选             参数类型          描述

               workspace        是                String        DataArts Studio工作空间ID，
                                                               获取方法请参见实例ID和工作空
                                                               间ID。

               X-Auth-Token     是                String        IAM Token，Token获取请参见
                                                               认证鉴权。

**表 9-182 FormData 参数**

               参数               是否必选             参数类型          描述

               type             是                String        需要上传的资源type (rule-
                                                               template、quality-task、
                                                               consistency-task)。

               file             是                File          上传的资源文件。

## 响应参数
              状态码：200

**表 9-183 响应 Body 参数**

               参数                   参数类型                  描述

               resource_id          String                资源ID。

               topics               Array of strings      smn主题。

               matched_topics       Array of              匹配到的主题信息。
                                    MatchedTopicMs
                                    g objects

               directories          Array of strings      数据质量目录信息。

               queues               Array of strings      队列名称。

<!-- PDF page 3008 -->

参数                      参数类型       描述

               connections             Array of   数据连接信息。
                                       NameType
                                       objects

**表 9-184 MatchedTopicMsg**

               参数                      参数类型       描述

               id                      String     主题ID。

               name                    String     主题名称。

**表 9-185 NameType**

               参数                      参数类型       描述

               name                    String     名称。

               type                    String     类型。

              状态码：500

**表 9-186 响应 Body 参数**

               参数                      参数类型       描述

               error_code              String     错误码，如DQC.0000表示请求处理成
                                                  功。

               error_msg               String     错误信息。

## 请求示例
              无

## 响应示例
              无

## 状态码
               状态码           描述

               200           Success

<!-- PDF page 3009 -->

状态码          描述

               500          INTERNAL SERVER ERROR
