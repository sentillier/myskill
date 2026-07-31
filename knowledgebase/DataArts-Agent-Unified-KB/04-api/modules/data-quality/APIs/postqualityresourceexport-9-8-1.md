---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "导入导出接口"
operation_id: "PostQualityResourceExport"
method: "POST"
path: "/v2/{project_id}/quality/resource/export"
risk_level: "write"
deprecated: false
source_pages: [2999, 3000, 3001, 3002]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.8.1 导出资源 - PostQualityResourceExport

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2999 -->

## 功能介绍
              该接口用于数据质量导出操作，可通过该接口导出质量作业或者对账作业等属于数据
              质量服务的资源数据。

<!-- PDF page 3000 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/quality/resource/export

**表 9-166 路径参数**

               参数              是否必选            参数类型           描述

               project_id      是               String         项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 9-167 请求 Header 参数**

               参数              是否必选            参数类型           描述

               workspace       是               String         DataArts Studio工作空间ID，
                                                              获取方法请参见实例ID和工作空
                                                              间ID。

               X-Auth-Token    是               String         IAM Token，Token获取请参见
                                                              认证鉴权。

**表 9-168 请求 Body 参数**

               参数              是否必选            参数类型           描述

               type            是               String         批量导出的资源类型：rule-
                                                              template表示质量规则模板，
                                                              quality-task表示质量作业，
                                                              consistency-task表示对账作
                                                              业，report表示质量报告。

               is_select_all   否               Boolean        是否导出当前空间的所有作业，
                                                              true表示导出所有，false表示
                                                              否，默认 false。

<!-- PDF page 3001 -->

参数               是否必选            参数类型             描述

               resources        否               Array of longs   资源ID数组。

               export_mode      否               String           导出模式，null表示导出到本地
                                                                 文件系统，obs表示导出至
                                                                 obs，仅限于导出质量报告使
                                                                 用。

               obs_service_ty   否               String           业务类型，technology表示技术
               pe                                                报告，business表示业务报告，
                                                                 仅限于导出质量报告使用。

## 响应参数
              状态码：200

**表 9-169 响应 Body 参数**

               参数                      参数类型              描述

               resource_id             String            返回的导出任务ID。

              状态码：500

**表 9-170 响应 Body 参数**

               参数                      参数类型              描述

               error_code              String            错误码，如DQC.0000表示请求处理成
                                                         功。

               error_msg               String            错误信息。

## 请求示例
              无

## 响应示例
              无

## 状态码
               状态码           描述

               200           Success

<!-- PDF page 3002 -->

状态码           描述

               500           INTERNAL SERVER ERROR
