---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据分类接口"
operation_id: "BatchDeleteSecurityDataCategories"
method: "POST"
path: "/v1/{project_id}/security/data-category/batch-delete"
risk_level: "write"
deprecated: false
source_pages: [4024, 4025, 4026, 4027, 4028]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.10.4 删除数据分类 - BatchDeleteSecurityDataCategories

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4024 -->

## 功能介绍
              删除数据分类。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 4025 -->

●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/data-category/batch-delete

**表 12-305 路径参数**

               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

## 请求参数

**表 12-306 请求 Header 参数**

               参数              是否必选            参数类型            描述

               workspace       是               String          工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

               X-Auth-Token    是               String          IAM Token，通过调用IAM服务
                                                               获取用户Token接口获取（响应
                                                               消息头中X-Subject-Token的
                                                               值）使用Token认证时必选。

**表 12-307 请求 Body 参数**

               参数              是否必选            参数类型            描述

               category_ids    是               Array of        待删除的数据分类id列表。
                                               strings

## 响应参数
              状态码：204
              No Content
              状态码：400

**表 12-308 响应 Body 参数**

               参数                  参数类型                   描述

               error_code          String                 错误码。

<!-- PDF page 4026 -->

参数                        参数类型                      描述

                  error_msg                 String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-category/batch-delete

              {
                  "category_ids" : [ "87371c93c84e481f95aef5a75e0b8a4b", "95584c93c84e481f95aef5a751546523" ]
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

              import java.util.List;
              import java.util.ArrayList;

              public class BatchDeleteSecurityDataCategoriesSolution {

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
                   BatchDeleteSecurityDataCategoriesRequest request = new
              BatchDeleteSecurityDataCategoriesRequest();
                   BatchDeleteCategoryGroupDTO body = new BatchDeleteCategoryGroupDTO();
                   List<String> listbodyCategoryIds = new ArrayList<>();
                   listbodyCategoryIds.add("87371c93c84e481f95aef5a75e0b8a4b");
                   listbodyCategoryIds.add("95584c93c84e481f95aef5a751546523");

<!-- PDF page 4027 -->

body.withCategoryIds(listbodyCategoryIds);
                    request.withBody(body);
                    try {
                       BatchDeleteSecurityDataCategoriesResponse response =
              client.batchDeleteSecurityDataCategories(request);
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
                   request = BatchDeleteSecurityDataCategoriesRequest()
                   listCategoryIdsbody = [
                       "87371c93c84e481f95aef5a75e0b8a4b",
                       "95584c93c84e481f95aef5a751546523"
                   ]
                   request.body = BatchDeleteCategoryGroupDTO(
                       category_ids=listCategoryIdsbody
                   )
                   response = client.batch_delete_security_data_categories(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              package main

              import (

<!-- PDF page 4028 -->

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

                  request := &model.BatchDeleteSecurityDataCategoriesRequest{}
                  var listCategoryIdsbody = []string{
                      "87371c93c84e481f95aef5a75e0b8a4b",
                      "95584c93c84e481f95aef5a751546523",
                  }
                  request.Body = &model.BatchDeleteCategoryGroupDto{
                      CategoryIds: listCategoryIdsbody,
                  }
                  response, err := client.BatchDeleteSecurityDataCategories(request)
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

                  204            No Content

                  400            Bad Request
