---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "概览"
operation_id: "CountOverviews"
method: "GET"
path: "/v2/{project_id}/design/definitions/statistic"
risk_level: "read"
deprecated: false
source_pages: [801, 802, 803, 804, 805, 806, 807, 808]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.1.1 总览统计信息 - CountOverviews

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 801 -->

## 功能介绍
              总览统计信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/definitions/statistic

**表 8-1 路径参数**

               参数               是否必选             参数类型             描述

               project_id       是                String           项目ID，获取方法请参见项目ID
                                                                  和账号ID。

<!-- PDF page 802 -->

## 请求参数

**表 8-2 请求 Header 参数**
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

**表 8-3 响应 Body 参数**
               参数                 参数类型                   描述

               data               data object            data，统一的返回结果的最外层数据结
                                                         构。

**表 8-4 data**
               参数                 参数类型                   描述

               value              StatisticInfo          value，统一的返回结果的外层数据结
                                  object                 构。

<!-- PDF page 803 -->

**表 8-5 StatisticInfo**
               参数                   参数类型              描述

               atomic_index         StatisticSchema   原子指标。
                                    object

               derivative_index     StatisticSchema   衍生指标。
                                    object

               compound_metric      StatisticSchema   复合指标。
                                    object

               biz_index            StatisticSchema   业务指标。
                                    object

               dimension            StatisticSchema   维度。
                                    object

               condition_group      StatisticSchema   限定分组。
                                    object

               time_condition       StatisticSchema   时间限定。
                                    object

               common_conditio      StatisticSchema   通用限定。
               n                    object

               dimension_logic_t    StatisticSchema   维度表。
               able                 object

               fact_logic_table     StatisticSchema   事实表。
                                    object

               aggregation_logic    StatisticSchema   汇总表。
               _table               object

               data_standard        StatisticSchema   数据标准。
                                    object

               table_model          StatisticSchema   业务表。
                                    object

               lookup_table         StatisticSchema   码表。
                                    object

               pending_review       Integer           待我审核。

               my_applications      Integer           我的申请。

**表 8-6 StatisticSchema**
               参数                   参数类型              描述

               increase             Integer           本月新增。

<!-- PDF page 804 -->

参数                          参数类型                        描述

               total                       Integer                     总量。

               standard_coverag            Double                      标准覆盖率。
               e

              状态码：400

**表 8-7 响应 Body 参数**

               参数                          参数类型                        描述

               error_code                  String                      错误码，如DS.6000，请求处理失败。

               error_msg                   String                      错误信息。

               data                        Object                      返回的数据信息。

              状态码：401

**表 8-8 响应 Body 参数**

               参数                          参数类型                        描述

               error_code                  String                      错误码，如DS.6000，请求处理失败。

               error_msg                   String                      错误信息。

               data                        Object                      返回的数据信息。

              状态码：403

**表 8-9 响应 Body 参数**

               参数                          参数类型                        描述

               error_code                  String                      错误码，如DS.6000，请求处理失败。

               error_msg                   String                      错误信息。

               data                        Object                      返回的数据信息。

## 请求示例
              总览页面统计信息。
              GET https://{endpoint}/v2/{project_id}/design/definitions/statistic

<!-- PDF page 805 -->

## 响应示例
              状态码：200

              Success，返回data数据是StatisticInfo信息。
              {
                  "data" : {
                   "value" : {
                    "atomic_index" : {
                      "increase" : 0,
                      "total" : 5,
                      "standard_coverage" : null
                    },
                    "derivative_index" : {
                      "increase" : 0,
                      "total" : 8,
                      "standard_coverage" : null
                    },
                    "compound_metric" : {
                      "increase" : 0,
                      "total" : 3,
                      "standard_coverage" : null
                    },
                    "biz_index" : {
                      "increase" : 0,
                      "total" : 1,
                      "standard_coverage" : null
                    },
                    "dimension" : {
                      "increase" : 1,
                      "total" : 22,
                      "standard_coverage" : null
                    },
                    "condition_group" : null,
                    "time_condition" : {
                      "increase" : 0,
                      "total" : 14,
                      "standard_coverage" : null
                    },
                    "common_condition" : null,
                    "dimension_logic_table" : {
                      "increase" : 1,
                      "total" : 17,
                      "standard_coverage" : null
                    },
                    "fact_logic_table" : {
                      "increase" : 0,
                      "total" : 7,
                      "standard_coverage" : null
                    },
                    "aggregation_logic_table" : {
                      "increase" : 0,
                      "total" : 12,
                      "standard_coverage" : null
                    },
                    "data_standard" : {
                      "increase" : 1,
                      "total" : 13,
                      "standard_coverage" : null
                    },
                    "table_model" : {
                      "increase" : 15,
                      "total" : 50,
                      "standard_coverage" : 0.0775
                    },
                    "lookup_table" : {
                      "increase" : 2,
                      "total" : 10,

<!-- PDF page 806 -->

"standard_coverage" : null
                          },
                          "pending_review" : 1,
                          "my_applications" : 1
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
                  "error_msg" : "The user does not have permission to call this API."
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

              public class CountOverviewsSolution {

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

<!-- PDF page 807 -->

.withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      CountOverviewsRequest request = new CountOverviewsRequest();
                      try {
                         CountOverviewsResponse response = client.countOverviews(request);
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
                     request = CountOverviewsRequest()
                     response = client.count_overviews(request)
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

<!-- PDF page 808 -->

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
                        Build())

                  request := &model.CountOverviewsRequest{}
                  response, err := client.CountOverviews(request)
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

                  200            Success，返回data数据是StatisticInfo信息。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
