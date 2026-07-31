---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "数据源元数据获取"
operation_id: "ListDataTables_offline"
method: "GET"
path: "/v2/{project_id}/{connection_id}/datatables"
risk_level: "read"
deprecated: false
source_pages: [788, 789, 790, 791]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.6.3 获取数据源中的表 - ListDataTables_offline

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 788 -->

## 功能介绍
              获取数据源中的表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/{connection_id}/datatables

**表 7-136 路径参数**
                  参数                     是否必选                  参数类型       描述

                  project_id             是                     String     项目ID，获取方法请参见项目ID
                                                                          和账号ID。

                  connection_id          是                     String     数据连接id，可通过数据连接列
                                                                          表中获取。

<!-- PDF page 789 -->

**表 7-137 Query 参数**

               参数              是否必选            参数类型          描述

               database_na     是               String        数据库名称。
               me

               table_name      否               String        指定查询表的名称。

               limit           否               String        数据条数限制。

               offset          否               String        偏移量。

## 请求参数

**表 7-138 请求 Header 参数**

               参数              是否必选            参数类型          描述

               X-Auth-Token    是               String        用户Token，使用Token认证时
                                                             必选。通过调用IAM服务的“获
                                                             取用户Token”接口获取响应消
                                                             息头中X-Subject-Token的值。

               workspace       是               String        数据所在空间的id值。

## 响应参数
              状态码：200

**表 7-139 响应 Body 参数**

               参数                  参数类型                 描述

               total_count         Integer              当前数据库中表的记录数。

               tables              Array of             表的列表。
                                   TablesList objects

**表 7-140 TablesList**

               参数                  参数类型                 描述

               table_name          String               表名称。

               table_id            String               数据表的id信息。

               table_name_cn       String               表的中文名称。

               columns             String               表中字段。

<!-- PDF page 790 -->

参数              参数类型       描述

               dw_id           String     数据连接id。

               dw_name         String     数据连接名称。

               dw_type         String     数据连接类型。

               database_name   String     数据库名称。

               schema_name     String     schema名称。

               life_cycle      Integer    表的生命周期。

               description     String     表的描述。

               user_id         String     用户id，可在IAM侧用户信息中查询。

               user_name       String     用户名称。

               project_id      String     数据连接id。

               create_time     String     表的创建时间。

               table_size      Integer    表的大小。

               total_count     Integer    当前查询条件下表的总记录数。

               is_valid        Integer    表是否合规。

               extra_setting   String     表的额外设置。

               partitioned     Boolean    是否进行数据分区。

              状态码：400

**表 7-141 响应 Body 参数**

               参数              参数类型       描述

               error_msg       String     返回的错误信息。

               error_code      String     返回的错误码。

              状态码：500

**表 7-142 响应 Body 参数**

               参数              参数类型       描述

               error_msg       String     返回的错误信息。

               error_code      String     返回的错误码。

<!-- PDF page 791 -->

## 请求示例
              无

## 响应示例
              状态码：200
              Success，返回查询的表的列表。
              {
                  "tables" : [ {
                    "description" : null,
                    "table_id" : "NativeTable-9b18c0ad6ef5404caef4e6cbaccdae6f-postgres-dm_autotest-kuaallfuhe01",
                    "table_name" : "kuaallfuhe01",
                    "table_name_cn" : null,
                    "columns" : null,
                    "dw_id" : "9b18c0ad6ef5404caef4e6cbaccdae6f",
                    "dw_name" : "dws_xiaoyu",
                    "dw_type" : "DWS",
                    "database_name" : "postgres",
                    "schema_name" : "dm_autotest",
                    "life_cycle" : 0,
                    "user_id" : "user_id_example",
                    "user_name" : null,
                    "project_id" : null,
                    "create_time" : null,
                    "table_size" : 0,
                    "total_count" : 15,
                    "is_valid" : 1,
                    "extra_setting" : null,
                    "partitioned" : true
                  } ],
                  "total_count" : 15
              }

              状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",
                  "error_msg" : "The operation failed， detail msg {0}."
              }

              状态码：500
              Internal Server Error。
              {
                  "error_code" : "DAYU.3531",
                  "error_msg" : "Internal server error: {0}"
              }

## 状态码
                  状态码              描述

                  200              Success，返回查询的表的列表。

                  400              BadRequest。

                  500              Internal Server Error。
