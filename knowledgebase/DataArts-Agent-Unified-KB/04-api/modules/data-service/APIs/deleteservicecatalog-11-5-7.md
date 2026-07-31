---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "服务目录管理接口"
operation_id: "DeleteServiceCatalog"
method: "POST"
path: "/v1/{project_id}/service/servicecatalogs/batch-delete"
risk_level: "write"
deprecated: false
source_pages: [3561, 3562, 3563, 3564, 3565, 3566]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.5.7 批量删除目录 - DeleteServiceCatalog

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3561 -->

## 功能介绍
              批量删除服务目录。

              删除目录的同时会删除其下的所有子目录，不支持删除带有API的目录。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 3562 -->

## URI
              POST /v1/{project_id}/service/servicecatalogs/batch-delete

**表 11-189 路径参数**

               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 11-190 请求 Header 参数**

               参数              是否必选             参数类型            描述

               X-Auth-Token    是                String          用户Token，使用Token认证时
                                                                必选。通过调用IAM服务的“获
                                                                取用户Token”接口获取响应消
                                                                息头中X-Subject-Token的值。

               workspace       是                String          工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               Dlm-Type        否                String          数据服务的版本类型，指定
                                                                SHARED共享版或EXCLUSIVE专
                                                                享版。

               Content-Type    是                String          消息体的类型（格式），有
                                                                Body体的情况下必选，没有
                                                                Body体无需填写。如果请求消
                                                                息体中含有中文字符，则需要通
                                                                过charset=utf8指定中文字符
                                                                集，例如取值为：application/
                                                                json;charset=utf8。

**表 11-191 请求 Body 参数**

               参数              是否必选             参数类型            描述

               ids             否                Array of        目录ID编号。
                                                strings

## 响应参数
              状态码：204
              Success。

<!-- PDF page 3563 -->

状态码：400

**表 11-192 响应 Body 参数**

                  参数                        参数类型                      描述

                  error_code                String                    错误码。

                  error_msg                 String                    错误描述。

## 请求示例
              批量删除服务目录。
              /v1/0833a5737480d53b2f250010d01a7b88/service/servicecatalogs/batch-delete

              {
                  "ids" : [ "a8523d5a41e7c6c1b38c2bc0984f097e" ]
              }

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

## Java
              批量删除服务目录。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class DeleteServiceCatalogSolution {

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

<!-- PDF page 3564 -->

.withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                             .withCredential(auth)
                             .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                             .build();
                      DeleteServiceCatalogRequest request = new DeleteServiceCatalogRequest();
                      ApiCatalogDeleteParaDTO body = new ApiCatalogDeleteParaDTO();
                      List<String> listbodyIds = new ArrayList<>();
                      listbodyIds.add("a8523d5a41e7c6c1b38c2bc0984f097e");
                      body.withIds(listbodyIds);
                      request.withBody(body);
                      try {
                          DeleteServiceCatalogResponse response = client.deleteServiceCatalog(request);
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
              批量删除服务目录。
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
                     request = DeleteServiceCatalogRequest()
                     listIdsbody = [
                         "a8523d5a41e7c6c1b38c2bc0984f097e"
                     ]
                     request.body = ApiCatalogDeleteParaDTO(
                         ids=listIdsbody
                     )
                     response = client.delete_service_catalog(request)
                     print(response)

<!-- PDF page 3565 -->

except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              批量删除服务目录。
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

                  request := &model.DeleteServiceCatalogRequest{}
                  var listIdsbody = []string{
                      "a8523d5a41e7c6c1b38c2bc0984f097e",
                  }
                  request.Body = &model.ApiCatalogDeleteParaDto{
                      Ids: &listIdsbody,
                  }
                  response, err := client.DeleteServiceCatalog(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 3566 -->

## 状态码
               状态码          描述

               204          Success。

               400          BadRequest。
