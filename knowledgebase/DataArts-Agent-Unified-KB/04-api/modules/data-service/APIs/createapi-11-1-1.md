---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "API管理接口"
operation_id: "CreateApi"
method: "POST"
path: "/v1/{project_id}/service/apis"
risk_level: "write"
deprecated: false
source_pages: [3348, 3349, 3350, 3351, 3352, 3353, 3354, 3355, 3356, 3357, 3358, 3359, 3360, 3361, 3362, 3363, 3364, 3365, 3366, 3367, 3368, 3369, 3370, 3371, 3372, 3373, 3374, 3375, 3376, 3377, 3378, 3379, 3380]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.1.1 创建API - CreateApi

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3348 -->

## 功能介绍
              创建API。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/service/apis

**表 11-1 路径参数**

               参数              是否必选                参数类型     描述

               project_id      是                   String   项目ID，获取方法请参见项目ID
                                                            和账号ID。

<!-- PDF page 3349 -->

## 请求参数

**表 11-2 请求 Header 参数**
               参数             是否必选       参数类型      描述

               X-Auth-Token   是          String    用户Token，使用Token认证时
                                                   必选。通过调用IAM服务的“获
                                                   取用户Token”接口获取响应消
                                                   息头中X-Subject-Token的值。

               workspace      是          String    工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

               Dlm-Type       否          String    数据服务的版本类型，指定
                                                   SHARED共享版或EXCLUSIVE专
                                                   享版。

               Content-Type   是          String    消息体的类型（格式），有
                                                   Body体的情况下必选，没有
                                                   Body体无需填写。如果请求消
                                                   息体中含有中文字符，则需要通
                                                   过charset=utf8指定中文字符
                                                   集，例如取值为：application/
                                                   json;charset=utf8。

**表 11-3 请求 Body 参数**
               参数             是否必选       参数类型      描述

               catalog_id     否          String    目录ID。

               name           否          String    API名称。

               description    否          String    API描述。

               log_flag       否          Boolean   是否启用访问日志。

<!-- PDF page 3350 -->

参数               是否必选       参数类型      描述

               api_type         否          String    API类型。
                                                     枚举值：
                                                     ● API_SPECIFIC_TYPE_CONFI
                                                       GURATION: 配置类API
                                                     ● API_SPECIFIC_TYPE_SCRIPT:
                                                       脚本类API
                                                     ● API_SPECIFIC_TYPE_MYBATI
                                                       S: MyBatis类API
                                                     ● API_SPECIFIC_TYPE_GROOV
                                                       Y: Groovy类API
                                                     ● API_SPECIFIC_TYPE_REGIST
                                                       ER：注册类API
                                                     ● API_SPECIFIC_TYPE_ORCHE
                                                       STRATE：编排类API
                                                     ● API_TYPE_CREATE：创建类
                                                       API（已弃用）
                                                     ● API_TYPE_REGISTER：注册
                                                       类API（已弃用）

               auth_type        否          String    认证类型。
                                                     枚举值：
                                                     ● APP: app secret认证
                                                     ● IAM: IAM token认证
                                                     ● NONE: 无认证

               retention_peri   否          Integer   最低保留期限，单位小时。
               od

               manager          否          String    API审核人。

               path             否          String    API路径。

               protocol         否          String    API请求协议类型。
                                                     枚举值：
                                                     ● PROTOCOL_TYPE_HTTP：
                                                       HTTP协议请求
                                                     ● PROTOCOL_TYPE_HTTPS：
                                                       HTTPS协议请求

               request_type     否          String    请求类型。
                                                     枚举值：
                                                     ● REQUEST_TYPE_POST：
                                                       POST请求
                                                     ● REQUEST_TYPE_GET：GET
                                                       请求

<!-- PDF page 3351 -->

参数              是否必选       参数类型            描述

               tags            否          Array of        标签。
                                          strings

               visibility      否          String          API可见性。
                                                          枚举值：
                                                          ● WORKSPACE: 工作空间可见
                                                          ● PROJECT: 项目可见
                                                          ● DOMAIN: 租户可见

               publish_type    否          String          发布类型(已弃用)。
                                                          枚举值：
                                                          ● PUBLISH_TYPE_PUBLIC：公
                                                            开
                                                          ● PUBLISH_TYPE_PRIVATE：
                                                            私有

               data_mask_s     否          Boolean         数据脱敏开关。
               witch

               data_mask_pa    否          Array of        数据脱敏配置。
               ras                        DataMaskPar
                                          as objects

               body            否          String          请求体内容描述，仅注册类API
                                                          使用。

               datasource_co   否          Array of        多数据源配置信息，仅Groovy
               nfig_list                  DatasourceC     类API使用。
                                          onfig objects

               groovy_conte    否          String          Groovy文本，仅Groovy类API使
               nt                                         用。

               request_paras   否          Array of        API请求参数列表。
                                          RequestPara
                                          objects

               datasource_co   否          DatasourceC     API数据源配置。
               nfig                       onfig object

               backend_confi   否          BackendConf     API后端配置。仅注册类API使用
               g                          ig object

**表 11-4 DataMaskParas**
               参数              是否必选       参数类型            描述

               column_name     否          String          敏感字段。

<!-- PDF page 3352 -->

参数               是否必选       参数类型     描述

               algorithm_na     否          String   算法名称。
               me

               algorithm_typ    否          String   算法类型。
               e

               en_name          否          String   算法名称。

               algorithm_par    否          String   参数。
               ameters

               failure_policy   否          String   失败策略。
                                                    枚举值：
                                                    ● SKIP：跳过, 即不做处理
                                                    ● INTERRUPT_AND_EXCEPTI
                                                      ON：中断并抛出异常
                                                    ● SET_NULL：置空
                                                    ● DEFAULT_VALUE：默认值

**表 11-5 DatasourceConfig**
               参数               是否必选       参数类型     描述

               type             否          String   数据源的类型。
                                                    枚举值：
                                                    ● MYSQL：MYSQL数据源
                                                    ● DLI：DLI数据源
                                                    ● DWS：DWS数据源
                                                    ● HIVE：HIVE数据源
                                                    ● HBASE：HBASE数据源

               connection_n     否          String   数据连接名称。
               ame

               connection_id    否          String   数据连接ID。

               database         否          String   数据库名。

               datatable        否          String   数据表名称。

               table_id         否          String   数据表ID。

               queue            否          String   DLI的队列名称。

<!-- PDF page 3353 -->

参数               是否必选       参数类型           描述

               access_mode      否          String         获取数据的模式。
                                                          枚举值：
                                                          ● SQL：SQL取数方式
                                                          ● ROW_KEY：ROW_KEY取数
                                                            方式 仅适用于HBASE
                                                          ● PREFIX_FILTER：
                                                            PREFIX_FILTER取数方式仅适
                                                            用于HBASE

               access_type      否          String         取数方式(已弃用)。
                                                          枚举值：
                                                          ● SCRIPT：脚本方式
                                                          ● CONFIGURATION：配置方
                                                            式

               pagination       否          String         分页方式。
                                                          枚举值：
                                                          ● DEFAULT：默认分页
                                                          ● CUSTOM：自定义分页

               sql              否          String         脚本模式下的SQL语句。

               backend_para     否          Array of       API后端参数。
               s                           ApiRequestP
                                           ara objects

               response_para    否          Array of       配置类API返回参数。
               s                           ApiResponse
                                           Para objects

               order_paras      否          Array of       排序参数。
                                           DatasourceO
                                           rderPara
                                           objects

               total_size_sql   否          String         总条数计算脚本SQL。

**表 11-6 RequestPara**
               参数               是否必选       参数类型           描述

               name             否          String         参数名。

<!-- PDF page 3354 -->

参数                是否必选       参数类型      描述

               position          否          String    参数的位置。
                                                      枚举值：
                                                      ● REQUEST_PARAMETER_POS
                                                        ITION_PATH：请求PATH内
                                                        参数
                                                      ● REQUEST_PARAMETER_POS
                                                        ITION_HEADER：请求
                                                        HEADER内参数
                                                      ● REQUEST_PARAMETER_POS
                                                        ITION_QUERY：请求QUERY
                                                        参数

               type              否          String    常量参数类型。
                                                      枚举值：
                                                      ● REQUEST_PARAMETER_TYP
                                                        E_NUMBER：数值类型
                                                      ● REQUEST_PARAMETER_TYP
                                                        E_STRING：字符串类型

               description       否          String    参数的描述。

               necessary         否          Boolean   参数是否必填。

               example_valu      否          String    示例值。
               e

               default_value     否          String    默认值。

               support_null      否          Boolean   支持NULL值。

               verification_ty   否          String    校验类型。
               pe                                     枚举值：
                                                      ● REQUEST_PARAMETER_VER
                                                        IFICATION_NUMERIC_RAN
                                                        GE：数值范围
                                                      ● REQUEST_PARAMETER_VER
                                                        IFICATION_LENGTH_RANG
                                                        E：长度范围
                                                      ● REQUEST_PARAMETER_VER
                                                        IFICATION_ENUM：枚举
                                                      ● REQUEST_PARAMETER_VER
                                                        IFICATION_REGULAR_EXPR
                                                        ESSION：正则表达式

               verification_ex   否          String    校验规则。
               pression

