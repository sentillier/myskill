---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "服务目录管理接口"
operation_id: "UpdateCatalog"
method: "PUT"
path: "/v1/{project_id}/service/servicecatalogs/{catalog_id}"
risk_level: "write"
deprecated: false
source_pages: [3546, 3547, 3548, 3549, 3550, 3551]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.5.4 更新服务目录 - UpdateCatalog

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3546 -->

## 功能介绍
              更新服务目录。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3547 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v1/{project_id}/service/servicecatalogs/{catalog_id}

**表 11-175 路径参数**
               参数              是否必选             参数类型             描述

               project_id      是                String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               catalog_id      是                String           目录ID编号。

## 请求参数

**表 11-176 请求 Header 参数**
               参数              是否必选             参数类型             描述

               X-Auth-Token    是                String           用户Token，使用Token认证时
                                                                 必选。通过调用IAM服务的“获
                                                                 取用户Token”接口获取响应消
                                                                 息头中X-Subject-Token的值。

               workspace       是                String           工作空间ID，获取方法请参见实
                                                                 例ID和工作空间ID。

               Dlm-Type        否                String           数据服务的版本类型，指定
                                                                 SHARED共享版或EXCLUSIVE专
                                                                 享版。

               Content-Type    是                String           消息体的类型（格式），有
                                                                 Body体的情况下必选，没有
                                                                 Body体无需填写。如果请求消
                                                                 息体中含有中文字符，则需要通
                                                                 过charset=utf8指定中文字符
                                                                 集，例如取值为：application/
                                                                 json;charset=utf8。

<!-- PDF page 3548 -->

**表 11-177 请求 Body 参数**

                  参数                    是否必选           参数类型             描述

                  name                  否              String           名称。

                  description           否              String           描述。

## 响应参数
              状态码：200

**表 11-178 响应 Body 参数**

                  参数                          参数类型              描述

                  catalog_id                  String            目录ID编号。

                  name                        String            名称。

                  description                 String            描述。

                  create_time                 Long              创建时间。

                  create_user                 String            创建者。

                  update_time                 Long              更新时间。

                  update_user                 String            更新者。

              状态码：400

**表 11-179 响应 Body 参数**

                  参数                          参数类型              描述

                  error_code                  String            错误码。

                  error_msg                   String            错误描述。

## 请求示例
              更新ID为51159105c7838353d2834181d978af50的目录信息。
              /v1/0833a5737480d53b2f250010d01a7b88/service/servicecatalogs/51159105c7838353d2834181d978af50

              {
                  "name" : "demo",
                  "description" : "this is a demo"
              }

<!-- PDF page 3549 -->

## 响应示例
              状态码：200
              Success。
              {
                  "catalog_id" : "2847131b4d5a26c5bd4bfd9d8f63f577",
                  "name" : "demo",
                  "description" : "this is a demo",
                  "create_time" : 1578284788000,
                  "create_user" : "张三",
                  "update_time" : 1578284788000,
                  "update_user" : "张三"
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              更新ID为51159105c7838353d2834181d978af50的目录信息。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class UpdateCatalogSolution {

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
                     UpdateCatalogRequest request = new UpdateCatalogRequest();
                     request.withCatalogId("{catalog_id}");
                     ApiCatalogUpdateParaDTO body = new ApiCatalogUpdateParaDTO();
                     body.withDescription("this is a demo");
                     body.withName("demo");
                     request.withBody(body);
                     try {
                        UpdateCatalogResponse response = client.updateCatalog(request);
                        System.out.println(response.toString());
                     } catch (ConnectionException e) {

<!-- PDF page 3550 -->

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
              更新ID为51159105c7838353d2834181d978af50的目录信息。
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
                     request = UpdateCatalogRequest()
                     request.catalog_id = "{catalog_id}"
                     request.body = ApiCatalogUpdateParaDTO(
                        description="this is a demo",
                        name="demo"
                     )
                     response = client.update_catalog(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              更新ID为51159105c7838353d2834181d978af50的目录信息。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"

<!-- PDF page 3551 -->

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

                  request := &model.UpdateCatalogRequest{}
                  request.CatalogId = "{catalog_id}"
                  descriptionApiCatalogUpdateParaDto:= "this is a demo"
                  nameApiCatalogUpdateParaDto:= "demo"
                  request.Body = &model.ApiCatalogUpdateParaDto{
                      Description: &descriptionApiCatalogUpdateParaDto,
                      Name: &nameApiCatalogUpdateParaDto,
                  }
                  response, err := client.UpdateCatalog(request)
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
