---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "预览sql接口"
operation_id: "SearchDesignSqlDdl"
method: "GET"
path: "/v1/{project_id}/design/table/{tb_id}/ddl"
risk_level: "read"
deprecated: false
source_pages: [2882, 2883, 2884, 2885, 2886]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.28.1 预览sql - SearchDesignSqlDdl

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2882 -->

## 功能介绍
              预览sql

<!-- PDF page 2883 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/design/table/{tb_id}/ddl

**表 8-1753 路径参数**

               参数              是否必选             参数类型          描述

               project_id      是                String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

               tb_id           是                String        表id/指标id

**表 8-1754 Query 参数**

               参数              是否必选             参数类型          描述

               biz_type        否                String        表模型：基础表
                                                              TABLE_MODEL(默认)、维度表
                                                              DIMENSION_LOGIC_TABLE、
                                                              事实表FACT_LOGIC_TABLE、汇
                                                              总表
                                                              AGGREGATION_LOGIC_TABLE
                                                              ；指标模型：衍生指标
                                                              DERIVATIVE_INDEX、复合指标
                                                              COMPOUND_METRIC。表模型
                                                              中的默认项（基础表)可不填此
                                                              项，其余表模型和指标模型此项
                                                              必填。

               version_id      否                String        需要查询的版本的id

               type            否                String        查询类型：表类型DDL、映射类
                                                              型MAPPING、指标类型
                                                              METRIC，表模型可选填此项，
                                                              指标模型此项必填。

<!-- PDF page 2884 -->

## 请求参数

**表 8-1755 请求 Header 参数**
               参数             是否必选              参数类型          描述

               X-Auth-Token   是                 String        IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）
                                                              使用Token认证时必选。

               workspace      是                 String        工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Project-Id   否                 String        项目ID，获取方法请参见项目ID
                                                              和账号ID。
                                                              多project场景采用AK/SK认证的
                                                              接口请求，则该字段必选。

               Content-Type   否                 String        默认值：application/
                                                              json;charset=UTF-8
                                                              可选，有Body体的情况下必
                                                              选，没有Body体则无需填写和
                                                              校验。

## 响应参数
              状态码：200

**表 8-1756 响应 Body 参数**
               参数                 参数类型                   描述

               data               data object            接口返回的数据。

**表 8-1757 data**
               参数                 参数类型                   描述

               value              String                 sql信息。

              状态码：400

<!-- PDF page 2885 -->

**表 8-1758 响应 Body 参数**
                  参数                     参数类型                     描述

                  error_code             String                   错误码，如DS.6000，请求处理失败。

                  error_msg              String                   错误信息。

                  data                   Object                   返回的数据信息。

              状态码：401

**表 8-1759 响应 Body 参数**
                  参数                     参数类型                     描述

                  error_code             String                   错误码，如DS.6000，请求处理失败。

                  error_msg              String                   错误信息。

                  data                   Object                   返回的数据信息。

              状态码：403

**表 8-1760 响应 Body 参数**
                  参数                     参数类型                     描述

                  error_code             String                   错误码，如DS.6000，请求处理失败。

                  error_msg              String                   错误信息。

                  data                   Object                   返回的数据信息。

## 请求示例
              获取指标ID为1349071612426813440、指标模型为DERIVATIVE_INDEX、查询类型为
              METRIC的sql信息。
              GET https://{endpoint}/v1/{project_id}/design/table/1349071612426813440/ddl?
              biz_type=DERIVATIVE_INDEX&type=METRIC

## 响应示例
              状态码：200
              Success，返回data数据是 ddl
              {
               "data" : {
                "value" : "SELECT\n count(fact_test_d_l.pt) AS test_d_l,\n fact_test_d_l.pt AS fact_test_d_l_pt,\n
              dim_start_node.node_code AS dim_start_node_node_code,\n dim_end_node.node_code AS
              dim_end_node_node_code\nFROM bi.fact_test_d_l fact_test_d_l\n LEFT JOIN bi.dim_exiu dim_end_node

<!-- PDF page 2886 -->

ON dim_end_node.node_code = fact_test_d_l.end_node_code\n LEFT JOIN bi.dim_exiu dim_start_node
              ON dim_start_node.node_code = fact_test_d_l.start_node_code\nWHERE 1=1\nGROUP BY\n
              fact_test_d_l.pt,\n dim_start_node.node_code,\n dim_end_node.node_code;"
                }
              }

              状态码：400
              BadRequest
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user request is illegal."
              }

              状态码：401
              Unauthorized
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "User authentication failed."
              }

              状态码：403
              Forbidden
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

## 状态码
                  状态码              描述

                  200              Success，返回data数据是 ddl

                  400              BadRequest

                  401              Unauthorized

                  403              Forbidden