<!-- PDF page 3355 -->

**表 11-7 ApiRequestPara**
               参数             是否必选       参数类型     描述

               name           否          String   参数名称。

               mapping        否          String   映射字段。

               condition      否          String   操作符。
                                                  枚举值：
                                                  ● CONDITION_TYPE_EQ：等
                                                    于
                                                  ● CONDITION_TYPE_NE：不
                                                    等于
                                                  ● CONDITION_TYPE_GT：大
                                                    于
                                                  ● CONDITION_TYPE_GE：大
                                                    于等于
                                                  ● CONDITION_TYPE_LT：小于
                                                  ● CONDITION_TYPE_LE：小
                                                    于等于
                                                  ● CONDITION_TYPE_LIKE：模
                                                    糊查询如:%like%
                                                  ● CONDITION_TYPE_LIKE_L：
                                                    模糊查询如:%like
                                                  ● CONDITION_TYPE_LIKE_R
                                                    ：模糊查询如:like%

**表 11-8 ApiResponsePara**
               参数             是否必选       参数类型     描述

               name           否          String   参数名。

               field          否          String   绑定的表字段。

               type           否          String   常量参数类型。
                                                  枚举值：
                                                  ● REQUEST_PARAMETER_TYP
                                                    E_NUMBER：数值类型
                                                  ● REQUEST_PARAMETER_TYP
                                                    E_STRING：字符串类型

               description    否          String   参数描述。

               example_valu   否          String   参数示例值。
               e

<!-- PDF page 3356 -->

**表 11-9 DatasourceOrderPara**
               参数              是否必选        参数类型           描述

               name            否           String         排序参数名称。

               field           否           String         对应的参数字段。

               optional        否           Boolean        是否可选。

               sort            否           String         排序方式。
                                                          枚举值：
                                                          ● ASC: 升序
                                                          ● DESC: 降序
                                                          ● CUSTOM: 自定义

               order           否           Integer        排序参数顺序。

               description     否           String         排序参数描述信息。

**表 11-10 BackendConfig**
               参数              是否必选        参数类型           描述

               type            否           String         请求类型。
                                                          ● REQUEST_TYPE_POST：
                                                            POST请求
                                                          ● REQUEST_TYPE_GET：GET
                                                            请求

               protocol        否           String         API请求协议类型。
                                                          ● PROTOCOL_TYPE_HTTP：
                                                            HTTP协议请求
                                                          ● PROTOCOL_TYPE_HTTPS：
                                                            HTTPS协议请求

               host            否           String         后端HOST。

               timeout         否           Integer        后端超时时间。

               path            否           String         后端请求PATH。

               backend_para    否           Array of       API后端参数。
               s                           BackendRequ
                                           estPara
                                           objects

               constant_para   否           Array of       后端常量参数。
               s                           BackendCons
                                           tant objects

<!-- PDF page 3357 -->

**表 11-11 BackendRequestPara**
               参数             是否必选         参数类型     描述

               name           否            String   API请求参数名称。

               position       否            String   参数的位置。
                                                    枚举值：
                                                    ● REQUEST_PARAMETER_POS
                                                      ITION_PATH：请求PATH内
                                                      参数
                                                    ● REQUEST_PARAMETER_POS
                                                      ITION_HEADER：请求
                                                      HEADER内参数
                                                    ● REQUEST_PARAMETER_POS
                                                      ITION_QUERY：请求QUERY
                                                      参数

               backend_para   否            String   对应的后端参数。
               _name

**表 11-12 BackendConstant**
               参数             是否必选         参数类型     描述

               name           否            String   常量参数名。

               type           否            String   常量参数类型。
                                                    枚举值：
                                                    ● REQUEST_PARAMETER_TYP
                                                      E_NUMBER：数值类型
                                                    ● REQUEST_PARAMETER_TYP
                                                      E_STRING：字符串类型

               position       否            String   参数的位置。
                                                    枚举值：
                                                    ● REQUEST_PARAMETER_POS
                                                      ITION_PATH：请求PATH内
                                                      参数
                                                    ● REQUEST_PARAMETER_POS
                                                      ITION_HEADER：请求
                                                      HEADER内参数
                                                    ● REQUEST_PARAMETER_POS
                                                      ITION_QUERY：请求QUERY
                                                      参数

               description    否            String   常量参数描述。

               value          否            String   常量参数值。

<!-- PDF page 3358 -->

## 响应参数
              状态码：200

**表 11-13 响应 Body 参数**
               参数                         参数类型                    描述

               id                         String                  创建成功的API ID。

              状态码：400

**表 11-14 响应 Body 参数**
               参数                         参数类型                    描述

               error_code                 String                  错误码。

               error_msg                  String                  错误描述。

