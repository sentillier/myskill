---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "数据连接管理"
operation_id: "DeleteDataconnection"
method: "DELETE"
path: "/v1/{project_id}/data-connections/{data_connection_id}"
risk_level: "write"
deprecated: false
source_pages: [666, 667, 668, 669, 670]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.1.1 删除数据连接 - DeleteDataconnection

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 666 -->

## 功能介绍
              删除数据连接。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              DELETE /v1/{project_id}/data-connections/{data_connection_id}

**表 7-1 路径参数**
               参数              是否必选           参数类型            描述

               data_connecti   是              String          数据连接id，可通过数据连接列
               on_id                                          表中获取。

               project_id      是              String          项目ID，获取方法请参见项目ID
                                                              和账号ID。

<!-- PDF page 667 -->

## 请求参数

**表 7-2 请求 Header 参数**

               参数             是否必选         参数类型          描述

               X-Auth-Token   是            String        用户Token，使用Token认证时
                                                         必选。通过调用IAM服务的“获
                                                         取用户Token”接口获取响应消
                                                         息头中X-Subject-Token的值。

               workspace      是            String        工作空间ID ，获取方法请参见
                                                         实例ID和工作空间ID。

## 响应参数
              状态码：200

              Success，数据连接删除成功。

              状态码：400

**表 7-3 响应 Body 参数**

               参数                 参数类型              描述

               error_msg          String            返回的错误信息。

               error_code         String            返回的错误码。

              状态码：500

**表 7-4 响应 Body 参数**

               参数                 参数类型              描述

               error_msg          String            返回的错误信息。

               error_code         String            返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：200

              Success，数据连接删除成功。

<!-- PDF page 668 -->

{
                  "is_success" : true,
                  "message" : null
              }

              状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",
                  "error_msg" : "The operation failed， detail msg {0}."
              }

              状态码：500
              Internal Server Error。
              {
                  "error_code" : "DAYU.3531",
                  "error_msg" : "Internal server error: {0}"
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

              public class DeleteDataconnectionSolution {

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
                      DeleteDataconnectionRequest request = new DeleteDataconnectionRequest();
                      request.withDataConnectionId("{data_connection_id}");
                      try {
                         DeleteDataconnectionResponse response = client.deleteDataconnection(request);
                         System.out.println(response.toString());
                      } catch (ConnectionException e) {

<!-- PDF page 669 -->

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
                     request = DeleteDataconnectionRequest()
                     request.data_connection_id = "{data_connection_id}"
                     response = client.delete_dataconnection(request)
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

<!-- PDF page 670 -->

ak := os.Getenv("CLOUD_SDK_AK")
                  sk := os.Getenv("CLOUD_SDK_SK")
                  projectId := "{project_id}"

                  auth, err := basic.NewCredentialsBuilder().
                    WithAk(ak).
                    WithSk(sk).
                    WithProjectId(projectId).
                    SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  hcClient, err := dataartsstudio.DataArtsStudioClientBuilder().
                     WithRegion(region.ValueOf("<YOUR REGION>")).
                     WithCredential(auth).
                     SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.DeleteDataconnectionRequest{}
                  request.DataConnectionId = "{data_connection_id}"
                  response, err := client.DeleteDataconnection(request)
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

                  200             Success，数据连接删除成功。

                  400             BadRequest。

                  500             Internal Server Error。
