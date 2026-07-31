---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "BatchTag"
method: "POST"
path: "/v1/{project_id}/datamap/entities/guids/tags"
risk_level: "write"
deprecated: false
source_pages: [3285, 3286, 3287, 3288, 3289, 3290]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.12 批量打标签(邀测) - BatchTag

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3285 -->

## 功能介绍
              批量给资产打标签接口。

<!-- PDF page 3286 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/datamap/entities/guids/tags

**表 10-401 路径参数**
               参数              是否必选            参数类型               描述

               project_id      是               String             项目ID，获取方法请参见项目ID
                                                                  和账号ID。

## 请求参数

**表 10-402 请求 Header 参数**
               参数              是否必选            参数类型               描述

               X-Auth-Token    是               String             用户Token，使用Token认证时
                                                                  必选。通过调用IAM服务的“获
                                                                  取用户Token”接口获取响应消
                                                                  息头中X-Subject-Token的值。

               instance        是               String             实例ID，获取方法请参见实例ID
                                                                  和工作空间ID。

**表 10-403 请求 Body 参数**
               参数              是否必选            参数类型               描述

               recommendat     否               Array of           标签信息。
               ions                            Recommenda
                                               tion objects

               guids           否               Array of           资产guid。
                                               strings

               add_type        否               String             添加资产类型。cover：覆盖 追
                                                                  加：append。默认追加。

<!-- PDF page 3287 -->

**表 10-404 Recommendation**
               参数           是否必选         参数类型          描述

               name         否            String        标签名称。

## 响应参数
              状态码：200
              OK。
              状态码：400

**表 10-405 响应 Body 参数**
               参数               参数类型              描述

               error_code       String            错误码。

               error_msg        String            错误描述。

              状态码：401

**表 10-406 响应 Body 参数**
               参数               参数类型              描述

               error_code       String            错误码。

               error_msg        String            错误描述。

              状态码：403

**表 10-407 响应 Body 参数**
               参数               参数类型              描述

               error_code       String            错误码。

               error_msg        String            错误描述。

              状态码：404

<!-- PDF page 3288 -->

**表 10-408 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

              状态码：500

**表 10-409 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

## 请求示例
              {
                  "guids" : [ "3e74c3d7-c5b7-4e7c-827e-40adb1b5ecbf", "90c3b725-27db-45cc-aa88-3dc6eba93d46" ],
                  "recommendations" : [ {
                    "name" : "MTa"
                  }, {
                    "name" : "JnB"
                  } ],
                  "add_type" : "append"
              }

## 响应示例
              无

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

              public class BatchTagSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.

<!-- PDF page 3289 -->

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
                      BatchTagRequest request = new BatchTagRequest();
                      try {
                         BatchTagResponse response = client.batchTag(request);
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
                     request = BatchTagRequest()
                     response = client.batch_tag(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 3290 -->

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

                  request := &model.BatchTagRequest{}
                  response, err := client.BatchTag(request)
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

                  200            OK。

                  400            BadRequest。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found。

                  500            InternalServerError。
