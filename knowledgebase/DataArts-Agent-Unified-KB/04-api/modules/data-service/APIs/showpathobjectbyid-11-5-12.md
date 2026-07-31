---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "服务目录管理接口"
operation_id: "ShowPathObjectById"
method: "GET"
path: "/v1/{project_id}/service/servicecatalogs/{catalog_id}/layerpaths"
risk_level: "read"
deprecated: false
source_pages: [3584, 3585, 3586, 3587, 3588, 3589]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.5.12 通过目录ID获取路径对象 - ShowPathObjectById

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3584 -->

## 功能介绍
              通过目录id获取路径对象。

              通过目录id获取从根目录至当前目录链路上每一层的路径信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/servicecatalogs/{catalog_id}/layerpaths

**表 11-211 路径参数**

               参数              是否必选             参数类型             描述

               project_id      是                String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               catalog_id      是                String           目录ID编号。

<!-- PDF page 3585 -->

**表 11-212 Query 参数**
               参数             是否必选           参数类型           描述

               limit          否              Integer        查询条数限制。

               offset         否              Integer        查询起始坐标, 即跳过前X条数
                                                            据。仅支持0或LIMIT的整数
                                                            倍，不满足则向下取整。

## 请求参数

**表 11-213 请求 Header 参数**
               参数             是否必选           参数类型           描述

               X-Auth-Token   是              String         用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

               workspace      是              String         工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               Dlm-Type       否              String         数据服务的版本类型，指定
                                                            SHARED共享版或EXCLUSIVE专
                                                            享版。

               Content-Type   是              String         消息体的类型（格式），有
                                                            Body体的情况下必选，没有
                                                            Body体无需填写。如果请求消
                                                            息体中含有中文字符，则需要通
                                                            过charset=utf8指定中文字符
                                                            集，例如取值为：application/
                                                            json;charset=utf8。

## 响应参数
              状态码：200

**表 11-214 响应 Body 参数**
               参数                 参数类型                 描述

               paths              Array of             路径对象。
                                  LayerPath objects

<!-- PDF page 3586 -->

**表 11-215 LayerPath**

                  参数                      参数类型                     描述

                  catalog_id              String                   目录ID编号。

                  name                    String                   路径名。

                  order                   Integer                  路径层级。

              状态码：400

**表 11-216 响应 Body 参数**

                  参数                      参数类型                     描述

                  error_code              String                   错误码。

                  error_msg               String                   错误描述。

## 请求示例
              通过目录ID获取路径对象。
              /v1/0833a5737480d53b2f250010d01a7b88/service/servicecatalogs/51159105c7838353d2834181d978af50/
              layerpaths

## 响应示例
              状态码：200

              Success。
              {
                  "paths" : [ {
                    "catalog_id" : "2847131b4d5a26c5bd4bfd9d8f63f577",
                    "name" : "/demo",
                    "order" : 3
                  }, {
                    "catalog_id" : "3847131b4d565657g435536568f635342",
                    "name" : "/demo2",
                    "order" : 2
                  }, {
                    "catalog_id" : "450aa37131b4d5a26c5bcfd9d8f63j653",
                    "name" : "/demo1",
                    "order" : 1
                  }, {
                    "catalog_id" : "0",
                    "name" : "/",
                    "order" : 0
                  }]
              }

SDK 代码示例
              SDK代码示例如下。

<!-- PDF page 3587 -->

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

              public class ShowPathObjectByIdSolution {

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
                      ShowPathObjectByIdRequest request = new ShowPathObjectByIdRequest();
                      request.withCatalogId("{catalog_id}");
                      try {
                         ShowPathObjectByIdResponse response = client.showPathObjectById(request);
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

<!-- PDF page 3588 -->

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
                     request = ShowPathObjectByIdRequest()
                     request.catalog_id = "{catalog_id}"
                     response = client.show_path_object_by_id(request)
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

                  request := &model.ShowPathObjectByIdRequest{}
                  request.CatalogId = "{catalog_id}"
                  response, err := client.ShowPathObjectById(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 3589 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          Success。

               400          BadRequest。
