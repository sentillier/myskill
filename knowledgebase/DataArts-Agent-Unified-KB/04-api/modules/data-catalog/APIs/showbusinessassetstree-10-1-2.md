---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "业务资产接口"
operation_id: "ShowBusinessAssetsTree"
method: "GET"
path: "/v3/{project_id}/business-assets/tree/subnode"
risk_level: "read"
deprecated: false
source_pages: [3020, 3021, 3022, 3023, 3024, 3025]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.1.2 查询业务资产目录树 - ShowBusinessAssetsTree

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3020 -->

## 功能介绍
              逐级查询业务资产目录树，包含数据规范同步过来的业务对象和逻辑实体。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v3/{project_id}/business-assets/tree/subnode

**表 10-12 路径参数**
               参数              是否必选            参数类型               描述

               project_id      是               String             项目ID，获取方法请参见项目ID
                                                                  和账号ID。

**表 10-13 Query 参数**
               参数              是否必选            参数类型               描述

               guid            否               String             资产guid，未填充时查询LV1级
                                                                  别业务资产，获取方法请参见数
                                                                  据资产guid。

<!-- PDF page 3021 -->

## 请求参数

**表 10-14 请求 Header 参数**
               参数               是否必选          参数类型           描述

               X-Auth-Token     是             String         用户Token，使用Token认证时
                                                             必选。通过调用IAM服务的“获
                                                             取用户Token”接口获取响应消
                                                             息头中X-Subject-Token的值。

               workspace        是             String         工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

## 响应参数
              状态码：200

**表 10-15 响应 Body 参数**
               参数                   参数类型               描述

               business_catalog_    String             业务资产guid。
               guid

               business_catalog_    String             业务资产名称。
               name

               business_catalog_    String             业务资产英文名称。
               name_eng

               level                String             业务资产级别。

               qualified_name       String             业务资产级唯一限定名称。

               ordinal              Integer            序数。

               child_nodes          Array of           子级业务资产列表。
                                    BusinessCatalogT
                                    reeNode objects

               logic_entity_nodes   Array of           逻辑实体列表。
                                    LogicEntityNodes
                                    objects

**表 10-16 LogicEntityNodes**
               参数                   参数类型               描述

               logic_entity_guid    String             业务资产guid。

               logic_entity_name    String             业务资产名称。

<!-- PDF page 3022 -->

状态码：400

**表 10-17 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：401

**表 10-18 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：403

**表 10-19 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：404

**表 10-20 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

## 请求示例
              无

## 响应示例
              状态码：200

<!-- PDF page 3023 -->

Business assets tree。
              {
                "business_catalog_name" : "ZTY",
                "business_catalog_name_eng" : "ZTY",
                "qualified_name" : "ZTY@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-1b59d3c777ad4d619b89eeac4f3cce87",
                "logic_entity_nodes" : [ {
                  "logic_entity_name" : "luojiyi",
                  "logic_entity_guid" : "b8ef87fb-e190-4c10-815e-9b43dae366b2"
                } ],
                "level" : "L1",
                "child_nodes" : [ {
                  "business_catalog_name" : "zty_l2",
                  "business_catalog_name_eng" : "zty_l2",
                  "qualified_name" : "ZTY.zty_l2@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-1b59d3c777ad4d619b89eeac4f3cce87",
                  "logic_entity_nodes" : [ ],
                  "level" : "L2",
                  "child_nodes" : [ ],
                  "business_catalog_guid" : "9b5cab1f-be30-47f9-9138-4427e808daa3",
                  "ordinal" : 1
                } ],
                "business_catalog_guid" : "5ae65812-d0a6-43a7-876a-c43561e92f3b",
                "ordinal" : 470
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

              public class ShowBusinessAssetsTreeSolution {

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
                   ShowBusinessAssetsTreeRequest request = new ShowBusinessAssetsTreeRequest();
                   try {

<!-- PDF page 3024 -->

ShowBusinessAssetsTreeResponse response = client.showBusinessAssetsTree(request);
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
                     request = ShowBusinessAssetsTreeRequest()
                     response = client.show_business_assets_tree(request)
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

<!-- PDF page 3025 -->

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

                  request := &model.ShowBusinessAssetsTreeRequest{}
                  response, err := client.ShowBusinessAssetsTree(request)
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

                  200            Business assets tree。

                  400            Bad Request。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found。
