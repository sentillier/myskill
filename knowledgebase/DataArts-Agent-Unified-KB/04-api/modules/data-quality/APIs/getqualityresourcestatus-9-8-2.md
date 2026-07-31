---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "导入导出接口"
operation_id: "GetQualityResourceStatus"
method: "GET"
path: "/v2/{project_id}/quality/resource/status/{resource_id}"
risk_level: "read"
deprecated: false
source_pages: [3002, 3003, 3004]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.8.2 获取导入导出的任务状态 - GetQualityResourceStatus

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3002 -->

## 功能介绍
              该接口用于获取导出导入任务的进度状态。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/resource/status/{resource_id}

**表 9-171 路径参数**

               参数               是否必选            参数类型             描述

               project_id       是               String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               resource_id      是               String           资源导出导入任务ID，通过导出
                                                                 资源或者导入资源返回内容获
                                                                 得。

## 请求参数

**表 9-172 请求 Header 参数**

               参数               是否必选            参数类型             描述

               workspace        是               String           DataArts Studio工作空间ID，
                                                                 获取方法请参见实例ID和工作空
                                                                 间ID。

<!-- PDF page 3003 -->

参数              是否必选         参数类型          描述

               X-Auth-Token    是            String        IAM Token，Token获取请参见
                                                          认证鉴权。

## 响应参数
              状态码：200

**表 9-173 响应 Body 参数**

               参数                  参数类型              描述

               id                  String            记录ID。

               resource_id         String            资源导出导入任务ID。

               resource_type       String            资源类型，RULE_TEMPLATE表示规则模
                                                     板，QUALITY_TASK表示质量作业，
                                                     CONSISTENCY_TASK表示对账作业，
                                                     INSTANCE_RESULT表示运行记录结果，
                                                     REPORT表示质量报告。

               action              String            操作类型：EXPORT表示导出，REPORT
                                                     表示导入。

               file_name           String            资源文件名。

               start_time          String            开始时间。

               end_time            String            结束时间。

               status              String            任务状态，WAITING表示等待执行，
                                                     RUNNING表示执行中，TIMEOUT表示
                                                     执行超时，FAILED表示执行失败，
                                                     SUCCESS表示执行成功。

               error_msg           String            错误信息。

               project_id          String            项目ID。

               domain_id           String            用户ID。

               user_name           String            用户名。

               export_resources    String            导出资源信息，默认为空。

               import_body         String            导入body体，默认为空。

               file_status         String            文件进度状态，PREPARING表示准备
                                                     中，GENERATED表示文件已就绪，
                                                     DELETED表示文件已删除，FAILED表示
                                                     上传或生成文件失败。

<!-- PDF page 3004 -->

状态码：500

**表 9-174 响应 Body 参数**

               参数                     参数类型             描述

               error_code             String           错误码，如DQC.0000表示请求处理成
                                                       功。

               error_msg              String           错误信息。

## 请求示例
              无

## 响应示例
              无

## 状态码
               状态码          描述

               200          Success

               500          INTERNAL SERVER ERROR
