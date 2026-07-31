---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "自定义项接口"
operation_id: "SearchCustomizedFields"
method: "GET"
path: "/v2/{project_id}/design/customized-fields"
risk_level: "read"
deprecated: false
source_pages: [2799, 2800, 2801, 2802, 2803, 2804, 2805, 2806]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.24.1 查询自定义项 - SearchCustomizedFields

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2799 -->

## 功能介绍
              查询自定义项（包括表自定义项、属性自定义项、主题自定义项、业务指标自定义
              项）。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/customized-fields

**表 8-1664 路径参数**
               参数              是否必选            参数类型           描述

               project_id      是               String         项目ID，获取方法请参见项目ID
                                                              和账号ID。

**表 8-1665 Query 参数**
               参数              是否必选            参数类型           描述

               limit           否               Integer        每页查询条数，即查询Y条数
                                                              据。默认值50，取值范围
                                                              [1,100]。

               offset          否               Integer        查询起始坐标，即跳过X条数
                                                              据，仅支持0或limit的整数倍，
                                                              不满足则向下取整，默认值0。

<!-- PDF page 2800 -->

参数             是否必选              参数类型          描述

               type           是                 String        自定义项类型。
                                                              枚举值：
                                                              ● TABLE: 表自定义项
                                                              ● ATTRIBUTE: 属性自定义项
                                                              ● SUBJECT: 主题自定义项
                                                              ● METRIC: 业务指标自定义项

## 请求参数

**表 8-1666 请求 Header 参数**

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

**表 8-1667 响应 Body 参数**

               参数                 参数类型                   描述

               data               data object            data，统一的返回结果的最外层数据结
                                                         构。

<!-- PDF page 2801 -->

**表 8-1668 data**
               参数                参数类型               描述

               value             value object       value，统一的返回结果的外层数据结
                                                    构。

**表 8-1669 value**
               参数                参数类型               描述

               total             Integer            总量。

               records           Array of           CustomizedFieldsVO信息。
                                 CustomizedFields
                                 VO objects

**表 8-1670 CustomizedFieldsVO**
               参数                参数类型               描述

               id                String             编码，ID字符串。

               name_ch           String             自定义项中文名称。

               name_en           String             自定义项英文名称。

               not_null          Boolean            是否必填。

               optional_values   String             可选值。当可选值有多个时，用分号分
                                                    隔。

               type              String             自定义项类型。
                                                    枚举值：
                                                    ● TABLE: 表自定义项
                                                    ● ATTRIBUTE: 属性自定义项
                                                    ● SUBJECT: 主题自定义项
                                                    ● METRIC: 业务指标自定义项

               ordinal           Integer            系统排序字段，新建、修改时不需要填
                                                    写。

               description       String             自定义项描述。

               create_by         String             创建人，只读。

               update_by         String             更新人，只读。

<!-- PDF page 2802 -->

参数             参数类型      描述

               create_time    String    创建时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

               update_time    String    更新时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

              状态码：400

**表 8-1671 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：401

**表 8-1672 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：403

**表 8-1673 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

<!-- PDF page 2803 -->

## 请求示例
              查询表的自定义项。
              GET https://{endpoint}/v2/{project_id}/design/customized-fields?type=TABLE

## 响应示例
              状态码：200
              查询自定义项，返回结果是CustomizedFieldsVO集合。
              {
                  "data" : {
                    "value" : {
                      "total" : 2,
                      "records" : [ {
                        "id" : "1209138753558437888",
                        "name_ch" : "aaa",
                        "name_en" : "aaa",
                        "not_null" : false,
                        "optional_values" : "",
                        "type" : "TABLE",
                        "ordinal" : 0,
                        "description" : "",
                        "create_by" : "test_user",
                        "update_by" : "test_user",
                        "create_time" : "2024-02-19T14:05:44+08:00",
                        "update_time" : "2024-03-14T15:23:50+08:00"
                      }, {
                        "id" : "1209138753558437889",
                        "name_ch" : "bbb",
                        "name_en" : "bbb",
                        "not_null" : false,
                        "optional_values" : "",
                        "type" : "TABLE",
                        "ordinal" : 1,
                        "description" : "",
                        "create_by" : "test_user",
                        "update_by" : "test_user",
                        "create_time" : "2024-02-19T14:05:44+08:00",
                        "update_time" : "2024-03-14T15:23:50+08:00"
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

<!-- PDF page 2804 -->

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

              public class SearchCustomizedFieldsSolution {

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
                       SearchCustomizedFieldsRequest request = new SearchCustomizedFieldsRequest();
                       try {
                          SearchCustomizedFieldsResponse response = client.searchCustomizedFields(request);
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

<!-- PDF page 2805 -->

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
                   request = SearchCustomizedFieldsRequest()
                   response = client.search_customized_fields(request)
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
                      Build())

                request := &model.SearchCustomizedFieldsRequest{}
                response, err := client.SearchCustomizedFields(request)
                if err == nil {

<!-- PDF page 2806 -->

fmt.Printf("%+v\n", response)
                  } else {
                     fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码           描述

                  200           查询自定义项，返回结果是CustomizedFieldsVO集合。

                  400           BadRequest

                  401           Unauthorized

                  403           Forbidden
