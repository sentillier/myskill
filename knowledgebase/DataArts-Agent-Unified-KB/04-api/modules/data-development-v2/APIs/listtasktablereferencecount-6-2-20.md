---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "ListTaskTableReferenceCount"
method: "POST"
path: "/v2/{project_id}/factory/task-table-references/count"
risk_level: "read"
deprecated: false
source_pages: [608, 609, 610, 611, 612]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.20 查询表的作业引用数 - ListTaskTableReferenceCount

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 608 -->

## 功能介绍
              查询表的作业作业（调度中）引用数量。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/factory/task-table-references/count

**表 6-103 路径参数**

               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 6-104 请求 Header 参数**

               参数              是否必选             参数类型            描述

               X-Auth-Token    否                String          IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值），使用Token认证时必选，
                                                                最小长度：0，最大长度：
                                                                4096。

               X-Project-Id    否                String          project_id，项目编号。获取方
                                                                法请参见项目ID和账号ID，
                                                                多project场景采用AK/SK认证的
                                                                接口请求，则该字段必选。

<!-- PDF page 609 -->

参数               是否必选          参数类型           描述

               Content-Type     是             String         默认值：application/
                                                             json;charset=UTF-8
                                                             可选，有Body体的情况下必
                                                             选，没有Body体则无需填写和
                                                             校验。

               workspace        是             String         工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

**表 6-105 请求 Body 参数**
               参数               是否必选          参数类型           描述

               task_table_ref   是             Array of       待查询表的信息，一次最多查询
               erences                        TaskTableRef   20个表。
                                              erenceDTO
                                              objects

**表 6-106 TaskTableReferenceDTO**
               参数               是否必选          参数类型           描述

               db_type          是             String         数据库类型，仅支持DLI，
                                                             HIVE，SPARK。

               data_base_na     否             String         数据库名称。
               me

               table_name       是             String         数据库表名。

## 响应参数
              状态码：200

**表 6-107 响应 Body 参数**
               参数                   参数类型               描述

               task_table_count_l   Array of           表的引用数详情。
               ist                  TaskTableRefere
                                    nceCountRespon
                                    seV2DTO objects

<!-- PDF page 610 -->

**表 6-108 TaskTableReferenceCountResponseV2DTO**
                  参数                         参数类型                    描述

                  db_type                    String                  数据连接类型。

                  data_base_name             String                  数据库名称。

                  table_name                 String                  数据表名称。

                  job_count                  Integer                 引用的作业数。

                  workspace_id               String                  工作空间ID。

                  workspace_name             String                  工作空间名称。

                  is_dynamic                 Boolean                 是否是动态表。

                  workspace_job_co           Array of                各工作空间作业数列表。
                  unts                       WorkspaceJobCo
                                             untDTO objects

**表 6-109 WorkspaceJobCountDTO**
                  参数                         参数类型                    描述

                  workspace_id               String                  工作空间ID。

                  workspace_name             String                  工作空间名称。

                  job_count                  Integer                 该工作空间下的作业数。

              状态码：400

**表 6-110 响应 Body 参数**
                  参数                         参数类型                    描述

                  error_code                 String                  错误码。

                  error_msg                  String                  错误描述。

## 请求示例
              查询HIVE表hive_test_11，SPARK表employee_456，DLI表a_08的作业引用数。
              POST /v2/{project_id}/factory/task-table-references/count

              {
                  "task_table_references" : [ {
                    "db_type" : "HIVE",
                    "table_name" : "hive_test_11"
                  }, {
                    "db_type" : "SPARK",

<!-- PDF page 611 -->

"table_name" : "employee_456"
                  }, {
                    "db_type" : "DLI",
                    "table_name" : "a_08"
                  }]
              }

## 响应示例
              状态码：200
              查询成功。
              {
                  "task_table_count_list" : [ {
                    "data_base_name" : "1_database",
                    "db_type" : "DLI",
                    "job_count" : 1,
                    "table_name" : "a_08",
                    "workspace_job_counts" : [ {
                      "workspace_id" : "ws_001",
                      "workspace_name" : "工作空间1",
                      "job_count" : 1
                    }]
                  }, {
                    "data_base_name" : "default",
                    "db_type" : "HIVE",
                    "job_count" : 2,
                    "table_name" : "hive_test_11",
                    "workspace_job_counts" : [ {
                      "workspace_id" : "ws_001",
                      "workspace_name" : "工作空间1",
                      "job_count" : 1
                    }, {
                      "workspace_id" : "ws_002",
                      "workspace_name" : "工作空间2",
                      "job_count" : 1
                    }]
                  }, {
                    "data_base_name" : "default",
                    "db_type" : "SPARK",
                    "job_count" : 3,
                    "table_name" : "employee_456",
                    "workspace_job_counts" : [ {
                      "workspace_id" : "ws_001",
                      "workspace_name" : "工作空间1",
                      "job_count" : 2
                    }, {
                      "workspace_id" : "ws_003",
                      "workspace_name" : "工作空间3",
                      "job_count" : 1
                    }]
                  }]
              }

              状态码：400
              查询失败。
              {
                  "error_code" : "DLF.50060",
                  "error_msg" : "Check dbTypes failed: [table: hive_test_11 has invalid dbType: HIVEE]."
              }

<!-- PDF page 612 -->

## 状态码
               状态码          描述

               200          查询成功。

               400          查询失败。
