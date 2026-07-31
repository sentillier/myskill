---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据分类接口"
operation_id: "CreateSecurityDataCategory"
method: "POST"
path: "/v1/{project_id}/security/data-category"
risk_level: "write"
deprecated: false
source_pages: [4019, 4020, 4021, 4022, 4023, 4024]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.10.3 创建数据分类 - CreateSecurityDataCategory

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4019 -->

## 功能介绍
              创建数据分类。

## 调用方法
              请参见如何调用API。

<!-- PDF page 4020 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/data-category

**表 12-300 路径参数**

               参数              是否必选            参数类型          描述

               project_id      是               String        项目ID，获取方法请参见项目ID
                                                             和账号ID。

## 请求参数

**表 12-301 请求 Header 参数**

               参数              是否必选            参数类型          描述

               workspace       是               String        工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

               X-Auth-Token    是               String        IAM Token，通过调用IAM服务
                                                             获取用户Token接口获取（响应
                                                             消息头中X-Subject-Token的
                                                             值）使用Token认证时必选。

**表 12-302 请求 Body 参数**

               参数              是否必选            参数类型          描述

               category_nam    是               String        数据分类名称。
               e

               description     否               String        数据分类描述。

               parent_id       否               String        父数据分类id，通过调用查询数
                                                             据分类列表接口获取，最外层数
                                                             据分类的父数据分类id为-1。默
                                                             认为-1

<!-- PDF page 4021 -->

## 响应参数
              状态码：200

**表 12-303 响应 Body 参数**

                  参数                        参数类型                描述

                  category_id               String              数据分类id。

                  category_name             String              数据分类名称。

                  description               String              数据分类描述。

                  category_level            Integer             数据分类层级。

                  root_id                   String              分类树根节点。

                  parent_id                 String              父分类节点。

                  category_path             String              分类树路径。

                  create_by                 String              创建者。

                  create_time               Long                创建时间。

                  update_by                 String              更新者。

                  update_time               Long                更新时间。

              状态码：400

**表 12-304 响应 Body 参数**

                  参数                        参数类型                描述

                  error_code                String              错误码。

                  error_msg                 String              错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-category

              {
                  "category_name" : "category_1",
                  "description" : "description",
                  "parent_id" : -1
              }

## 响应示例
              状态码：200

              OK

<!-- PDF page 4022 -->

{
                  "category_id" : "test_id",
                  "category_level" : 0,
                  "category_name" : "category_1",
                  "category_path" : "category_1",
                  "create_by" : "test_user_name",
                  "create_time" : 1716605035984,
                  "description" : "",
                  "parent_id" : -1,
                  "root_id" : "test_id",
                  "update_by" : null,
                  "update_time" : null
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

              public class CreateSecurityDataCategorySolution {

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
                     CreateSecurityDataCategoryRequest request = new CreateSecurityDataCategoryRequest();
                     DataCategoryInsertDTO body = new DataCategoryInsertDTO();
                     body.withParentId("-1");
                     body.withDescription("description");
                     body.withCategoryName("category_1");
                     request.withBody(body);
                     try {
                        CreateSecurityDataCategoryResponse response = client.createSecurityDataCategory(request);
                        System.out.println(response.toString());
                     } catch (ConnectionException e) {
                        e.printStackTrace();
                     } catch (RequestTimeoutException e) {
                        e.printStackTrace();
                     } catch (ServiceResponseException e) {
                        e.printStackTrace();

<!-- PDF page 4023 -->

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
                     request = CreateSecurityDataCategoryRequest()
                     request.body = DataCategoryInsertDTO(
                        parent_id="-1",
                        description="description",
                        category_name="category_1"
                     )
                     response = client.create_security_data_category(request)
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

<!-- PDF page 4024 -->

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

                  request := &model.CreateSecurityDataCategoryRequest{}
                  parentIdDataCategoryInsertDto:= "-1"
                  descriptionDataCategoryInsertDto:= "description"
                  request.Body = &model.DataCategoryInsertDto{
                      ParentId: &parentIdDataCategoryInsertDto,
                      Description: &descriptionDataCategoryInsertDto,
                      CategoryName: "category_1",
                  }
                  response, err := client.CreateSecurityDataCategory(request)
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

                  200            OK

                  400            Bad Request
