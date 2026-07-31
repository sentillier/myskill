---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "业务资产接口"
operation_id: "ShowBusinessAssets"
method: "POST"
path: "/v3/{project_id}/asset/business-assets/search"
risk_level: "read"
deprecated: false
source_pages: [3012, 3013, 3014, 3015, 3016, 3017, 3018, 3019, 3020]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.1.1 查询业务资产 - ShowBusinessAssets

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3012 -->

## 功能介绍
              查询业务资产，包含数据规范同步过来的业务对象和逻辑实体。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v3/{project_id}/asset/business-assets/search

**表 10-1 路径参数**

               参数              是否必选            参数类型                描述

               project_id      是               String              项目ID，获取方法请参见项目ID
                                                                   和账号ID。

<!-- PDF page 3013 -->

## 请求参数

**表 10-2 请求 Header 参数**
               参数               是否必选          参数类型           描述

               X-Auth-Token     是             String         用户Token，使用Token认证时
                                                             必选。通过调用IAM服务的“获
                                                             取用户Token”接口获取响应消
                                                             息头中X-Subject-Token的值。

               workspace        是             String         工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

**表 10-3 请求 Body 参数**
               参数               是否必选          参数类型           描述

               search_all_att   是             Boolean        关键字查询是否匹配所有属性，
               ributes                                       true为查询所有属性，false为仅
                                                             查询名称描述。

               tags             否             Object         标签列表。

               limit            是             Integer        查询返回数目。

               offset           是             Integer        查询偏移量。

               guid             否             String         查询节点的guid。

               query            是             String         查询关键字，
                                                             search_all_attributes为true查
                                                             询所有属性，false仅查询名称
                                                             描述。

               type             是             String         查询类型。枚举值： -
                                                             BUSINESS 业务资产
                                                             ● LOGICENTITY 逻辑实体

## 响应参数
              状态码：200

**表 10-4 响应 Body 参数**
               参数                   参数类型                描述

               count                Integer             业务资产总数。

<!-- PDF page 3014 -->

参数                    参数类型               描述

               assets                Array of           业务资产列表。
                                     OpenEntity
                                     objects

**表 10-5 OpenEntity**

               参数                    参数类型               描述

               attributes            Object             属性Map(String, Object)，key：属性名
                                                        称，value：属性值。

               connection            Connection         数据连接。
                                     object

               create_time           Number             创建时间。

               created_by            String             创建人。

               display_text          String             资产的名称。

               guid                  String             资产guid。

               relationship_attrib   Object             相关的属性 Map(String, Object)，
               utes                                     key：关联关系类型，value：关联关系
                                                        信息。

               type_name             String             资产类型。

               updated_by            String             更新人。

               update_time           Number             更新时间。

               tags                  Array of           标签。
                                     TagHeader
                                     objects

               classification_nam    Array of strings   分类名称列表。
               es

**表 10-6 Connection**

               参数                    参数类型               描述

               guid                  String             关联guid。

               display_text          String             显示内容。

               type_name             String             类型名称。

               connection_type       String             连接类型。

               qualified_name        String             限定名称。

<!-- PDF page 3015 -->

**表 10-7 TagHeader**

               参数                参数类型       描述

               name              String     资产名称。

               description       Object     标签描述。

               display_text      String     标签的名称。

               relation_guid     String     关联的guid。

               tag_guid          String     标签关联的guid。

              状态码：400

**表 10-8 响应 Body 参数**

               参数                参数类型       描述

               error_code        String     错误码。

               error_msg         String     错误描述。

              状态码：401

**表 10-9 响应 Body 参数**

               参数                参数类型       描述

               error_code        String     错误码。

               error_msg         String     错误描述。

              状态码：403

**表 10-10 响应 Body 参数**

               参数                参数类型       描述

               error_code        String     错误码。

               error_msg         String     错误描述。

              状态码：404

<!-- PDF page 3016 -->

**表 10-11 响应 Body 参数**
                  参数                           参数类型               描述

                  error_code                   String             错误码。

                  error_msg                    String             错误描述。

## 请求示例
              {
                  "search_all_attributes" : false,
                  "limit" : 10,
                  "offset" : 0,
                  "query" : "dli_table",
                  "type" : "LOGICENTITY"
              }

