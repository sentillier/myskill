---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "审批管理接口"
operation_id: "SearchApprovals"
method: "GET"
path: "/v2/{project_id}/design/approvals"
risk_level: "read"
deprecated: false
source_pages: [1206, 1207, 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1215, 1216, 1217, 1218, 1219]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.8.1 获取审批单 - SearchApprovals

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1206 -->

## 功能介绍
              获取审批单。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/approvals

**表 8-359 路径参数**
               参数              是否必选            参数类型     描述

               project_id      是               String   项目ID，获取方法请参见项目ID
                                                        和账号ID。

<!-- PDF page 1207 -->

**表 8-360 Query 参数**

               参数              是否必选       参数类型     描述

               biz_id          否          String   业务定义ID，ID字符串。

               name            否          String   按名称或编码模糊查询。

               create_by       否          String   按创建者查询。

               approver        否          String   按审核人查询。

               approval_stat   否          String   审批单状态。
               us                                  枚举值：
                                                   ● DEVELOPING: 待审批
                                                   ● FINISHED: 已审批

               approval_stat   否          String   审批单状态。
               us_detail                           枚举值：
                                                   ● DEVELOPING: 待审批
                                                   ● APPROVED: 审批通过
                                                   ● REJECT: 审批驳回

               approval_type   否          String   业务审核类型。
                                                   枚举值：
                                                   ● PUBLISH: 发布
                                                   ● OFFLINE: 下线

               biz_type        否          String   按业务类型查询，可选业务类型
                                                   有：ATOMIC_INDEX（原子指
                                                   标）、DERIVATIVE_INDEX（衍
                                                   生指标）、DIMENSION（维
                                                   度）、TIME_CONDITION（时
                                                   间限定）、
                                                   DIMENSION_LOGIC_TABLE
                                                   （维度表）、
                                                   FACT_LOGIC_TABLE（事实
                                                   表）、
                                                   AGGREGATION_LOGIC_TABLE
                                                   （汇总表）、TABLE_MODEL
                                                   （关系建模表）、CODE_TABLE
                                                   （码表）、
                                                   STANDARD_ELEMENT）（数据
                                                   标准）、BIZ_METRIC（业务指
                                                   标）、COMPOUND_METRIC
                                                   （复合指标）、SUBJECT（主
                                                   题）、ATOMIC_METRIC（原子
                                                   指标（新））、
                                                   DERIVED_METRIC（衍生指标
                                                   （新））、
                                                   COMPOSITE_METRIC（复合指
                                                   标（新））。

<!-- PDF page 1208 -->

参数             是否必选       参数类型      描述

               begin_time     否          String    时间过滤左边界，与end_time
                                                   一起使用，只支持时间范围过
                                                   滤，单边过滤无效。格式遵循
                                                   RFC3339，精确到秒，UTC时
                                                   区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               end_time       否          String    时间过滤右边界，与begin_time
                                                   一起使用只支持时间范围过滤，
                                                   单边过滤无效。格式遵循
                                                   RFC3339，精确到秒，UTC时
                                                   区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               limit          否          Integer   每页查询条数，即查询Y条数
                                                   据。默认值50，取值范围
                                                   [1,100]。

               offset         否          Integer   查询起始坐标，即跳过X条数
                                                   据，仅支持0或limit的整数倍，
                                                   不满足则向下取整，默认值0。

## 请求参数

**表 8-361 请求 Header 参数**
               参数             是否必选       参数类型      描述

               X-Auth-Token   是          String    IAM Token，通过调用IAM服务
                                                   获取用户Token接口获取（响应
                                                   消息头中X-Subject-Token的
                                                   值）
                                                   使用Token认证时必选。

               workspace      是          String    工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

               X-Project-Id   否          String    项目ID，获取方法请参见项目ID
                                                   和账号ID。
                                                   多project场景采用AK/SK认证的
                                                   接口请求，则该字段必选。

               Content-Type   否          String    默认值：application/
                                                   json;charset=UTF-8
                                                   可选，有Body体的情况下必
                                                   选，没有Body体则无需填写和
                                                   校验。