## 请求示例
              ●     创建配置类API。
                    /v1/0833a5737480d53b2f250010d01a7b88/service/apis

                    {
                        "catalog_id" : "0",
                        "name" : "create_config_api",
                        "description" : "dws",
                        "visibility" : "WORKSPACE",
                        "api_type" : "API_SPECIFIC_TYPE_CONFIGURATION",
                        "auth_type" : "APP",
                        "retention_period" : "1",
                        "manager" : "user",
                        "log_flag" : true,
                        "path" : "/pathrGW6riuO/{p}",
                        "protocol" : "PROTOCOL_TYPE_HTTPS",
                        "request_type" : "REQUEST_TYPE_POST",
                        "request_paras" : [ {
                          "name" : "a",
                          "position" : "REQUEST_PARAMETER_POSITION_QUERY",
                          "type" : "REQUEST_PARAMETER_TYPE_STRING",
                          "description" : "1",
                          "necessary" : true,
                          "example_value" : "1",
                          "default_value" : "1",
                          "support_null" : false
                        }, {
                          "name" : "b",
                          "position" : "REQUEST_PARAMETER_POSITION_HEADER",
                          "type" : "REQUEST_PARAMETER_TYPE_STRING",
                          "description" : "1",
                          "necessary" : true,
                          "example_value" : "1",
                          "default_value" : "1",
                          "support_null" : false
                        }, {
                          "name" : "c",
                          "position" : "REQUEST_PARAMETER_POSITION_BODY",

<!-- PDF page 3359 -->

"type" : "REQUEST_PARAMETER_TYPE_STRING",
                        "description" : "1",
                        "necessary" : true,
                        "example_value" : "1",
                        "default_value" : "1",
                        "support_null" : false
                      }, {
                        "name" : "p",
                        "position" : "REQUEST_PARAMETER_POSITION_PATH",
                        "type" : "REQUEST_PARAMETER_TYPE_STRING",
                        "description" : "ok1",
                        "necessary" : true,
                        "example_value" : "ok1",
                        "default_value" : "ok1",
                        "support_null" : false
                      } ],
                      "datasource_config" : {
                        "access_mode" : "SQL",
                        "order_paras" : [ ],
                        "table_id" : "NativeTable-c68d84bd2d89420cb2458b4e06805ddf-postgres-dbadmin-test3",
                        "datatable" : "dbadmin.test3",
                        "database" : "postgres",
                        "connection_id" : "c68d84bd2d89420cb2458b4e06805ddf",
                        "connection_name" : "yqp_dws",
                        "type" : "DWS",
                        "pagination" : "DEFAULT",
                        "sql" : "",
                        "total_size_sql" : "",
                        "backend_paras" : [ {
                          "name" : "a",
                          "mapping" : "username",
                          "condition" : "CONDITION_TYPE_EQ"
                        } ],
                        "response_paras" : [ {
                          "description" : "",
                          "example_value" : "",
                          "field" : "id_num",
                          "name" : "id_num",
                          "type" : "REQUEST_PARAMETER_TYPE_STRING"
                        }, {
                          "description" : "",
                          "example_value" : "",
                          "field" : "username",
                          "name" : "username",
                          "type" : "REQUEST_PARAMETER_TYPE_STRING"
                        }]
                      },
                      "data_mask_switch" : false,
                      "data_mask_paras" : [ ]
                  }
              ●   创建脚本类API。
                  /v1/0833a5737480d53b2f250010d01a7b88/service/apis

                  {
                      "catalog_id" : "0",
                      "name" : "create_script_api",
                      "description" : "dws",
                      "visibility" : "WORKSPACE",
                      "api_type" : "API_SPECIFIC_TYPE_SCRIPT",
                      "auth_type" : "APP",
                      "retention_period" : "1",
                      "manager" : "user",
                      "log_flag" : true,
                      "path" : "/pathR7YL3xfN/{p}",
                      "protocol" : "PROTOCOL_TYPE_HTTPS",
                      "request_type" : "REQUEST_TYPE_POST",
                      "request_paras" : [ {
                        "name" : "a",
                        "position" : "REQUEST_PARAMETER_POSITION_QUERY",

<!-- PDF page 3360 -->

"type" : "REQUEST_PARAMETER_TYPE_STRING",
                        "description" : "1",
                        "necessary" : true,
                        "example_value" : "1",
                        "default_value" : "1",
                        "support_null" : false
                      }, {
                        "name" : "b",
                        "position" : "REQUEST_PARAMETER_POSITION_HEADER",
                        "type" : "REQUEST_PARAMETER_TYPE_STRING",
                        "description" : "1",
                        "necessary" : true,
                        "example_value" : "1",
                        "default_value" : "1",
                        "support_null" : false
                      }, {
                        "name" : "c",
                        "position" : "REQUEST_PARAMETER_POSITION_BODY",
                        "type" : "REQUEST_PARAMETER_TYPE_STRING",
                        "description" : "1",
                        "necessary" : true,
                        "example_value" : "1",
                        "default_value" : "1",
                        "support_null" : false
                      }, {
                        "name" : "p",
                        "position" : "REQUEST_PARAMETER_POSITION_PATH",
                        "type" : "REQUEST_PARAMETER_TYPE_STRING",
                        "description" : "ok1",
                        "necessary" : true,
                        "example_value" : "ok1",
                        "default_value" : "ok1",
                        "support_null" : false
                      } ],
                      "datasource_config" : {
                        "access_mode" : "SQL",
                        "order_paras" : [ ],
                        "database" : "dls",
                        "connection_id" : "c68d84bd2d89420cb2458b4e06805ddf",
                        "connection_name" : "yqp_dws",
                        "type" : "DWS",
                        "pagination" : "CUSTOM",
                        "sql" : "c2VsZWN0IDMsNCw1",
                        "total_size_sql" : "",
                        "backend_paras" : [ {
                          "name" : "a",
                          "mapping" : "a",
                          "condition" : "CONDITION_TYPE_EQ"
                        }, {
                          "name" : "b",
                          "mapping" : "b",
                          "condition" : "CONDITION_TYPE_EQ"
                        }, {
                          "name" : "c",
                          "mapping" : "c",
                          "condition" : "CONDITION_TYPE_EQ"
                        }, {
                          "name" : "p",
                          "mapping" : "p",
                          "condition" : "CONDITION_TYPE_EQ"
                        }]
                      },
                      "data_mask_switch" : false,
                      "data_mask_paras" : [ ]
                  }
              ●   创建Mybatis类API。
                  /v1/0833a5737480d53b2f250010d01a7b88/service/apis

                  {

<!-- PDF page 3361 -->

"catalog_id" : "0",
                        "name" : "create_mybatis_api",
                        "description" : "desc",
                        "visibility" : "WORKSPACE",
                        "api_type" : "API_SPECIFIC_TYPE_MYBATIS",
                        "auth_type" : "APP",
                        "retention_period" : "0",
                        "manager" : "user",
                        "log_flag" : true,
                        "path" : "/pathR7YL3xfN",
                        "protocol" : "PROTOCOL_TYPE_HTTPS",
                        "request_type" : "REQUEST_TYPE_POST",
                        "request_paras" : [ {
                          "name" : "ssss",
                          "position" : "REQUEST_PARAMETER_POSITION_QUERY",
                          "type" : "REQUEST_PARAMETER_TYPE_STRING",
                          "description" : "1",
                          "necessary" : true,
                          "example_value" : "1",
                          "default_value" : "1",
                          "support_null" : false
                        } ],
                        "datasource_config" : {
                          "access_mode" : "SQL",
                          "order_paras" : [ ],
                          "database" : "dls",
                          "connection_id" : "c68d84bd2d89420cb2458b4e06805ddf",
                          "connection_name" : "yqp_dws",
                          "type" : "DWS",
                          "pagination" : "CUSTOM",
                          "sql" :
                      "c2VsZWN0IDEKPGlmIHRlc3Q9InNzc3MgPT0gJzEnLnRvU3RyaW5nKCkiPiAgCiwyIAo8L2lmPg==",
                          "total_size_sql" : "",
                          "backend_paras" : [ ]
                        },
                        "data_mask_switch" : false,
                        "data_mask_paras" : [ ]
                      }

