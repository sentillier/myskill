---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "数仓分层接口"
operation_id: "ListDesignDataLayers"
method: "GET"
path: "/v1/{project_id}/design/data-layers"
risk_level: "read"
deprecated: false
source_pages: [2867, 2868, 2869, 2870, 2871, 2872, 2873]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.27.1 获取数仓分层信息 - ListDesignDataLayers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2867 -->

## 功能介绍
              获取数仓分层信息

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/design/data-layers

**表 8-1733 路径参数**

               参数              是否必选            参数类型     描述

               project_id      是               String   项目ID，获取方法请参见项目ID
                                                        和账号ID。

## 请求参数

**表 8-1734 请求 Header 参数**

               参数              是否必选            参数类型     描述

               X-Auth-Token    是               String   IAM Token，通过调用IAM服务
                                                        获取用户Token接口获取（响应
                                                        消息头中X-Subject-Token的
                                                        值）
                                                        使用Token认证时必选。

<!-- PDF page 2868 -->

参数             是否必选              参数类型          描述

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

**表 8-1735 响应 Body 参数**

               参数                 参数类型                   描述

               data               data object            接口返回的数据。

**表 8-1736 data**

               参数                 参数类型                   描述

               value              Array of               数仓分层数组。
                                  DataLayerVO
                                  objects

**表 8-1737 DataLayerVO**

               参数                 参数类型                   描述

               id                 String                 数仓分层的ID，ID字符串。

               level              Integer                层级，从1开始。

               name               String                 中文名称。

               type               String                 数仓分层的类型，可以是关系建模
                                                         （ER）、维度建模（DIMENSION）和数
                                                         据集市（DM）

               description        String                 数仓分层描述。

<!-- PDF page 2869 -->

参数                  参数类型               描述

               is_default          Boolean            是否是不可删除的默认分层，包含SDI
                                                      \DWR\DM。

               disabled_customiz   Array of strings   该分层禁用的自定义项的ID列表，包括
               ed_field_ids                           表级自定义项和字段级自定义项。

              状态码：400

**表 8-1738 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：401

**表 8-1739 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：403

**表 8-1740 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：404

<!-- PDF page 2870 -->

**表 8-1741 响应 Body 参数**
                  参数                          参数类型                   描述

                  error_code                  String                 错误码，如DS.6000，请求处理失败。

                  error_msg                   String                 错误信息。

                  data                        Object                 返回的数据信息。

## 请求示例
              根据参数查询数仓分层信息。
              GET https://{endpoint}/v1/{project_id}/design/data-layers

## 响应示例
              状态码：200
              Success，返回层级列表，里面的data对象是DataLayerVO数组
              {
                  "data" : {
                    "value" : [ {
                      "id" : 123456,
                      "level" : 1,
                      "name" : "SDI",
                      "type" : "THIRD_NF",
                      "description" : "贴源层",
                      "is_default" : true,
                      "disabled_customized_field_ids" : [ ]
                    }, {
                      "id" : 123457,
                      "level" : 3,
                      "name" : "DWR",
                      "type" : "DIMENSION",
                      "is_default" : true,
                      "description" : "公共层",
                      "disabled_customized_field_ids" : [ ]
                    }, {
                      "id" : 123458,
                      "level" : 3,
                      "name" : "DM",
                      "type" : "DM",
                      "is_default" : true,
                      "description" : "集市层",
                      "disabled_customized_field_ids" : [ ]
                    }]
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

<!-- PDF page 2871 -->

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

              public class ListDesignDataLayersSolution {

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
                      ListDesignDataLayersRequest request = new ListDesignDataLayersRequest();
                      try {
                         ListDesignDataLayersResponse response = client.listDesignDataLayers(request);
                         System.out.println(response.toString());
                      } catch (ConnectionException e) {
                         e.printStackTrace();

<!-- PDF page 2872 -->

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
                     request = ListDesignDataLayersRequest()
                     response = client.list_design_data_layers(request)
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

<!-- PDF page 2873 -->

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

                  request := &model.ListDesignDataLayersRequest{}
                  response, err := client.ListDesignDataLayers(request)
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

                  200             Success，返回层级列表，里面的data对象是DataLayerVO数组

                  400             BadRequest

                  401             Unauthorized

                  403             Forbidden

                  404             Not Found