<!-- PDF page 1209 -->

## 响应参数
              状态码：200

**表 8-362 响应 Body 参数**
               参数                  参数类型           描述

               data                data object    data，统一的返回结果的最外层数据结
                                                  构。

**表 8-363 data**
               参数                  参数类型           描述

               value               value object   value，统一的返回结果的外层数据结
                                                  构。

**表 8-364 value**
               参数                  参数类型           描述

               total               Integer        总量。

               records             Array of       查询到的审批单对象（ApprovalVO）数
                                   ApprovalVO     组。
                                   objects

**表 8-365 ApprovalVO**
               参数                  参数类型           描述

               id                  String         审批单ID，ID字符串。

               tenant_id           String         项目ID，获取方式参考接口路径参数
                                                  “project_id”。

               name_ch             String         业务中文名。

               name_en             String         业务英文名。

               biz_id              String         业务ID，ID字符串。

<!-- PDF page 1210 -->

参数         参数类型       描述

               biz_type   String     业务实体类型。
                                     枚举值：
                                     ● AGGREGATION_LOGIC_TABLE: 汇总
                                       表
                                     ● ATOMIC_INDEX: 原子指标
                                     ● ATOMIC_METRIC: 原子指标（新）
                                     ● BIZ_CATALOG: 流程架构目录
                                     ● BIZ_METRIC: 业务指标
                                     ● CODE_TABLE: 码表
                                     ● COMMON_CONDITION: 通用限定
                                     ● COMPOSITE_METRIC: 复合指标
                                       （新）
                                     ● COMPOUND_METRIC: 复合指标
                                     ● CONDITION_GROUP: 限定分组
                                     ● DEGENERATE_DIMENSION: 退化维
                                       度
                                     ● DERIVATIVE_INDEX: 衍生指标
                                     ● DERIVED_METRIC: 衍生指标（新）
                                     ● DIMENSION: 维度
                                     ● DIMENSION_ATTRIBUTE: 维度属性
                                     ● DIMENSION_HIERARCHIES: 维度层
                                       级
                                     ● DIMENSION_LOGIC_TABLE: 维度表
                                     ● DIMENSION_TABLE_ATTRIBUTE: 维
                                       度属性
                                     ● DIRECTORY: 目录
                                     ● FACT_ATTRIBUTE: 事实表属性
                                     ● FACT_DIMENSION: 事实表维度
                                     ● FACT_LOGIC_TABLE: 事实表
                                     ● FACT_MEASURE: 事实表度量
                                     ● FUNCTION: 函数
                                     ● INFO_ARCH: 信息架构（批量修改主
                                       题使用）
                                     ● MODEL: 模型
                                     ● QUALITY_RULE: 质量规则
                                     ● SECRECY_LEVEL: 密级
                                     ● STANDARD_ELEMENT: 数据标准
                                     ● STANDARD_ELEMENT_TEMPLATE:
                                       数据标准模板

<!-- PDF page 1211 -->

参数                参数类型       描述

                                            ● SUBJECT: 主题
                                            ● SUMMARY_DIMENSION_ATTRIBUT
                                              E: 汇总表维度属性
                                            ● SUMMARY_INDEX: 汇总表指标属性
                                            ● SUMMARY_TIME: 汇总表时间周期属
                                              性
                                            ● TABLE_MODEL: 关系模型（逻辑模
                                              型/物理模型）
                                            ● TABLE_MODEL_ATTRIBUTE: 关系模
                                              型属性（逻辑模型/物理模型）
                                            ● TABLE_MODEL_LOGIC: 逻辑实体
                                            ● TABLE_TYPE: 表类型
                                            ● TAG: 标签
                                            ● TIME_CONDITION: 时间限定

               biz_info          String     序列化之后的业务详情，类型是string。

               biz_info_obj      Object     业务详情，类型是object。

               biz_version       Integer    业务版本。

               biz_status        String     实体的发布状态，只读，创建和更新时
                                            无需填写。
                                            枚举值：
                                            ● DRAFT: 草稿
                                            ● PUBLISH_DEVELOPING: 发布待审核
                                            ● PUBLISHED: 已发布
                                            ● OFFLINE_DEVELOPING: 下线待审核
                                            ● OFFLINE: 已下线
                                            ● REJECT: 已驳回

               approval_status   String     业务审批状态，只读。
                                            枚举值：
                                            ● DEVELOPING: 审核中
                                            ● APPROVED: 审核通过
                                            ● REJECT: 审核驳回
                                            ● WITHDREW: 审核撤销

               approval_type     String     业务审核类型。
                                            枚举值：
                                            ● PUBLISH: 发布
                                            ● OFFLINE: 下线

               submit_time       String     提交时间。

