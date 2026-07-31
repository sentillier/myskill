---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "授权管理接口"
operation_id: "SearchBindApi"
method: "GET"
path: "/v1/{project_id}/service/authorize/apps/{app_id}"
risk_level: "read"
deprecated: false
source_pages: [3523, 3524, 3525, 3526, 3527, 3528]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.4.2 查询APP已拥有授权的API - SearchBindApi

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3523 -->

## 功能介绍
              查询APP已拥有授权的API。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/authorize/apps/{app_id}

<!-- PDF page 3524 -->

**表 11-149 路径参数**

               参数             是否必选       参数类型      描述

               project_id     是          String    项目ID，获取方法请参见项目ID
                                                   和账号ID。

               app_id         是          String    APP编号。

**表 11-150 Query 参数**

               参数             是否必选       参数类型      描述

               offset         否          Integer   查询起始坐标, 即跳过前X条数
                                                   据。仅支持0或LIMIT的整数
                                                   倍，不满足则向下取整。

               limit          否          Integer   查询条数限制。

## 请求参数

**表 11-151 请求 Header 参数**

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

## 响应参数
              状态码：200

<!-- PDF page 3525 -->

**表 11-152 响应 Body 参数**
               参数                  参数类型             描述

               total               Integer          应用已绑定的API总个数。

               records             Array of         应用已绑定的API列表。
                                   AppBindApiInfo
                                   objects

**表 11-153 AppBindApiInfo**
               参数                  参数类型             描述

               id                  String           API ID。

               name                String           API名称。

               description         String           API描述。

               approval_time       Long             审核时间。

               manager             String           API 审核人名称。

               deadline            Long             使用截止时间。

               relationship_type   String           绑定关系。
                                                    枚举值：
                                                    ● LINK_WAITING_CHECK: 待审核
                                                    ● LINKED: 已绑定
                                                    ● OFFLINE_WAITING_CHECK: 待下线
                                                    ● RENEW_WAITING_CHECK: 待续约

               static_params       Array of         静态参数列表。
                                   StaticParam
                                   objects

**表 11-154 StaticParam**
               参数                  参数类型             描述

               para_name           String           静态参数名。

               para_value          String           静态参数值。

              状态码：400

<!-- PDF page 3526 -->

**表 11-155 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

## 请求示例
              查询APP已拥有授权的API。
              /v1/0833a5737480d53b2f250010d01a7b88/service/authorize/apps/760715eb1bfce0c575abab3be3bd41e6

## 响应示例
              状态码：200
              Success。
              {
                  "total" : 1,
                  "records" : [ {
                    "id" : "2342936b7862317d0a81bfcfb657f243",
                    "name" : "testApi",
                    "description" : "test api",
                    "approval_time" : 1578897421000,
                    "manager" : "admin",
                    "deadline" : 1580452617000
                  }]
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

              public class SearchBindApiSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");
                    String projectId = "{project_id}";

<!-- PDF page 3527 -->

ICredential auth = new BasicCredentials()
                           .withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      SearchBindApiRequest request = new SearchBindApiRequest();
                      request.withAppId("{app_id}");
                      try {
                         SearchBindApiResponse response = client.searchBindApi(request);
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
                     request = SearchBindApiRequest()
                     request.app_id = "{app_id}"
                     response = client.search_bind_api(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 3528 -->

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

                  request := &model.SearchBindApiRequest{}
                  request.AppId = "{app_id}"
                  response, err := client.SearchBindApi(request)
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

                  200            Success。

                  400            BadRequest。
