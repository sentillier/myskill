---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "数据源元数据获取"
operation_id: "ListSchemas_offline"
method: "GET"
path: "/v2/{project_id}/{connection_id}/schemas"
risk_level: "read"
deprecated: false
source_pages: [785, 786, 787, 788]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.6.2 获取schemas - ListSchemas_offline

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 785 -->

## 功能介绍
              获取schemas，目前只有DWS和采用postgresql驱动的RDS数据源支持schema，请在
              调用前确认该数据源是否支持schema字段。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/{connection_id}/schemas

**表 7-129 路径参数**

               参数               是否必选            参数类型         描述

               project_id       是               String       项目ID，获取方法请参见项目ID
                                                             和账号ID。

               connection_id    是               String       数据连接id，可通过数据连接列
                                                             表中获取。

**表 7-130 Query 参数**

               参数               是否必选            参数类型         描述

               database_na      是               String       数据库名称。
               me

<!-- PDF page 786 -->

参数             是否必选            参数类型          描述

               limit          否               String        数据条数限制。

               offset         否               String        偏移量。

## 请求参数

**表 7-131 请求 Header 参数**

               参数             是否必选            参数类型          描述

               X-Auth-Token   是               String        用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

               workspace      是               String        数据所在空间的id值。

## 响应参数
              状态码：200

**表 7-132 响应 Body 参数**

               参数                   参数类型               描述

               total_count          Integer            当前数据连接schema记录数。

               dw_id                String             数据连接id。

               database             String             数据库名称。

               schemas              Array of           schema列表。
                                    SchemasList
                                    objects

**表 7-133 SchemasList**

               参数                   参数类型               描述

               schema_name          String             schema名称。

               description          String             schema描述。

              状态码：400

<!-- PDF page 787 -->

**表 7-134 响应 Body 参数**
                  参数                        参数类型                  描述

                  error_msg                 String                返回的错误信息。

                  error_code                String                返回的错误码。

              状态码：500

**表 7-135 响应 Body 参数**
                  参数                        参数类型                  描述

                  error_msg                 String                返回的错误信息。

                  error_code                String                返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：200
              Success，返回schemas列表。
              {
                  "dw_id" : "9b18c0ad6ef5404caef4e6cbaccdae6f",
                  "database" : "postgres",
                  "schemas" : [ {
                    "schema_name" : "dm_autotest",
                    "description" : ""
                  }, {
                    "schema_name" : "dbadmin",
                    "description" : ""
                  }, {
                    "schema_name" : "public",
                    "description" : "gs_roach_stop_backup"
                  }, {
                    "schema_name" : "schema",
                    "description" : ""
                  }, {
                    "schema_name" : "utl_file",
                    "description" : ""
                  }, {
                    "schema_name" : "utl_raw",
                    "description" : ""
                  } ],
                  "total_count" : 6
              }

              状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",

<!-- PDF page 788 -->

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

                  200              Success，返回schemas列表。

                  400              BadRequest。

                  500              Internal Server Error。