## 响应示例
              状态码：200
              Success。
              {
                  "id" : "6b9e682fd6d0ef7c0f67470124b20762"
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              ●       创建配置类API。
                      package com.huaweicloud.sdk.test;

                      import com.huaweicloud.sdk.core.auth.ICredential;
                      import com.huaweicloud.sdk.core.auth.BasicCredentials;
                      import com.huaweicloud.sdk.core.exception.ConnectionException;
                      import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
                      import com.huaweicloud.sdk.core.exception.ServiceResponseException;
                      import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
                      import com.huaweicloud.sdk.dataartsstudio.v1.*;
                      import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

<!-- PDF page 3362 -->

import java.util.List;
                 import java.util.ArrayList;

                 public class CreateApiSolution {

                    public static void main(String[] args) {
                       // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                 security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                 environment variables and decrypted during use to ensure security.
                       // In this example, AK and SK are stored in environment variables for authentication. Before
                 running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                 environment
                       String ak = System.getenv("CLOUD_SDK_AK");
                       String sk = System.getenv("CLOUD_SDK_SK");
                       String projectId = "{project_id}";

                       ICredential auth = new BasicCredentials()
                            .withProjectId(projectId)
                            .withAk(ak)
                            .withSk(sk);

                       DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                              .withCredential(auth)
                              .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                              .build();
                       CreateApiRequest request = new CreateApiRequest();
                       Api body = new Api();
                       List<ApiResponsePara> listDatasourceConfigResponseParas = new ArrayList<>();
                       listDatasourceConfigResponseParas.add(
                           new ApiResponsePara()
                              .withName("id_num")
                              .withField("id_num")
                              .withType(ApiResponsePara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                              .withDescription("")
                              .withExampleValue("")
                       );
                       listDatasourceConfigResponseParas.add(
                           new ApiResponsePara()
                              .withName("username")
                              .withField("username")
                              .withType(ApiResponsePara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                              .withDescription("")
                              .withExampleValue("")
                       );
                       List<ApiRequestPara> listDatasourceConfigBackendParas = new ArrayList<>();
                       listDatasourceConfigBackendParas.add(
                           new ApiRequestPara()
                              .withName("a")
                              .withMapping("username")
                              .withCondition(ApiRequestPara.ConditionEnum.fromValue("CONDITION_TYPE_EQ"))
                       );
                       DatasourceConfig datasourceConfigbody = new DatasourceConfig();
                       datasourceConfigbody.withType(DatasourceConfig.TypeEnum.fromValue("DWS"))
                           .withConnectionName("yqp_dws")
                           .withConnectionId("c68d84bd2d89420cb2458b4e06805ddf")
                           .withDatabase("postgres")
                           .withDatatable("dbadmin.test3")
                           .withTableId("NativeTable-c68d84bd2d89420cb2458b4e06805ddf-postgres-dbadmin-test3")
                           .withAccessMode(DatasourceConfig.AccessModeEnum.fromValue("SQL"))
                           .withPagination(DatasourceConfig.PaginationEnum.fromValue("DEFAULT"))
                           .withSql("")
                           .withBackendParas(listDatasourceConfigBackendParas)
                           .withResponseParas(listDatasourceConfigResponseParas)
                           .withTotalSizeSql("");
                       List<RequestPara> listbodyRequestParas = new ArrayList<>();
                       listbodyRequestParas.add(
                           new RequestPara()
                              .withName("a")

<!-- PDF page 3363 -->

.withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_QU
                 ERY"))
                          .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                          .withDescription("1")
                          .withNecessary(true)
                          .withExampleValue("1")
                          .withDefaultValue("1")
                          .withSupportNull(false)
                      );
                      listbodyRequestParas.add(
                          new RequestPara()
                             .withName("b")
                             .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_HE
                 ADER"))
                             .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                             .withDescription("1")
                             .withNecessary(true)
                             .withExampleValue("1")
                             .withDefaultValue("1")
                             .withSupportNull(false)
                      );
                      listbodyRequestParas.add(
                          new RequestPara()
                             .withName("c")
                             .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_BO
                 DY"))
                             .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                             .withDescription("1")
                             .withNecessary(true)
                             .withExampleValue("1")
                             .withDefaultValue("1")
                             .withSupportNull(false)
                      );
                      listbodyRequestParas.add(
                          new RequestPara()
                             .withName("p")
                             .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_PAT
                 H"))
                             .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                             .withDescription("ok1")
                             .withNecessary(true)
                             .withExampleValue("ok1")
                             .withDefaultValue("ok1")
                             .withSupportNull(false)
                      );
                      body.withDatasourceConfig(datasourceConfigbody);
                      body.withRequestParas(listbodyRequestParas);
                      body.withDataMaskSwitch(false);
                      body.withVisibility(Api.VisibilityEnum.fromValue("WORKSPACE"));
                      body.withRequestType(Api.RequestTypeEnum.fromValue("REQUEST_TYPE_POST"));
                      body.withProtocol(Api.ProtocolEnum.fromValue("PROTOCOL_TYPE_HTTPS"));
                      body.withPath("/pathrGW6riuO/{p}");
                      body.withManager("user");
                      body.withRetentionPeriod(1);
                      body.withAuthType(Api.AuthTypeEnum.fromValue("APP"));
                      body.withApiType(Api.ApiTypeEnum.fromValue("API_SPECIFIC_TYPE_CONFIGURATION"));
                      body.withLogFlag(true);
                      body.withDescription("dws");
                      body.withName("create_config_api");
                      body.withCatalogId("0");
                      request.withBody(body);
                      try {
                          CreateApiResponse response = client.createApi(request);
                          System.out.println(response.toString());
                      } catch (ConnectionException e) {
                          e.printStackTrace();
                      } catch (RequestTimeoutException e) {
                          e.printStackTrace();
                      } catch (ServiceResponseException e) {

<!-- PDF page 3364 -->

e.printStackTrace();
                              System.out.println(e.getHttpStatusCode());
                              System.out.println(e.getRequestId());
                              System.out.println(e.getErrorCode());
                              System.out.println(e.getErrorMsg());
                          }
                      }
                  }
              ●   创建脚本类API。
                  package com.huaweicloud.sdk.test;

                  import com.huaweicloud.sdk.core.auth.ICredential;
                  import com.huaweicloud.sdk.core.auth.BasicCredentials;
                  import com.huaweicloud.sdk.core.exception.ConnectionException;
                  import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
                  import com.huaweicloud.sdk.core.exception.ServiceResponseException;
                  import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
                  import com.huaweicloud.sdk.dataartsstudio.v1.*;
                  import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

                  import java.util.List;
                  import java.util.ArrayList;

                  public class CreateApiSolution {

                     public static void main(String[] args) {
                        // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                        // In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment
                        String ak = System.getenv("CLOUD_SDK_AK");
                        String sk = System.getenv("CLOUD_SDK_SK");
                        String projectId = "{project_id}";

                          ICredential auth = new BasicCredentials()
                               .withProjectId(projectId)
                               .withAk(ak)
                               .withSk(sk);

                          DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                                .withCredential(auth)
                                .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                                .build();
                          CreateApiRequest request = new CreateApiRequest();
                          Api body = new Api();
                          List<ApiRequestPara> listDatasourceConfigBackendParas = new ArrayList<>();
                          listDatasourceConfigBackendParas.add(
                              new ApiRequestPara()
                                .withName("a")
                                .withMapping("a")
                                .withCondition(ApiRequestPara.ConditionEnum.fromValue("CONDITION_TYPE_EQ"))
                          );
                          listDatasourceConfigBackendParas.add(
                              new ApiRequestPara()
                                .withName("b")
                                .withMapping("b")
                                .withCondition(ApiRequestPara.ConditionEnum.fromValue("CONDITION_TYPE_EQ"))
                          );
                          listDatasourceConfigBackendParas.add(
                              new ApiRequestPara()
                                .withName("c")
                                .withMapping("c")
                                .withCondition(ApiRequestPara.ConditionEnum.fromValue("CONDITION_TYPE_EQ"))
                          );
                          listDatasourceConfigBackendParas.add(
                              new ApiRequestPara()
                                .withName("p")

<!-- PDF page 3365 -->

.withMapping("p")
                          .withCondition(ApiRequestPara.ConditionEnum.fromValue("CONDITION_TYPE_EQ"))
                      );
                      DatasourceConfig datasourceConfigbody = new DatasourceConfig();
                      datasourceConfigbody.withType(DatasourceConfig.TypeEnum.fromValue("DWS"))
                          .withConnectionName("yqp_dws")
                          .withConnectionId("c68d84bd2d89420cb2458b4e06805ddf")
                          .withDatabase("dls")
                          .withAccessMode(DatasourceConfig.AccessModeEnum.fromValue("SQL"))
                          .withPagination(DatasourceConfig.PaginationEnum.fromValue("CUSTOM"))
                          .withSql("c2VsZWN0IDMsNCw1")
                          .withBackendParas(listDatasourceConfigBackendParas)
                          .withTotalSizeSql("");
                      List<RequestPara> listbodyRequestParas = new ArrayList<>();
                      listbodyRequestParas.add(
                          new RequestPara()
                             .withName("a")
                             .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_QU
                 ERY"))
                             .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                             .withDescription("1")
                             .withNecessary(true)
                             .withExampleValue("1")
                             .withDefaultValue("1")
                             .withSupportNull(false)
                      );
                      listbodyRequestParas.add(
                          new RequestPara()
                             .withName("b")
                             .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_HE
                 ADER"))
                             .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                             .withDescription("1")
                             .withNecessary(true)
                             .withExampleValue("1")
                             .withDefaultValue("1")
                             .withSupportNull(false)
                      );
                      listbodyRequestParas.add(
                          new RequestPara()
                             .withName("c")
                             .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_BO
                 DY"))
                             .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                             .withDescription("1")
                             .withNecessary(true)
                             .withExampleValue("1")
                             .withDefaultValue("1")
                             .withSupportNull(false)
                      );
                      listbodyRequestParas.add(
                          new RequestPara()
                             .withName("p")
                             .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_PAT
                 H"))
                             .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                             .withDescription("ok1")
                             .withNecessary(true)
                             .withExampleValue("ok1")
                             .withDefaultValue("ok1")
                             .withSupportNull(false)
                      );
                      body.withDatasourceConfig(datasourceConfigbody);
                      body.withRequestParas(listbodyRequestParas);
                      body.withDataMaskSwitch(false);
                      body.withVisibility(Api.VisibilityEnum.fromValue("WORKSPACE"));
                      body.withRequestType(Api.RequestTypeEnum.fromValue("REQUEST_TYPE_POST"));
                      body.withProtocol(Api.ProtocolEnum.fromValue("PROTOCOL_TYPE_HTTPS"));
                      body.withPath("/pathR7YL3xfN/{p}");

<!-- PDF page 3366 -->

body.withManager("user");
                          body.withRetentionPeriod(1);
                          body.withAuthType(Api.AuthTypeEnum.fromValue("APP"));
                          body.withApiType(Api.ApiTypeEnum.fromValue("API_SPECIFIC_TYPE_SCRIPT"));
                          body.withLogFlag(true);
                          body.withDescription("dws");
                          body.withName("create_script_api");
                          body.withCatalogId("0");
                          request.withBody(body);
                          try {
                             CreateApiResponse response = client.createApi(request);
                             System.out.println(response.toString());
                          } catch (ConnectionException e) {
                             e.printStackTrace();
                          } catch (RequestTimeoutException e) {
                             e.printStackTrace();
                          } catch (ServiceResponseException e) {
                             e.printStackTrace();
                             System.out.println(e.getHttpStatusCode());
                             System.out.println(e.getRequestId());
                             System.out.println(e.getErrorCode());
                             System.out.println(e.getErrorMsg());
                          }
                      }
                  }
              ●   创建Mybatis类API。
                  package com.huaweicloud.sdk.test;

                  import com.huaweicloud.sdk.core.auth.ICredential;
                  import com.huaweicloud.sdk.core.auth.BasicCredentials;
                  import com.huaweicloud.sdk.core.exception.ConnectionException;
                  import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
                  import com.huaweicloud.sdk.core.exception.ServiceResponseException;
                  import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
                  import com.huaweicloud.sdk.dataartsstudio.v1.*;
                  import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

                  import java.util.List;
                  import java.util.ArrayList;

                  public class CreateApiSolution {

                     public static void main(String[] args) {
                        // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                        // In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment
                        String ak = System.getenv("CLOUD_SDK_AK");
                        String sk = System.getenv("CLOUD_SDK_SK");
                        String projectId = "{project_id}";

                          ICredential auth = new BasicCredentials()
                               .withProjectId(projectId)
                               .withAk(ak)
                               .withSk(sk);

                          DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                                .withCredential(auth)
                                .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                                .build();
                          CreateApiRequest request = new CreateApiRequest();
                          Api body = new Api();
                          DatasourceConfig datasourceConfigbody = new DatasourceConfig();
                          datasourceConfigbody.withType(DatasourceConfig.TypeEnum.fromValue("DWS"))
                             .withConnectionName("yqp_dws")
                             .withConnectionId("c68d84bd2d89420cb2458b4e06805ddf")
                             .withDatabase("dls")

<!-- PDF page 3367 -->

.withAccessMode(DatasourceConfig.AccessModeEnum.fromValue("SQL"))
                           .withPagination(DatasourceConfig.PaginationEnum.fromValue("CUSTOM"))
                           .withSql("c2VsZWN0IDEKPGlmIHRlc3Q9InNzc3MgPT0gJzEnLnRvU3RyaW5nKCkiPiAgCiwyIAo8L
                  2lmPg==")
                           .withTotalSizeSql("");
                       List<RequestPara> listbodyRequestParas = new ArrayList<>();
                       listbodyRequestParas.add(
                           new RequestPara()
                              .withName("ssss")
                              .withPosition(RequestPara.PositionEnum.fromValue("REQUEST_PARAMETER_POSITION_QU
                  ERY"))
                              .withType(RequestPara.TypeEnum.fromValue("REQUEST_PARAMETER_TYPE_STRING"))
                              .withDescription("1")
                              .withNecessary(true)
                              .withExampleValue("1")
                              .withDefaultValue("1")
                              .withSupportNull(false)
                       );
                       body.withDatasourceConfig(datasourceConfigbody);
                       body.withRequestParas(listbodyRequestParas);
                       body.withDataMaskSwitch(false);
                       body.withVisibility(Api.VisibilityEnum.fromValue("WORKSPACE"));
                       body.withRequestType(Api.RequestTypeEnum.fromValue("REQUEST_TYPE_POST"));
                       body.withProtocol(Api.ProtocolEnum.fromValue("PROTOCOL_TYPE_HTTPS"));
                       body.withPath("/pathR7YL3xfN");
                       body.withManager("user");
                       body.withRetentionPeriod(0);
                       body.withAuthType(Api.AuthTypeEnum.fromValue("APP"));
                       body.withApiType(Api.ApiTypeEnum.fromValue("API_SPECIFIC_TYPE_MYBATIS"));
                       body.withLogFlag(true);
                       body.withDescription("desc");
                       body.withName("create_mybatis_api");
                       body.withCatalogId("0");
                       request.withBody(body);
                       try {
                           CreateApiResponse response = client.createApi(request);
                           System.out.println(response.toString());
                       } catch (ConnectionException e) {
                           e.printStackTrace();
                       } catch (RequestTimeoutException e) {
                           e.printStackTrace();
                       } catch (ServiceResponseException e) {
                           e.printStackTrace();
                           System.out.println(e.getHttpStatusCode());
                           System.out.println(e.getRequestId());
                           System.out.println(e.getErrorCode());
                           System.out.println(e.getErrorMsg());
                       }
                    }
                  }

## Python
              ●   创建配置类API。
                  # coding: utf-8

                  import os
                  from huaweicloudsdkcore.auth.credentials import BasicCredentials
                  from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion
                  from huaweicloudsdkcore.exceptions import exceptions
                  from huaweicloudsdkdataartsstudio.v1 import *

                  if __name__ == "__main__":
                      # The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                      # In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment

<!-- PDF page 3368 -->

ak = os.environ["CLOUD_SDK_AK"]
                   sk = os.environ["CLOUD_SDK_SK"]
                   projectId = "{project_id}"

                   credentials = BasicCredentials(ak, sk, projectId)

                   client = DataArtsStudioClient.new_builder() \
                      .with_credentials(credentials) \
                      .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                      .build()

                   try:
                      request = CreateApiRequest()
                      listResponseParasDatasourceConfig = [
                          ApiResponsePara(
                             name="id_num",
                             field="id_num",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="",
                             example_value=""
                          ),
                          ApiResponsePara(
                             name="username",
                             field="username",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="",
                             example_value=""
                          )
                      ]
                      listBackendParasDatasourceConfig = [
                          ApiRequestPara(
                             name="a",
                             mapping="username",
                             condition="CONDITION_TYPE_EQ"
                          )
                      ]
                      datasourceConfigbody = DatasourceConfig(
                          type="DWS",
                          connection_name="yqp_dws",
                          connection_id="c68d84bd2d89420cb2458b4e06805ddf",
                          database="postgres",
                          datatable="dbadmin.test3",
                          table_id="NativeTable-c68d84bd2d89420cb2458b4e06805ddf-postgres-dbadmin-test3",
                          access_mode="SQL",
                          pagination="DEFAULT",
                          sql="",
                          backend_paras=listBackendParasDatasourceConfig,
                          response_paras=listResponseParasDatasourceConfig,
                          total_size_sql=""
                      )
                      listRequestParasbody = [
                          RequestPara(
                             name="a",
                             position="REQUEST_PARAMETER_POSITION_QUERY",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="1",
                             necessary=True,
                             example_value="1",
                             default_value="1",
                             support_null=False
                          ),
                          RequestPara(
                             name="b",
                             position="REQUEST_PARAMETER_POSITION_HEADER",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="1",
                             necessary=True,
                             example_value="1",
                             default_value="1",

<!-- PDF page 3369 -->

support_null=False
                          ),
                          RequestPara(
                             name="c",
                             position="REQUEST_PARAMETER_POSITION_BODY",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="1",
                             necessary=True,
                             example_value="1",
                             default_value="1",
                             support_null=False
                          ),
                          RequestPara(
                             name="p",
                             position="REQUEST_PARAMETER_POSITION_PATH",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="ok1",
                             necessary=True,
                             example_value="ok1",
                             default_value="ok1",
                             support_null=False
                          )
                       ]
                       request.body = Api(
                          datasource_config=datasourceConfigbody,
                          request_paras=listRequestParasbody,
                          data_mask_switch=False,
                          visibility="WORKSPACE",
                          request_type="REQUEST_TYPE_POST",
                          protocol="PROTOCOL_TYPE_HTTPS",
                          path="/pathrGW6riuO/{p}",
                          manager="user",
                          retention_period=1,
                          auth_type="APP",
                          api_type="API_SPECIFIC_TYPE_CONFIGURATION",
                          log_flag=True,
                          description="dws",
                          name="create_config_api",
                          catalog_id="0"
                       )
                       response = client.create_api(request)
                       print(response)
                    except exceptions.ClientRequestException as e:
                       print(e.status_code)
                       print(e.request_id)
                       print(e.error_code)
                       print(e.error_msg)
              ●   创建脚本类API。
                  # coding: utf-8

                  import os
                  from huaweicloudsdkcore.auth.credentials import BasicCredentials
                  from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion
                  from huaweicloudsdkcore.exceptions import exceptions
                  from huaweicloudsdkdataartsstudio.v1 import *

                  if __name__ == "__main__":
                      # The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                      # In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment
                      ak = os.environ["CLOUD_SDK_AK"]
                      sk = os.environ["CLOUD_SDK_SK"]
                      projectId = "{project_id}"

                    credentials = BasicCredentials(ak, sk, projectId)

<!-- PDF page 3370 -->

client = DataArtsStudioClient.new_builder() \
                      .with_credentials(credentials) \
                      .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                      .build()

                   try:
                      request = CreateApiRequest()
                      listBackendParasDatasourceConfig = [
                          ApiRequestPara(
                             name="a",
                             mapping="a",
                             condition="CONDITION_TYPE_EQ"
                          ),
                          ApiRequestPara(
                             name="b",
                             mapping="b",
                             condition="CONDITION_TYPE_EQ"
                          ),
                          ApiRequestPara(
                             name="c",
                             mapping="c",
                             condition="CONDITION_TYPE_EQ"
                          ),
                          ApiRequestPara(
                             name="p",
                             mapping="p",
                             condition="CONDITION_TYPE_EQ"
                          )
                      ]
                      datasourceConfigbody = DatasourceConfig(
                          type="DWS",
                          connection_name="yqp_dws",
                          connection_id="c68d84bd2d89420cb2458b4e06805ddf",
                          database="dls",
                          access_mode="SQL",
                          pagination="CUSTOM",
                          sql="c2VsZWN0IDMsNCw1",
                          backend_paras=listBackendParasDatasourceConfig,
                          total_size_sql=""
                      )
                      listRequestParasbody = [
                          RequestPara(
                             name="a",
                             position="REQUEST_PARAMETER_POSITION_QUERY",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="1",
                             necessary=True,
                             example_value="1",
                             default_value="1",
                             support_null=False
                          ),
                          RequestPara(
                             name="b",
                             position="REQUEST_PARAMETER_POSITION_HEADER",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="1",
                             necessary=True,
                             example_value="1",
                             default_value="1",
                             support_null=False
                          ),
                          RequestPara(
                             name="c",
                             position="REQUEST_PARAMETER_POSITION_BODY",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="1",
                             necessary=True,
                             example_value="1",
                             default_value="1",

<!-- PDF page 3371 -->

support_null=False
                          ),
                          RequestPara(
                             name="p",
                             position="REQUEST_PARAMETER_POSITION_PATH",
                             type="REQUEST_PARAMETER_TYPE_STRING",
                             description="ok1",
                             necessary=True,
                             example_value="ok1",
                             default_value="ok1",
                             support_null=False
                          )
                       ]
                       request.body = Api(
                          datasource_config=datasourceConfigbody,
                          request_paras=listRequestParasbody,
                          data_mask_switch=False,
                          visibility="WORKSPACE",
                          request_type="REQUEST_TYPE_POST",
                          protocol="PROTOCOL_TYPE_HTTPS",
                          path="/pathR7YL3xfN/{p}",
                          manager="user",
                          retention_period=1,
                          auth_type="APP",
                          api_type="API_SPECIFIC_TYPE_SCRIPT",
                          log_flag=True,
                          description="dws",
                          name="create_script_api",
                          catalog_id="0"
                       )
                       response = client.create_api(request)
                       print(response)
                    except exceptions.ClientRequestException as e:
                       print(e.status_code)
                       print(e.request_id)
                       print(e.error_code)
                       print(e.error_msg)
              ●   创建Mybatis类API。
                  # coding: utf-8

                  import os
                  from huaweicloudsdkcore.auth.credentials import BasicCredentials
                  from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion
                  from huaweicloudsdkcore.exceptions import exceptions
                  from huaweicloudsdkdataartsstudio.v1 import *

                  if __name__ == "__main__":
                      # The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                      # In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment
                      ak = os.environ["CLOUD_SDK_AK"]
                      sk = os.environ["CLOUD_SDK_SK"]
                      projectId = "{project_id}"

                    credentials = BasicCredentials(ak, sk, projectId)

                    client = DataArtsStudioClient.new_builder() \
                       .with_credentials(credentials) \
                       .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                       .build()

                    try:
                       request = CreateApiRequest()
                       datasourceConfigbody = DatasourceConfig(
                          type="DWS",
                          connection_name="yqp_dws",

<!-- PDF page 3372 -->

connection_id="c68d84bd2d89420cb2458b4e06805ddf",
                          database="dls",
                          access_mode="SQL",
                          pagination="CUSTOM",

                  sql="c2VsZWN0IDEKPGlmIHRlc3Q9InNzc3MgPT0gJzEnLnRvU3RyaW5nKCkiPiAgCiwyIAo8L2lmPg==",
                            total_size_sql=""
                        )
                        listRequestParasbody = [
                            RequestPara(
                               name="ssss",
                               position="REQUEST_PARAMETER_POSITION_QUERY",
                               type="REQUEST_PARAMETER_TYPE_STRING",
                               description="1",
                               necessary=True,
                               example_value="1",
                               default_value="1",
                               support_null=False
                            )
                        ]
                        request.body = Api(
                            datasource_config=datasourceConfigbody,
                            request_paras=listRequestParasbody,
                            data_mask_switch=False,
                            visibility="WORKSPACE",
                            request_type="REQUEST_TYPE_POST",
                            protocol="PROTOCOL_TYPE_HTTPS",
                            path="/pathR7YL3xfN",
                            manager="user",
                            retention_period=0,
                            auth_type="APP",
                            api_type="API_SPECIFIC_TYPE_MYBATIS",
                            log_flag=True,
                            description="desc",
                            name="create_mybatis_api",
                            catalog_id="0"
                        )
                        response = client.create_api(request)
                        print(response)
                     except exceptions.ClientRequestException as e:
                        print(e.status_code)
                        print(e.request_id)
                        print(e.error_code)
                        print(e.error_msg)

## Go
              ●   创建配置类API。
                  package main

                  import (
                    "fmt"
                    "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                    dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                    "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"
                    region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/region"
                  )

                  func main() {
                     // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                     // In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment
                     ak := os.Getenv("CLOUD_SDK_AK")
                     sk := os.Getenv("CLOUD_SDK_SK")
                     projectId := "{project_id}"

<!-- PDF page 3373 -->

auth := basic.NewCredentialsBuilder().
                     WithAk(ak).
                     WithSk(sk).
                     WithProjectId(projectId).
                     Build()

                   client := dataartsstudio.NewDataArtsStudioClient(
                      dataartsstudio.DataArtsStudioClientBuilder().
                         WithRegion(region.ValueOf("<YOUR REGION>")).
                         WithCredential(auth).
                         Build())

                    request := &model.CreateApiRequest{}
                    nameResponseParas:= "id_num"
                    fieldResponseParas:= "id_num"
                    typeResponseParas:= model.GetApiResponseParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                    descriptionResponseParas:= ""
                    exampleValueResponseParas:= ""
                    nameResponseParas1:= "username"
                    fieldResponseParas1:= "username"
                    typeResponseParas1:= model.GetApiResponseParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                    descriptionResponseParas1:= ""
                    exampleValueResponseParas1:= ""
                    var listResponseParasDatasourceConfig = []model.ApiResponsePara{
                       {
                           Name: &nameResponseParas,
                           Field: &fieldResponseParas,
                           Type: &typeResponseParas,
                           Description: &descriptionResponseParas,
                           ExampleValue: &exampleValueResponseParas,
                       },
                       {
                           Name: &nameResponseParas1,
                           Field: &fieldResponseParas1,
                           Type: &typeResponseParas1,
                           Description: &descriptionResponseParas1,
                           ExampleValue: &exampleValueResponseParas1,
                       },
                    }
                    nameBackendParas:= "a"
                    mappingBackendParas:= "username"
                    conditionBackendParas:= model.GetApiRequestParaConditionEnum().CONDITION_TYPE_EQ
                    var listBackendParasDatasourceConfig = []model.ApiRequestPara{
                       {
                           Name: &nameBackendParas,
                           Mapping: &mappingBackendParas,
                           Condition: &conditionBackendParas,
                       },
                    }
                    typeDatasourceConfig:= model.GetDatasourceConfigTypeEnum().DWS
                    connectionNameDatasourceConfig:= "yqp_dws"
                    connectionIdDatasourceConfig:= "c68d84bd2d89420cb2458b4e06805ddf"
                    databaseDatasourceConfig:= "postgres"
                    datatableDatasourceConfig:= "dbadmin.test3"
                    tableIdDatasourceConfig:= "NativeTable-c68d84bd2d89420cb2458b4e06805ddf-postgres-dbadmin-
                 test3"
                    accessModeDatasourceConfig:= model.GetDatasourceConfigAccessModeEnum().SQL
                    paginationDatasourceConfig:= model.GetDatasourceConfigPaginationEnum().DEFAULT
                    sqlDatasourceConfig:= ""
                    totalSizeSqlDatasourceConfig:= ""
                    datasourceConfigbody := &model.DatasourceConfig{
                       Type: &typeDatasourceConfig,
                       ConnectionName: &connectionNameDatasourceConfig,
                       ConnectionId: &connectionIdDatasourceConfig,
                       Database: &databaseDatasourceConfig,
                       Datatable: &datatableDatasourceConfig,
                       TableId: &tableIdDatasourceConfig,
                       AccessMode: &accessModeDatasourceConfig,
                       Pagination: &paginationDatasourceConfig,

<!-- PDF page 3374 -->

Sql: &sqlDatasourceConfig,
                       BackendParas: &listBackendParasDatasourceConfig,
                       ResponseParas: &listResponseParasDatasourceConfig,
                       TotalSizeSql: &totalSizeSqlDatasourceConfig,
                   }
                   nameRequestParas:= "a"
                   positionRequestParas:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_QUERY
                   typeRequestParas:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas:= "1"
                   necessaryRequestParas:= true
                   exampleValueRequestParas:= "1"
                   defaultValueRequestParas:= "1"
                   supportNullRequestParas:= false
                   nameRequestParas1:= "b"
                   positionRequestParas1:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_HEADER
                   typeRequestParas1:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas1:= "1"
                   necessaryRequestParas1:= true
                   exampleValueRequestParas1:= "1"
                   defaultValueRequestParas1:= "1"
                   supportNullRequestParas1:= false
                   nameRequestParas2:= "c"
                   positionRequestParas2:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_BODY
                   typeRequestParas2:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas2:= "1"
                   necessaryRequestParas2:= true
                   exampleValueRequestParas2:= "1"
                   defaultValueRequestParas2:= "1"
                   supportNullRequestParas2:= false
                   nameRequestParas3:= "p"
                   positionRequestParas3:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_PATH
                   typeRequestParas3:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas3:= "ok1"
                   necessaryRequestParas3:= true
                   exampleValueRequestParas3:= "ok1"
                   defaultValueRequestParas3:= "ok1"
                   supportNullRequestParas3:= false
                   var listRequestParasbody = []model.RequestPara{
                      {
                          Name: &nameRequestParas,
                          Position: &positionRequestParas,
                          Type: &typeRequestParas,
                          Description: &descriptionRequestParas,
                          Necessary: &necessaryRequestParas,
                          ExampleValue: &exampleValueRequestParas,
                          DefaultValue: &defaultValueRequestParas,
                          SupportNull: &supportNullRequestParas,
                      },
                      {
                          Name: &nameRequestParas1,
                          Position: &positionRequestParas1,
                          Type: &typeRequestParas1,
                          Description: &descriptionRequestParas1,
                          Necessary: &necessaryRequestParas1,
                          ExampleValue: &exampleValueRequestParas1,
                          DefaultValue: &defaultValueRequestParas1,
                          SupportNull: &supportNullRequestParas1,
                      },
                      {
                          Name: &nameRequestParas2,
                          Position: &positionRequestParas2,
                          Type: &typeRequestParas2,
                          Description: &descriptionRequestParas2,
                          Necessary: &necessaryRequestParas2,
                          ExampleValue: &exampleValueRequestParas2,

<!-- PDF page 3375 -->

DefaultValue: &defaultValueRequestParas2,
                             SupportNull: &supportNullRequestParas2,
                        },
                        {
                             Name: &nameRequestParas3,
                             Position: &positionRequestParas3,
                             Type: &typeRequestParas3,
                             Description: &descriptionRequestParas3,
                             Necessary: &necessaryRequestParas3,
                             ExampleValue: &exampleValueRequestParas3,
                             DefaultValue: &defaultValueRequestParas3,
                             SupportNull: &supportNullRequestParas3,
                          },
                      }
                      dataMaskSwitchApi:= false
                      visibilityApi:= model.GetApiVisibilityEnum().WORKSPACE
                      requestTypeApi:= model.GetApiRequestTypeEnum().REQUEST_TYPE_POST
                      protocolApi:= model.GetApiProtocolEnum().PROTOCOL_TYPE_HTTPS
                      pathApi:= "/pathrGW6riuO/{p}"
                      managerApi:= "user"
                      retentionPeriodApi:= int32(1)
                      authTypeApi:= model.GetApiAuthTypeEnum().APP
                      apiTypeApi:= model.GetApiApiTypeEnum().API_SPECIFIC_TYPE_CONFIGURATION
                      logFlagApi:= true
                      descriptionApi:= "dws"
                      nameApi:= "create_config_api"
                      catalogIdApi:= "0"
                      request.Body = &model.Api{
                          DatasourceConfig: datasourceConfigbody,
                          RequestParas: &listRequestParasbody,
                          DataMaskSwitch: &dataMaskSwitchApi,
                          Visibility: &visibilityApi,
                          RequestType: &requestTypeApi,
                          Protocol: &protocolApi,
                          Path: &pathApi,
                          Manager: &managerApi,
                          RetentionPeriod: &retentionPeriodApi,
                          AuthType: &authTypeApi,
                          ApiType: &apiTypeApi,
                          LogFlag: &logFlagApi,
                          Description: &descriptionApi,
                          Name: &nameApi,
                          CatalogId: &catalogIdApi,
                      }
                      response, err := client.CreateApi(request)
                      if err == nil {
                          fmt.Printf("%+v\n", response)
                      } else {
                          fmt.Println(err)
                      }
                  }
              ●   创建脚本类API。
                  package main

                  import (
                    "fmt"
                    "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                    dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                    "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"
                    region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/region"
                  )

                  func main() {
                     // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                     // In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment

<!-- PDF page 3376 -->

ak := os.Getenv("CLOUD_SDK_AK")
                   sk := os.Getenv("CLOUD_SDK_SK")
                   projectId := "{project_id}"

                   auth := basic.NewCredentialsBuilder().
                     WithAk(ak).
                     WithSk(sk).
                     WithProjectId(projectId).
                     Build()

                   client := dataartsstudio.NewDataArtsStudioClient(
                      dataartsstudio.DataArtsStudioClientBuilder().
                         WithRegion(region.ValueOf("<YOUR REGION>")).
                         WithCredential(auth).
                         Build())

                   request := &model.CreateApiRequest{}
                   nameBackendParas:= "a"
                   mappingBackendParas:= "a"
                   conditionBackendParas:= model.GetApiRequestParaConditionEnum().CONDITION_TYPE_EQ
                   nameBackendParas1:= "b"
                   mappingBackendParas1:= "b"
                   conditionBackendParas1:= model.GetApiRequestParaConditionEnum().CONDITION_TYPE_EQ
                   nameBackendParas2:= "c"
                   mappingBackendParas2:= "c"
                   conditionBackendParas2:= model.GetApiRequestParaConditionEnum().CONDITION_TYPE_EQ
                   nameBackendParas3:= "p"
                   mappingBackendParas3:= "p"
                   conditionBackendParas3:= model.GetApiRequestParaConditionEnum().CONDITION_TYPE_EQ
                   var listBackendParasDatasourceConfig = []model.ApiRequestPara{
                      {
                          Name: &nameBackendParas,
                          Mapping: &mappingBackendParas,
                          Condition: &conditionBackendParas,
                      },
                      {
                          Name: &nameBackendParas1,
                          Mapping: &mappingBackendParas1,
                          Condition: &conditionBackendParas1,
                      },
                      {
                          Name: &nameBackendParas2,
                          Mapping: &mappingBackendParas2,
                          Condition: &conditionBackendParas2,
                      },
                      {
                          Name: &nameBackendParas3,
                          Mapping: &mappingBackendParas3,
                          Condition: &conditionBackendParas3,
                      },
                   }
                   typeDatasourceConfig:= model.GetDatasourceConfigTypeEnum().DWS
                   connectionNameDatasourceConfig:= "yqp_dws"
                   connectionIdDatasourceConfig:= "c68d84bd2d89420cb2458b4e06805ddf"
                   databaseDatasourceConfig:= "dls"
                   accessModeDatasourceConfig:= model.GetDatasourceConfigAccessModeEnum().SQL
                   paginationDatasourceConfig:= model.GetDatasourceConfigPaginationEnum().CUSTOM
                   sqlDatasourceConfig:= "c2VsZWN0IDMsNCw1"
                   totalSizeSqlDatasourceConfig:= ""
                   datasourceConfigbody := &model.DatasourceConfig{
                      Type: &typeDatasourceConfig,
                      ConnectionName: &connectionNameDatasourceConfig,
                      ConnectionId: &connectionIdDatasourceConfig,
                      Database: &databaseDatasourceConfig,
                      AccessMode: &accessModeDatasourceConfig,
                      Pagination: &paginationDatasourceConfig,
                      Sql: &sqlDatasourceConfig,
                      BackendParas: &listBackendParasDatasourceConfig,
                      TotalSizeSql: &totalSizeSqlDatasourceConfig,

<!-- PDF page 3377 -->

}
                   nameRequestParas:= "a"
                   positionRequestParas:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_QUERY
                   typeRequestParas:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas:= "1"
                   necessaryRequestParas:= true
                   exampleValueRequestParas:= "1"
                   defaultValueRequestParas:= "1"
                   supportNullRequestParas:= false
                   nameRequestParas1:= "b"
                   positionRequestParas1:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_HEADER
                   typeRequestParas1:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas1:= "1"
                   necessaryRequestParas1:= true
                   exampleValueRequestParas1:= "1"
                   defaultValueRequestParas1:= "1"
                   supportNullRequestParas1:= false
                   nameRequestParas2:= "c"
                   positionRequestParas2:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_BODY
                   typeRequestParas2:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas2:= "1"
                   necessaryRequestParas2:= true
                   exampleValueRequestParas2:= "1"
                   defaultValueRequestParas2:= "1"
                   supportNullRequestParas2:= false
                   nameRequestParas3:= "p"
                   positionRequestParas3:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_PATH
                   typeRequestParas3:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                   descriptionRequestParas3:= "ok1"
                   necessaryRequestParas3:= true
                   exampleValueRequestParas3:= "ok1"
                   defaultValueRequestParas3:= "ok1"
                   supportNullRequestParas3:= false
                   var listRequestParasbody = []model.RequestPara{
                      {
                          Name: &nameRequestParas,
                          Position: &positionRequestParas,
                          Type: &typeRequestParas,
                          Description: &descriptionRequestParas,
                          Necessary: &necessaryRequestParas,
                          ExampleValue: &exampleValueRequestParas,
                          DefaultValue: &defaultValueRequestParas,
                          SupportNull: &supportNullRequestParas,
                      },
                      {
                          Name: &nameRequestParas1,
                          Position: &positionRequestParas1,
                          Type: &typeRequestParas1,
                          Description: &descriptionRequestParas1,
                          Necessary: &necessaryRequestParas1,
                          ExampleValue: &exampleValueRequestParas1,
                          DefaultValue: &defaultValueRequestParas1,
                          SupportNull: &supportNullRequestParas1,
                      },
                      {
                          Name: &nameRequestParas2,
                          Position: &positionRequestParas2,
                          Type: &typeRequestParas2,
                          Description: &descriptionRequestParas2,
                          Necessary: &necessaryRequestParas2,
                          ExampleValue: &exampleValueRequestParas2,
                          DefaultValue: &defaultValueRequestParas2,
                          SupportNull: &supportNullRequestParas2,
                      },
                      {

<!-- PDF page 3378 -->

Name: &nameRequestParas3,
                          Position: &positionRequestParas3,
                          Type: &typeRequestParas3,
                          Description: &descriptionRequestParas3,
                          Necessary: &necessaryRequestParas3,
                          ExampleValue: &exampleValueRequestParas3,
                          DefaultValue: &defaultValueRequestParas3,
                          SupportNull: &supportNullRequestParas3,
                          },
                      }
                      dataMaskSwitchApi:= false
                      visibilityApi:= model.GetApiVisibilityEnum().WORKSPACE
                      requestTypeApi:= model.GetApiRequestTypeEnum().REQUEST_TYPE_POST
                      protocolApi:= model.GetApiProtocolEnum().PROTOCOL_TYPE_HTTPS
                      pathApi:= "/pathR7YL3xfN/{p}"
                      managerApi:= "user"
                      retentionPeriodApi:= int32(1)
                      authTypeApi:= model.GetApiAuthTypeEnum().APP
                      apiTypeApi:= model.GetApiApiTypeEnum().API_SPECIFIC_TYPE_SCRIPT
                      logFlagApi:= true
                      descriptionApi:= "dws"
                      nameApi:= "create_script_api"
                      catalogIdApi:= "0"
                      request.Body = &model.Api{
                          DatasourceConfig: datasourceConfigbody,
                          RequestParas: &listRequestParasbody,
                          DataMaskSwitch: &dataMaskSwitchApi,
                          Visibility: &visibilityApi,
                          RequestType: &requestTypeApi,
                          Protocol: &protocolApi,
                          Path: &pathApi,
                          Manager: &managerApi,
                          RetentionPeriod: &retentionPeriodApi,
                          AuthType: &authTypeApi,
                          ApiType: &apiTypeApi,
                          LogFlag: &logFlagApi,
                          Description: &descriptionApi,
                          Name: &nameApi,
                          CatalogId: &catalogIdApi,
                      }
                      response, err := client.CreateApi(request)
                      if err == nil {
                          fmt.Printf("%+v\n", response)
                      } else {
                          fmt.Println(err)
                      }
                  }
              ●   创建Mybatis类API。
                  package main

                  import (
                    "fmt"
                    "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                    dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                    "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"
                    region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/region"
                  )

                  func main() {
                     // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
                  security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
                  environment variables and decrypted during use to ensure security.
                     // In this example, AK and SK are stored in environment variables for authentication. Before
                  running this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local
                  environment
                     ak := os.Getenv("CLOUD_SDK_AK")
                     sk := os.Getenv("CLOUD_SDK_SK")
                     projectId := "{project_id}"

<!-- PDF page 3379 -->

auth := basic.NewCredentialsBuilder().
                     WithAk(ak).
                     WithSk(sk).
                     WithProjectId(projectId).
                     Build()

                   client := dataartsstudio.NewDataArtsStudioClient(
                      dataartsstudio.DataArtsStudioClientBuilder().
                         WithRegion(region.ValueOf("<YOUR REGION>")).
                         WithCredential(auth).
                         Build())

                    request := &model.CreateApiRequest{}
                    typeDatasourceConfig:= model.GetDatasourceConfigTypeEnum().DWS
                    connectionNameDatasourceConfig:= "yqp_dws"
                    connectionIdDatasourceConfig:= "c68d84bd2d89420cb2458b4e06805ddf"
                    databaseDatasourceConfig:= "dls"
                    accessModeDatasourceConfig:= model.GetDatasourceConfigAccessModeEnum().SQL
                    paginationDatasourceConfig:= model.GetDatasourceConfigPaginationEnum().CUSTOM
                    sqlDatasourceConfig:=
                 "c2VsZWN0IDEKPGlmIHRlc3Q9InNzc3MgPT0gJzEnLnRvU3RyaW5nKCkiPiAgCiwyIAo8L2lmPg=="
                    totalSizeSqlDatasourceConfig:= ""
                    datasourceConfigbody := &model.DatasourceConfig{
                       Type: &typeDatasourceConfig,
                       ConnectionName: &connectionNameDatasourceConfig,
                       ConnectionId: &connectionIdDatasourceConfig,
                       Database: &databaseDatasourceConfig,
                       AccessMode: &accessModeDatasourceConfig,
                       Pagination: &paginationDatasourceConfig,
                       Sql: &sqlDatasourceConfig,
                       TotalSizeSql: &totalSizeSqlDatasourceConfig,
                    }
                    nameRequestParas:= "ssss"
                    positionRequestParas:=
                 model.GetRequestParaPositionEnum().REQUEST_PARAMETER_POSITION_QUERY
                    typeRequestParas:= model.GetRequestParaTypeEnum().REQUEST_PARAMETER_TYPE_STRING
                    descriptionRequestParas:= "1"
                    necessaryRequestParas:= true
                    exampleValueRequestParas:= "1"
                    defaultValueRequestParas:= "1"
                    supportNullRequestParas:= false
                    var listRequestParasbody = []model.RequestPara{
                       {
                           Name: &nameRequestParas,
                           Position: &positionRequestParas,
                           Type: &typeRequestParas,
                           Description: &descriptionRequestParas,
                           Necessary: &necessaryRequestParas,
                           ExampleValue: &exampleValueRequestParas,
                           DefaultValue: &defaultValueRequestParas,
                           SupportNull: &supportNullRequestParas,
                       },
                    }
                    dataMaskSwitchApi:= false
                    visibilityApi:= model.GetApiVisibilityEnum().WORKSPACE
                    requestTypeApi:= model.GetApiRequestTypeEnum().REQUEST_TYPE_POST
                    protocolApi:= model.GetApiProtocolEnum().PROTOCOL_TYPE_HTTPS
                    pathApi:= "/pathR7YL3xfN"
                    managerApi:= "user"
                    retentionPeriodApi:= int32(0)
                    authTypeApi:= model.GetApiAuthTypeEnum().APP
                    apiTypeApi:= model.GetApiApiTypeEnum().API_SPECIFIC_TYPE_MYBATIS
                    logFlagApi:= true
                    descriptionApi:= "desc"
                    nameApi:= "create_mybatis_api"
                    catalogIdApi:= "0"
                    request.Body = &model.Api{
                       DatasourceConfig: datasourceConfigbody,
                       RequestParas: &listRequestParasbody,

<!-- PDF page 3380 -->

DataMaskSwitch: &dataMaskSwitchApi,
                        Visibility: &visibilityApi,
                        RequestType: &requestTypeApi,
                        Protocol: &protocolApi,
                        Path: &pathApi,
                        Manager: &managerApi,
                        RetentionPeriod: &retentionPeriodApi,
                        AuthType: &authTypeApi,
                        ApiType: &apiTypeApi,
                        LogFlag: &logFlagApi,
                        Description: &descriptionApi,
                        Name: &nameApi,
                        CatalogId: &catalogIdApi,
                      }
                      response, err := client.CreateApi(request)
                      if err == nil {
                          fmt.Printf("%+v\n", response)
                      } else {
                          fmt.Println(err)
                      }
                  }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码             描述

               200             Success。

               400             BadRequest。
