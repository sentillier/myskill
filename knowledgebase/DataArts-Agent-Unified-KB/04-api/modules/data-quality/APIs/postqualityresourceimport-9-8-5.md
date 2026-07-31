---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "导入导出接口"
operation_id: "PostQualityResourceImport"
method: "POST"
path: "/v2/{project_id}/quality/resource/import"
risk_level: "write"
deprecated: false
source_pages: [3009, 3010, 3011]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.8.5 导入资源 - PostQualityResourceImport

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3009 -->

## 功能介绍
              该接口用于数据质量导入操作使用。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/quality/resource/import

**表 9-187 路径参数**

               参数              是否必选            参数类型           描述

               project_id      是               String         项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 9-188 请求 Header 参数**

               参数              是否必选            参数类型           描述

               workspace       是               String         DataArts Studio工作空间ID，
                                                              获取方法请参见实例ID和工作空
                                                              间ID。

               X-Auth-Token    是               String         IAM Token，Token获取请参见
                                                              认证鉴权。

<!-- PDF page 3010 -->

**表 9-189 请求 Body 参数**
               参数             是否必选       参数类型          描述

               resource_id    是          String        资源ID。

               type           是          String        需要导入的资源类型：rule-
                                                       template表示质量规则模板，
                                                       quality-task表示质量作业，
                                                       consistency-task表示对账作
                                                       业。

               strategy       否          String        导入出现同名资源时处理策略：
                                                       SKIP表示忽略、OVERRIDE表示
                                                       覆盖、TERMINATION表示终
                                                       止。

               directories    否          Array of      目录调整变化。
                                         ValueMappin
                                         gVO objects

               topics         否          Array of      告警通知主题调整。
                                         ValueMappin
                                         gVO objects

               connections    否          Array of      连接调整，只针对DLI。
                                         ValueMappin
                                         gVO objects

               queues         否          Array of      队列调整，只针对DLI。
                                         ValueMappin
                                         gVO objects

**表 9-190 ValueMappingVO**
               参数             是否必选       参数类型          描述

               old_value      否          String        映射前数据。

               new_value      否          String        映射后数据。

               mapping_valu   否          String        映射后数据, 可以为空，为空则
               e                                       使用new_value。

## 响应参数
              状态码：204
              Success
              状态码：500

<!-- PDF page 3011 -->

**表 9-191 响应 Body 参数**
               参数                     参数类型          描述

               error_code             String        错误码，如DQC.0000表示请求处理成
                                                    功。

               error_msg              String        错误信息。

## 请求示例
              无

## 响应示例
              无

## 状态码
               状态码          描述

               204          Success

               500          INTERNAL SERVER ERROR