## 响应示例
              状态码：200
              Business assets。
              {
               "assets" : [ {
                 "attributes" : {
                   "owner" : "",
                   "code" : "53f31e71-512a-41d8-81d8-7c49ce68d7b3",
                   "description" : "无",
                   "updateTime" : 1661908856018,
                   "dataClassify" : "BASE_DATA",
                   "securityLevel" : null,
                   "nameEng" : "dli_table",
                   "tables" : [ {
                     "uniqueAttributes" : {
                       "qualifiedName" : "cbu_training.dli_table@dli.0833a5737480d53b2f25c010dc1a7b88-
              workspace-61aa10df45e54431a1901cb3527adab8"
                     },
                     "type_name" : "dli_table_managed",
                     "name" : "dli_table",
                     "guid" : "d99a8270-63b5-4252-ad37-8cebe7530a73"
                   } ],
                   "selfDefinedFields" : null,
                   "qualified_name" :
              "subject_area_group.subject_area.object.dli_table@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-61aa10df45e54431a1901cb3527adab8",
                   "createTime" : 1661908856018,
                   "name" : "dli_table",
                   "alias" : null,
                   "fields" : [ {
                     "type_name" : "BusinessLogicEntityColumn",
                     "guid" : "d05187d0-adb0-4953-8239-eedb88c21b30"
                   }, {
                     "type_name" : "BusinessLogicEntityColumn",
                     "guid" : "d75821b5-ef73-4650-ac4e-340b255db412"
                   }, {
                     "type_name" : "BusinessLogicEntityColumn",
                     "guid" : "cd7e8939-50f7-4096-b4e4-9f7b73167a97"
                   } ],
                   "parameters" : null,
                   "publishStatus" : null,
                   "workspaceId" : "61aa10df45e54431a1901cb3527adab8"
                 },
                 "classification_names" : null,

<!-- PDF page 3017 -->

"connection" : null,
                    "create_time" : 1661908450270,
                    "created_by" : "username",
                    "display_text" : "dli_table",
                    "guid" : "a970c4fb-ac97-4339-95e6-944912c58a2b",
                    "relationship_attributes" : {
                      "tables" : [ {
                        "display_text" : null,
                        "guid" : "d99a8270-63b5-4252-ad37-8cebe7530a73",
                        "relationship_attributes" : null,
                        "relationship_guid" : null,
                        "type_name" : null
                      } ],
                      "catelog" : {
                        "display_text" : null,
                        "guid" : "7fbed9da-331d-4695-b8fa-5587605f37e4",
                        "relationship_attributes" : null,
                        "relationship_guid" : null,
                        "type_name" : null
                      },
                      "fields" : [ {
                        "display_text" : null,
                        "guid" : "d05187d0-adb0-4953-8239-eedb88c21b30",
                        "relationship_attributes" : null,
                        "relationship_guid" : null,
                        "type_name" : null
                      }, {
                        "display_text" : null,
                        "guid" : "d75821b5-ef73-4650-ac4e-340b255db412",
                        "relationship_attributes" : null,
                        "relationship_guid" : null,
                        "type_name" : null
                      }, {
                        "display_text" : null,
                        "guid" : "cd7e8939-50f7-4096-b4e4-9f7b73167a97",
                        "relationship_attributes" : null,
                        "relationship_guid" : null,
                        "type_name" : null
                      } ],
                      "tags" : [ ]
                    },
                    "tags" : null,
                    "type_name" : "BusinessLogicEntity",
                    "update_time" : 1661908450270,
                    "updated_by" : "username"
                  } ],
                  "count" : 1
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

              public class ShowBusinessAssetsSolution {

<!-- PDF page 3018 -->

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
                      ShowBusinessAssetsRequest request = new ShowBusinessAssetsRequest();
                      try {
                         ShowBusinessAssetsResponse response = client.showBusinessAssets(request);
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
                     request = ShowBusinessAssetsRequest()
                     response = client.show_business_assets(request)
                     print(response)

<!-- PDF page 3019 -->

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

                  request := &model.ShowBusinessAssetsRequest{}
                  response, err := client.ShowBusinessAssets(request)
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

                  200            Business assets。

                  400            Bad Request。

                  401            Unauthorized。

                  403            Forbidden。

<!-- PDF page 3020 -->

状态码          描述

               404          Not Found。