<!-- PDF page 1212 -->

参数               参数类型       描述

               create_by        String     创建者。

               l1               String     主题域分组中文名，只读，创建和更新
                                           时无需填写。

               l2               String     主题域中文名，只读，创建和更新时无
                                           需填写。

               l3               String     业务对象中文名，只读，创建和更新时
                                           无需填写。

               approval_time    String     审核时间。

               approver         String     审核人。

               email            String     审核人邮箱。

               msg              String     审核信息。

               directory_path   String     目录树。

              状态码：400

**表 8-366 响应 Body 参数**
               参数               参数类型       描述

               error_code       String     错误码，如DS.6000，请求处理失败。

               error_msg        String     错误信息。

               data             Object     返回的数据信息。

              状态码：401

**表 8-367 响应 Body 参数**
               参数               参数类型       描述

               error_code       String     错误码，如DS.6000，请求处理失败。

               error_msg        String     错误信息。

               data             Object     返回的数据信息。

              状态码：403

<!-- PDF page 1213 -->

**表 8-368 响应 Body 参数**

                  参数                      参数类型                     描述

                  error_code              String                   错误码，如DS.6000，请求处理失败。

                  error_msg               String                   错误信息。

                  data                    Object                   返回的数据信息。

              状态码：404

**表 8-369 响应 Body 参数**

                  参数                      参数类型                     描述

                  error_code              String                   错误码，如DS.6000，请求处理失败。

                  error_msg               String                   错误信息。

                  data                    Object                   返回的数据信息。

## 请求示例
              分页查询状态为审批中的审批单信息。
              GET https://{endpoint}/v2/{project_id}/design/approvals?
              offset=1&limit=10&approval_status=DEVELOPING&is_approval_time=false

