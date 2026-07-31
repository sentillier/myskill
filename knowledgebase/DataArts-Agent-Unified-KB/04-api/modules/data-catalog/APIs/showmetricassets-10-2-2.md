---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "指标资产接口"
operation_id: "ShowMetricAssets"
method: "POST"
path: "/v3/{project_id}/asset/metric-assets/search"
risk_level: "read"
deprecated: false
source_pages: [3030, 3031, 3032, 3033, 3034, 3035, 3036]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.2.2 查询指标资产 - ShowMetricAssets

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3030 -->

## 功能介绍
              指标资产查询接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 3031 -->

## URI
              POST /v3/{project_id}/asset/metric-assets/search

**表 10-28 路径参数**
               参数               是否必选            参数类型             描述

               project_id       是               String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

## 请求参数

**表 10-29 请求 Header 参数**
               参数               是否必选            参数类型             描述

               X-Auth-Token     是               String           用户Token，使用Token认证时
                                                                 必选。通过调用IAM服务的“获
                                                                 取用户Token”接口获取响应消
                                                                 息头中X-Subject-Token的值。

               workspace        是               String           工作空间ID，获取方法请参见实
                                                                 例ID和工作空间ID。

**表 10-30 请求 Body 参数**
               参数               是否必选            参数类型             描述

               architecture_g   否               String           指标资产ID。
               uid

               query            是               String           查询条件，
                                                                 search_name_description为
                                                                 true查询按照指标名称或者描
                                                                 述，为false时，查询按照其他
                                                                 指标属性。

               limit            否               Integer          单次请求条数。

               offset           否               Integer          偏移量。

               search_name_     否               Boolean          是否按名称和描述搜索。
               description

               include_sub_a    否               Boolean          是否查询子指标。
               rchitecture

<!-- PDF page 3032 -->

## 响应参数
              状态码：200

**表 10-31 响应 Body 参数**

               参数                   参数类型               描述

               count                Integer            指标资产总数。

               entities             Array of           指标资产列表。
                                    OpenEntityHead
                                    er objects

               scroll_id            String             scroll_Id

**表 10-32 OpenEntityHeader**

               参数                   参数类型               描述

               attributes           Object             属性。

               connection           Connection         数据连接。
                                    object

               display_text         String             展示文档。

               guid                 String             资产guid。

               type_name            String             类型名称。

               tags                 Array of           标签列表。
                                    TagHeader
                                    objects

               classification_nam   Array of strings   分类名称列表。
               es

**表 10-33 Connection**

               参数                   参数类型               描述

               guid                 String             关联guid。

               display_text         String             显示内容。

               type_name            String             类型名称。

               connection_type      String             连接类型。

               qualified_name       String             限定名称。

<!-- PDF page 3033 -->

**表 10-34 TagHeader**
                  参数                        参数类型     描述

                  name                      String   资产名称。

                  description               Object   标签描述。

                  display_text              String   标签的名称。

                  relation_guid             String   关联的guid。

                  tag_guid                  String   标签关联的guid。

              状态码：401

**表 10-35 响应 Body 参数**
                  参数                        参数类型     描述

                  error_code                String   错误码。

                  error_msg                 String   错误描述。

              状态码：403

**表 10-36 响应 Body 参数**
                  参数                        参数类型     描述

                  error_code                String   错误码。

                  error_msg                 String   错误描述。

              状态码：404

**表 10-37 响应 Body 参数**
                  参数                        参数类型     描述

                  error_code                String   错误码。

                  error_msg                 String   错误描述。

## 请求示例
              {
                  "query" : "indicator",
                  "search_name_description" : true
              }

<!-- PDF page 3034 -->

## 响应示例
              状态码：200
              metric assets。
              {
                "count" : 1,
                "entities" : [ {
                  "attributes" : {
                    "owner" : "username",
                    "path" : "/process_name_first/process_name_second",
                    "create_time" : 1661910746000,
                    "qualified_name" :
              "1014471843710640128.1014471946009714688.1014472726615900160@Business.0833a5737480d53b2f25c
              010dc1a7b88-workspace-61aa10df45e54431a1901cb3527adab8",
                    "name" : "indicator",
                    "description" : null,
                    "definition" : "Indicator Example",
                    "security_level" : null
                  },
                  "classification_names" : [ ],
                  "connection" : null,
                  "display_text" : "indicator",
                  "guid" : "2fd90dc8-f130-47c2-b6a6-141761c4f9f4",
                  "tags" : [ ],
                  "type_name" : "BusinessMetric"
                } ],
                "scroll_id" : null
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

              public class ShowMetricAssetsSolution {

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

<!-- PDF page 3035 -->

.withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowMetricAssetsRequest request = new ShowMetricAssetsRequest();
                      try {
                         ShowMetricAssetsResponse response = client.showMetricAssets(request);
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
                     request = ShowMetricAssetsRequest()
                     response = client.show_metric_assets(request)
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

<!-- PDF page 3036 -->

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

                  request := &model.ShowMetricAssetsRequest{}
                  response, err := client.ShowMetricAssets(request)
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

                  200            metric assets。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found。
