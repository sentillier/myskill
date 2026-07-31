---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "目录接口"
operation_id: "ListCategory"
method: "GET"
path: "/v2/{project_id}/quality/categories"
risk_level: "read"
deprecated: false
source_pages: [2887, 2888, 2889, 2890, 2891, 2892]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.1.1 获取作业目录 - ListCategory

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2887 -->

## 功能介绍
              获取作业目录。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/categories

**表 9-1 路径参数**

               参数              是否必选             参数类型     描述

               project_id      是                String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

<!-- PDF page 2888 -->

**表 9-2 Query 参数**

               参数             是否必选          参数类型            描述

               limit          否             Integer         分页时每页的条数，最大值为
                                                            100。

               offset         否             Integer         分页偏移量。

## 请求参数

**表 9-3 请求 Header 参数**

               参数             是否必选          参数类型            描述

               workspace      是             String          DataArts Studio工作空间ID，
                                                            获取方法请参见实例ID和工作空
                                                            间ID。

               accept         是             String          application/json

               X-Auth-Token   是             String          IAM Token，Token获取请参见
                                                            认证鉴权。

## 响应参数
              状态码：200

**表 9-4 响应 Body 参数**

               参数                 参数类型                描述

               [数组元素]             Array of            自定义项列表。
                                  CategoryDetailV
                                  O objects

**表 9-5 CategoryDetailVO**

               参数                 参数类型                描述

               id                 Long                目录ID，根目录的ID为0。

               name               String              名称。

               type               String              类型：built_in表示系统内置，user-
                                                      defined表示用户自定义。

               pid                String              父目录ID。

<!-- PDF page 2889 -->

参数                参数类型              描述

               sub_categories    Array of          子目录。
                                 SubCategoryDeta
                                 ilVO objects

**表 9-6 SubCategoryDetailVO**

               参数                参数类型              描述

               id                Long              目录ID，根目录的ID为0。

               name              String            名称。

               type              String            类型：built_in表示系统内置，user-
                                                   defined表示用户自定义。

               pid               String            父目录ID。

               sub_categories    Object            子目录。

              状态码：400

**表 9-7 响应 Body 参数**

               参数                参数类型              描述

               error_code        String            错误码，如DQC.0000表示请求处理成
                                                   功。

               error_msg         String            错误信息。

              状态码：500

**表 9-8 响应 Body 参数**

               参数                参数类型              描述

               error_code        String            错误码，如DQC.0000表示请求处理成
                                                   功。

               error_msg         String            错误信息。

## 请求示例
              无

<!-- PDF page 2890 -->

## 响应示例
              状态码：200
              Success
              [{
               "name" : "全部",
               "id" : 0,
               "type" : "built_in",
               "pid" : "-1",
               "sub_categories" : [ {
                 "name" : "qwe",
                 "id" : 1012384968858652700,
                 "type" : "user-defined",
                 "pid" : "0",
                 "sub_categories" : [ {
                   "id" : 1,
                   "name" : "name"
                 }]
               }]
              }]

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

              public class ListCategorySolution {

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
                   ListCategoryRequest request = new ListCategoryRequest();
                   try {
                      ListCategoryResponse response = client.listCategory(request);
                      System.out.println(response.toString());
                   } catch (ConnectionException e) {

<!-- PDF page 2891 -->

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
                     request = ListCategoryRequest()
                     response = client.list_category(request)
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

<!-- PDF page 2892 -->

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

                  request := &model.ListCategoryRequest{}
                  response, err := client.ListCategory(request)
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

                  200            Success

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