## 响应示例
              状态码：200
              Success，返回data数据是ApprovalVO数组，以及总数。
              {
                  "data" : {
                   "value" : {
                    "total" : 1,
                    "records" : [ {
                      "id" : "1230929439261609984",
                      "tenant_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "name_ch" : "test_0408",
                      "name_en" : "test_0408",
                      "biz_id" : "1226923406239399936",
                      "biz_type" : "TABLE_MODEL",
                      "biz_info" : "{}",
                      "biz_info_obj" : {
                        "id" : "1226923406239399936",
                        "model_id" : "1183882892003127296",
                        "parent_table_id" : null,
                        "parent_table_name" : null,
                        "parent_table_code" : null,
                        "related_logic_table_id" : null,
                        "related_logic_table_name" : null,
                        "related_logic_table_model_id" : null,
                        "related_logic_table_model_name" : null,
                        "model" : null,

<!-- PDF page 1214 -->

"data_format" : "Parquet",
                      "obs_bucket" : null,
                      "obs_location" : null,
                      "configs" : "{}",
                      "table_type" : "DWS_ROW",
                      "owner" : "",
                      "tb_name" : "test_0408",
                      "dw_id" : "d2d09df46d5745ceaa0702c9245852fa",
                      "db_name" : null,
                      "queue_name" : null,
                      "schema" : null,
                      "extend_info" : "{\"compression\":\"NO\",\"dirtyOutDatabase\":\"\",\"dirtyOutPrefix
              \":\"\",\"dirtyOutSuffix\":\"\",\"dirtyOutSwitch\":\"false\",\"distribute\":\"HASH\"}",
                      "tb_guid" : null,
                      "tb_id" : null,
                      "logic_tb_name" : "test_0408",
                      "logic_tb_guid" : "",
                      "description" : "无",
                      "status" : "DRAFT",
                      "logic_tb_id" : null,
                      "biz_catalog_id" : "1193142949320474624",
                      "catalog_path" : null,
                      "create_by" : "test_user",
                      "update_by" : "test_user",
                      "create_time" : "2024-04-08T15:55:35+08:00",
                      "update_time" : "2024-04-17T16:20:47+08:00",
                      "tags" : [ ],
                      "approval_info" : null,
                      "new_biz" : null,
                      "attributes" : [ {
                        "id" : "1226923406327480320",
                        "name_en" : "aa",
                        "name_ch" : "aa",
                        "description" : "",
                        "obs_location" : null,
                        "create_by" : null,
                        "update_by" : null,
                        "data_type" : "BIGINT",
                        "domain_type" : "NUMBER",
                        "data_type_extend" : "",
                        "is_primary_key" : false,
                        "is_partition_key" : false,
                        "is_foreign_key" : false,
                        "extend_field" : false,
                        "not_null" : false,
                        "ordinal" : 1,
                        "table_model_id" : null,
                        "create_time" : "2024-04-08T15:55:35+08:00",
                        "update_time" : "2024-04-17T16:20:47+08:00",
                        "tags" : [ ],
                        "secrecy_levels" : [ ],
                        "stand_row_id" : null,
                        "stand_row_name" : null,
                        "quality_infos" : null,
                        "alias" : "",
                        "self_defined_fields" : [ {
                          "fd_name_ch" : "aa",
                          "fd_name_en" : "aa",
                          "not_null" : false,
                          "fd_value" : ""
                        }, {
                          "fd_name_ch" : "bb",
                          "fd_name_en" : "bb",
                          "not_null" : false,
                          "fd_value" : ""
                        } ],
                        "code" : "",
                        "related_logic_attr_id" : null,
                        "related_logic_attr_name" : null,

<!-- PDF page 1215 -->

"related_logic_attr_name_en" : null
                  }, {
                    "id" : "1226923406327480321",
                    "name_en" : "bb",
                    "name_ch" : "bb",
                    "description" : "",
                    "obs_location" : null,
                    "create_by" : null,
                    "update_by" : null,
                    "data_type" : "BIGINT",
                    "domain_type" : "NUMBER",
                    "data_type_extend" : "",
                    "is_primary_key" : false,
                    "is_partition_key" : false,
                    "is_foreign_key" : false,
                    "extend_field" : false,
                    "not_null" : false,
                    "ordinal" : 2,
                    "table_model_id" : null,
                    "create_time" : "2024-04-08T15:55:35+08:00",
                    "update_time" : "2024-04-17T16:20:47+08:00",
                    "tags" : [ ],
                    "secrecy_levels" : [ ],
                    "stand_row_id" : null,
                    "stand_row_name" : null,
                    "quality_infos" : null,
                    "alias" : "",
                    "self_defined_fields" : [ {
                      "fd_name_ch" : "aa",
                      "fd_name_en" : "aa",
                      "not_null" : false,
                      "fd_value" : ""
                    }, {
                      "fd_name_ch" : "bb",
                      "fd_name_en" : "bb",
                      "not_null" : false,
                      "fd_value" : ""
                    } ],
                    "code" : "",
                    "related_logic_attr_id" : null,
                    "related_logic_attr_name" : null,
                    "related_logic_attr_name_en" : null
                  } ],
                  "mappings" : null,
                  "relations" : [ ],
                  "dw_type" : "DWS",
                  "dw_name" : null,
                  "l1" : null,
                  "l2" : null,
                  "l3" : null,
                  "l1_id" : null,
                  "l2_id" : null,
                  "l3_id" : "1193142949320474624",
                  "partition_conf" : null,
                  "dlf_task_id" : null,
                  "use_recently_partition" : false,
                  "reversed" : null,
                  "dirty_out_switch" : false,
                  "dirty_out_database" : "",
                  "dirty_out_prefix" : "",
                  "dirty_out_suffix" : "",
                  "quality_owner" : null,
                  "quality_id" : null,
                  "distribute" : "HASH",
                  "distribute_column" : null,
                  "compression" : "NO",
                  "pre_combine_field" : null,
                  "is_partition" : false,
                  "physical_table" : "CREATE_FAILED",

<!-- PDF page 1216 -->

"dev_physical_table" : "NO_NEED",
                             "technical_asset" : "CREATE_FAILED",
                             "business_asset" : "CREATE_SUCCESS",
                             "meta_data_link" : "UPDATE_FAILED",
                             "data_quality" : "NO_NEED",
                             "summary_status" : "SUMMARY_FAILED",
                             "dev_version" : null,
                             "prod_version" : null,
                             "dev_version_name" : null,
                             "prod_version_name" : null,
                             "env_type" : "PROD_TYPE",
                             "alias" : null,
                             "self_defined_fields" : [ {
                               "fd_name_ch" : "自定义项1",
                               "fd_name_en" : "selfDefine1",
                               "not_null" : false,
                               "fd_value" : ""
                             }, {
                               "fd_name_ch" : "自定义项2",
                               "fd_name_en" : "selfDefine2",
                               "not_null" : true,
                               "fd_value" : "aaa"
                             } ],
                             "code" : null,
                             "has_related_physical_table" : false,
                             "has_related_logic_table" : false
                           },
                           "biz_version" : 0,
                           "biz_status" : "PUBLISH_DEVELOPING",
                           "approval_status" : "DEVELOPING",
                           "approval_type" : "PUBLISH",
                           "submit_time" : "2024-04-19T17:14:08+08:00",
                           "create_by" : "test_user",
                           "l1" : "test_import",
                           "l2" : null,
                           "l3" : null,
                           "approval_time" : "2024-04-19T17:14:08+08:00",
                           "approver" : "test_user",
                           "email" : null,
                           "msg" : null,
                           "directory_path" : null
                          }]
                      }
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

<!-- PDF page 1217 -->

"error_msg" : "The user does not have permission to call this API."
              }

              状态码：404
              Not Found
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The User Request API does not exist."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class SearchApprovalsSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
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
                       SearchApprovalsRequest request = new SearchApprovalsRequest();
                       try {
                          SearchApprovalsResponse response = client.searchApprovals(request);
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

<!-- PDF page 1218 -->

## Python
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkdataartsstudio.v1 import *

              if __name__ == "__main__":
                  # The AK and SK used for authentication are hard-coded or stored in plaintext, which has great security
              risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or environment
              variables and decrypted during use to ensure security.
                  # In this example, AK and SK are stored in environment variables for authentication. Before running this
              example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                  ak = os.environ["CLOUD_SDK_AK"]
                  sk = os.environ["CLOUD_SDK_SK"]
                  projectId = "{project_id}"

                credentials = BasicCredentials(ak, sk, projectId)

                client = DataArtsStudioClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = SearchApprovalsRequest()
                   response = client.search_approvals(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/region"
              )

              func main() {
                 // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great security
              risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or environment
              variables and decrypted during use to ensure security.
                 // In this example, AK and SK are stored in environment variables for authentication. Before running this
              example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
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

<!-- PDF page 1219 -->

Build())

                  request := &model.SearchApprovalsRequest{}
                  response, err := client.SearchApprovals(request)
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
                  状态码              描述

                  200              Success，返回data数据是ApprovalVO数组，以及总数。

                  400              BadRequest

                  401              Unauthorized

                  403              Forbidden

                  404              Not Found
