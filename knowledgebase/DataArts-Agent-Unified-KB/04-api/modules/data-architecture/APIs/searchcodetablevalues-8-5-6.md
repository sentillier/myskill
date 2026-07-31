---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "码表管理接口"
operation_id: "SearchCodeTableValues"
method: "GET"
path: "/v2/{project_id}/design/code-tables/{id}/values"
risk_level: "read"
deprecated: false
source_pages: [1070, 1071, 1072, 1073, 1074, 1075, 1076]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.5.6 查看码表字段值 - SearchCodeTableValues

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1070 -->

## 功能介绍
              查看码表字段值。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/code-tables/{id}/values

**表 8-214 路径参数**
               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

               id              是                String          实体ID，ID字符串。

**表 8-215 Query 参数**
               参数              是否必选             参数类型            描述

               limit           否                Integer         每页查询条数，即查询Y条数
                                                                据。默认值50，取值范围
                                                                [1,100]。

               offset          否                Integer         查询起始坐标，即跳过X条数
                                                                据，仅支持0或limit的整数倍，
                                                                不满足则向下取整，默认值0。

<!-- PDF page 1071 -->

## 请求参数

**表 8-216 请求 Header 参数**
               参数             是否必选         参数类型          描述

               X-Auth-Token   是            String        IAM Token，通过调用IAM服务
                                                         获取用户Token接口获取（响应
                                                         消息头中X-Subject-Token的
                                                         值）
                                                         使用Token认证时必选。

               workspace      是            String        工作空间ID，获取方法请参见实
                                                         例ID和工作空间ID。

               X-Project-Id   否            String        项目ID，获取方法请参见项目ID
                                                         和账号ID。
                                                         多project场景采用AK/SK认证的
                                                         接口请求，则该字段必选。

               Content-Type   否            String        默认值：application/
                                                         json;charset=UTF-8
                                                         可选，有Body体的情况下必
                                                         选，没有Body体则无需填写和
                                                         校验。

## 响应参数
              状态码：200

**表 8-217 响应 Body 参数**
               参数                 参数类型              描述

               data               Object            返回的数据信息。

              状态码：400

**表 8-218 响应 Body 参数**
               参数                 参数类型              描述

               error_code         String            错误码，如DS.6000，请求处理失败。

               error_msg          String            错误信息。

               data               Object            返回的数据信息。

              状态码：401

<!-- PDF page 1072 -->

**表 8-219 响应 Body 参数**
                  参数                       参数类型                   描述

                  error_code               String                 错误码，如DS.6000，请求处理失败。

                  error_msg                String                 错误信息。

                  data                     Object                 返回的数据信息。

              状态码：403

**表 8-220 响应 Body 参数**
                  参数                       参数类型                   描述

                  error_code               String                 错误码，如DS.6000，请求处理失败。

                  error_msg                String                 错误信息。

                  data                     Object                 返回的数据信息。

              状态码：404

**表 8-221 响应 Body 参数**
                  参数                       参数类型                   描述

                  error_code               String                 错误码，如DS.6000，请求处理失败。

                  error_msg                String                 错误信息。

                  data                     Object                 返回的数据信息。

## 请求示例
              根据请求参数，编辑码表的字段值，包括码表字段的新增。
              GET https://{endpoint}/v2/{project_id}/design/code-tables/1230204979835502592/values

## 响应示例
              状态码：200
              Success，返回data数据是CodeTableFieldInfoVO数组，以及总数。
              {
                  "data" : {
                   "value" : {
                    "id" : "1230204979835502592",
                    "name_en" : "DC000007",
                    "name_ch" : "test_update_code_table",
                    "tb_version" : 0,

<!-- PDF page 1073 -->

"directory_id" : "1194963842254491648",
                          "directory_path" : "test_czh_dir",
                          "description" : "",
                          "from_public" : false,
                          "create_by" : "test_user",
                          "status" : "DRAFT",
                          "create_time" : "2024-04-17T17:15:23+08:00",
                          "update_time" : "2024-04-17T17:25:34+08:00",
                          "approval_info" : null,
                          "new_biz" : null,
                          "code_table_fields" : [ {
                            "id" : "178101",
                            "code_table_id" : "1230204979835502592",
                            "ordinal" : 1,
                            "name_en" : "code",
                            "name_ch" : "编码",
                            "description" : "",
                            "data_type" : "STRING",
                            "domain_type" : null,
                            "data_type_extend" : null,
                            "is_unique_key" : false,
                            "code_table_field_values" : [ ],
                            "count_field_values" : null
                          }, {
                            "id" : "178102",
                            "code_table_id" : "1230204979835502592",
                            "ordinal" : 2,
                            "name_en" : "province",
                            "name_ch" : "省",
                            "description" : "",
                            "data_type" : "STRING",
                            "domain_type" : null,
                            "data_type_extend" : null,
                            "is_unique_key" : false,
                            "code_table_field_values" : [ ],
                            "count_field_values" : null
                          }, {
                            "id" : "178103",
                            "code_table_id" : "1230204979835502592",
                            "ordinal" : 3,
                            "name_en" : "city",
                            "name_ch" : "市",
                            "description" : "",
                            "data_type" : "STRING",
                            "domain_type" : null,
                            "data_type_extend" : null,
                            "is_unique_key" : false,
                            "code_table_field_values" : [ ],
                            "count_field_values" : null
                          }, {
                            "id" : "178104",
                            "code_table_id" : "1230204979835502592",
                            "ordinal" : 4,
                            "name_en" : "county",
                            "name_ch" : "县",
                            "description" : "",
                            "data_type" : "STRING",
                            "domain_type" : null,
                            "data_type_extend" : null,
                            "is_unique_key" : false,
                            "code_table_field_values" : [ ],
                            "count_field_values" : null
                          }]
                      }
                  }
              }

              状态码：400
              BadRequest

<!-- PDF page 1074 -->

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

              public class SearchCodeTableValuesSolution {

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

<!-- PDF page 1075 -->

.withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      SearchCodeTableValuesRequest request = new SearchCodeTableValuesRequest();
                      request.withId("{id}");
                      try {
                         SearchCodeTableValuesResponse response = client.searchCodeTableValues(request);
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
                     request = SearchCodeTableValuesRequest()
                     request.id = "{id}"
                     response = client.search_code_table_values(request)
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

<!-- PDF page 1076 -->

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
                        Build())

                  request := &model.SearchCodeTableValuesRequest{}
                  request.Id = "{id}"
                  response, err := client.SearchCodeTableValues(request)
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
                  状态码            描述

                  200            Success，返回data数据是CodeTableFieldInfoVO数组，以及总数。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden

                  404            Not Found
