---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "集群管理接口"
operation_id: "ListDataServiceInstanceAccesslogs"
method: "GET"
path: "/v1/{project_id}/service/instances/{instance_id}/accesslog"
risk_level: "read"
deprecated: false
source_pages: [3709, 3710, 3711, 3712]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.10.4 查询数据服务集群访问日志列表 - ListDataServiceInstanceAccesslogs

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3709 -->

## 功能介绍
              查询数据服务集群访问日志列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/instances/{instance_id}/accesslog

<!-- PDF page 3710 -->

**表 11-340 路径参数**

               参数             是否必选          参数类型           描述

               project_id     是             String         项目ID，获取方法请参见项目ID
                                                           和账号ID。

               instance_id    是             String         集群ID编号。

**表 11-341 Query 参数**

               参数             是否必选          参数类型           描述

               is_api         否             Boolean        是否查询API的访问日志，true
                                                           表示查询API的访问日志，false
                                                           表示查询应用的访问日志。

## 请求参数

**表 11-342 请求 Header 参数**

               参数             是否必选          参数类型           描述

               X-Auth-Token   是             String         用户Token，使用Token认证时
                                                           必选。通过调用IAM服务的“获
                                                           取用户Token”接口获取响应消
                                                           息头中X-Subject-Token的值。

               workspace      是             String         工作空间ID，获取方法请参见实
                                                           例ID和工作空间ID。

               Content-Type   否             String         消息体的类型（格式），有
                                                           Body体的情况下必选，没有
                                                           Body体无需填写。如果请求消
                                                           息体中含有中文字符，则需要通
                                                           过charset=utf8指定中文字符
                                                           集，例如取值为：application/
                                                           json;charset=utf8。

## 响应参数
              状态码：200

**表 11-343 响应 Body 参数**

               参数                 参数类型                描述

               number             Integer             访问日志数量。

<!-- PDF page 3711 -->

参数                参数类型               描述

               records           Array of           访问日志列表。
                                 InstanceAccesslo
                                 g objects

**表 11-344 InstanceAccesslog**
               参数                参数类型               描述

               id                String             集群ID。

               request_id        String             请求ID。

               api_id            String             API ID。

               api_name          String             API名称。

               app_id            String             APP ID。

               app_name          String             APP名称。

               access_time       Long               访问时间。

               duration          Long               访问时长。

               status_code       String             状态码。

               error_code        String             错误码。

               error_message     String             错误信息。

               detail            String             日志详情。

               in_flow_size      Long               输入流量大小。

               out_flow_size     Long               输出流量大小。

               out_total_size    Long               输出数据条数。

              状态码：400

**表 11-345 响应 Body 参数**
               参数                参数类型               描述

               error_code        String             错误码。

               error_msg         String             错误描述。

## 请求示例
              查询id为4f9366ce3e87860934c36d0ac027ad6a的集群访问日志列表。

<!-- PDF page 3712 -->

/v1/0833a5737480d53b2f250010d01a7b88/service/instances/4f9366ce3e87860934c36d0ac027ad6a/
              accesslog

## 响应示例
              状态码：200
              查询成功。
              {
                "records" : [ {
                  "id" : "00006e83b668b67defff1259962909740634112",
                  "request_id" : "1259962909740634112",
                  "api_id" : "71a96065c1e0bf11d0914c0658951246",
                  "api_name" : "iam_post_query",
                  "app_id" : null,
                  "app_name" : null,
                  "access_time" : 1720440166661,
                  "duration" : 33,
                  "status_code" : "200",
                  "error_code" : null,
                  "error_message" : null,
                  "detail" : "__________Verification information________\nAPI authentication verification: completed.\nApp
              authentication verification: completed.\nAccess permission authentication: completed.\n
              \n___________Parameter information__________\n[path parameter]:\n\n[header parameter]:\nx-language :
              en-us\naccept : */*\n\n[query parameter]:\na : 1\n[body parameter]:\n\n______________SQL
              information_______________\nSELECT \"bt_col1\" AS \"bt_col1\",\"bt_col2\" AS \"bt_col2\",\"coll\" AS \"coll
              \",\"bool\" AS \"bool\",\"dfgh\" AS \"dfgh\",\"dai\" AS \"dai\",\"b1\" AS \"b1\",\"b2\" AS \"b2\",\"ct_col1\"
              AS \"ct_col1\",\"id\" AS \"id\",\"col2\" AS \"col2\",\"col1\" AS \"col1\",\"ct_col6\" AS \"ct_col6\",\"a\" AS \"a
              \",\"ct_col7\" AS \"ct_col7\",\"b\" AS \"b\",\"ct_col8\" AS \"ct_col8\",\"c\" AS \"c\",\"ct_col9\" AS
              \"ct_col9\",\"set\" AS \"set\",\"ct_col2\" AS \"ct_col2\",\"d\" AS \"d\",\"ct_col3\" AS \"ct_col3\",\"ct_col4\" AS
              \"ct_col4\",\"ct_col5\" AS \"ct_col5\",\"m\" AS \"m\",\"a1\" AS \"a1\",\"dfga\" AS \"dfga\",\"bt_col31\" AS
              \"bt_col31\",\"bt_col11\" AS \"bt_col11\",\"vbg\" AS \"vbg\",\"da\" AS \"da\",\"bt_col3\" AS
              \"bt_col3\",\"bt_col4\" AS \"bt_col4\" FROM \"public\".\"dws_all_char_type\" WHERE \"a\" = 1 limit 100
              offset 0\n\n",
                  "in_flow_size" : 14051,
                  "out_flow_size" : 416,
                  "out_total_size" : 5
                } ],
                "number" : 1
              }

## 状态码
                  状态码           描述

                  200           查询成功。

                  400           BadRequest。
