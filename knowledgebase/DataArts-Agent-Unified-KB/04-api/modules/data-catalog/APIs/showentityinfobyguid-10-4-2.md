---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "资产管理接口"
operation_id: "ShowEntityInfoByGuid"
method: "GET"
path: "/v3/{project_id}/asset/entities/{guid}"
risk_level: "read"
deprecated: false
source_pages: [3059, 3060, 3061, 3062, 3063, 3064, 3065, 3066]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.4.2 根据guid获取资产详情 - ShowEntityInfoByGuid

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3059 -->

## 功能介绍
              根据表guid可以获取表的详情信息，表的详情信息包含column的信息，也可以根据
              column的guid直接获取column的信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v3/{project_id}/asset/entities/{guid}

**表 10-76 路径参数**

               参数               是否必选             参数类型      描述

               project_id       是                String    项目ID，获取方法请参见项目ID
                                                           和账号ID。

               guid             是                String    资产的guid，获取方法请参见数
                                                           据开发作业ID。

<!-- PDF page 3060 -->

## 请求参数

**表 10-77 请求 Header 参数**

               参数                  是否必选             参数类型           描述

               X-Auth-Token        是                String         用户Token，使用Token认证时
                                                                   必选。通过调用IAM服务的“获
                                                                   取用户Token”接口获取响应消
                                                                   息头中X-Subject-Token的值。

               workspace           是                String         工作空间ID，获取方法请参见实
                                                                   例ID和工作空间ID。

## 响应参数
              状态码：200

**表 10-78 响应 Body 参数**

               参数                      参数类型                  描述

               entity                  entity object         资产详情实体。

               referred_entities       Object                引用实体Map(String, OpenEntity)，
                                                             key：资产guid，value：资产信息。

**表 10-79 entity**

               参数                      参数类型                  描述

               attributes              Object                属性Map(String, Object)，key：属性名
                                                             称，value：属性值。

               connection              Connection            数据连接。
                                       object

               create_time             Number                创建时间。

               created_by              String                创建人。

               display_text            String                资产的名称。

               guid                    String                资产guid。

               relationship_attrib     Object                相关的属性 Map(String, Object)，
               utes                                          key：关联关系名称，value：关联关系
                                                             信息。

               type_name               String                资产类型。

               updated_by              String                更新人。

<!-- PDF page 3061 -->

参数                   参数类型               描述

               update_time          Number             更新时间。

               tags                 Array of           标签信息列表。
                                    TagHeader
                                    objects

               classification_nam   Array of strings   分类名称列表。
               es

**表 10-80 Connection**
               参数                   参数类型               描述

               guid                 String             关联guid。

               display_text         String             显示内容。

               type_name            String             类型名称。

               connection_type      String             连接类型。

               qualified_name       String             限定名称。

**表 10-81 TagHeader**
               参数                   参数类型               描述

               name                 String             资产名称。

               description          Object             标签描述。

               display_text         String             标签的名称。

               relation_guid        String             关联的guid。

               tag_guid             String             标签关联的guid。

              状态码：400

**表 10-82 响应 Body 参数**
               参数                   参数类型               描述

               error_code           String             错误码。

               error_msg            String             错误描述。

              状态码：401

<!-- PDF page 3062 -->

**表 10-83 响应 Body 参数**
                  参数                      参数类型                    描述

                  error_code              String                  错误码。

                  error_msg               String                  错误描述。

              状态码：403

**表 10-84 响应 Body 参数**
                  参数                      参数类型                    描述

                  error_code              String                  错误码。

                  error_msg               String                  错误描述。

              状态码：404

**表 10-85 响应 Body 参数**
                  参数                      参数类型                    描述

                  error_code              String                  错误码。

                  error_msg               String                  错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              ok。
              {
                  "entity" : {
                   "attributes" : {
                    "code" : "d96c8f4e-7f59-4313-bed2-b68ef60e31b9",
                    "standardClassify" : null,
                    "description" : "",
                    "rule" : null,
                    "type" : "STRING",
                    "standardCode" : null,
                    "securityLevel" : null,
                    "propertyType" : "DIM",
                    "alias" : "",
                    "definition" : null,
                    "workspaceId" : "61aa10df45e54431a1901cb3527adab8",
                    "owner" : "",
                    "synonyms" : null,

<!-- PDF page 3063 -->

"length" : 0,
                    "updateTime" : 1661908856022,
                    "dataMaintainOwner" : null,
                    "hasValueList" : false,
                    "nameEng" : "name",
                    "linkedStandardType" : null,
                    "selfDefinedFields" : null,
                    "dataMonitorOwner" : null,
                    "qualified_name" :
              "subject_area_group.subject_area.object.dli_table.name@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-61aa10df45e54431a1901cb3527adab8",
                    "createTime" : 1661908856022,
                    "name" : "姓名",
                    "ruleOwner" : null,
                    "valueExample" : null,
                    "valueScope" : null,
                    "parameters" : null
                  },
                  "classification_names" : null,
                  "connection" : null,
                  "create_time" : 1661908450270,
                  "created_by" : "username",
                  "display_text" : "姓名",
                  "guid" : "d05187d0-adb0-4953-8239-eedb88c21b30",
                  "relationship_attributes" : {
                    "tableColumn" : {
                      "display_text" : null,
                      "guid" : "6e02fcf2-7e66-4a32-bded-1d98790a4397",
                      "relationship_attributes" : null,
                      "relationship_guid" : null,
                      "type_name" : null
                    },
                    "entity" : {
                      "display_text" : null,
                      "guid" : "a970c4fb-ac97-4339-95e6-944912c58a2b",
                      "relationship_attributes" : null,
                      "relationship_guid" : null,
                      "type_name" : null
                    },
                    "tags" : [ ]
                  },
                  "tags" : [ ],
                  "type_name" : "BusinessLogicEntityColumn",
                  "update_time" : 1661908450270,
                  "updated_by" : "username"
                },
                "referred_entities" : { }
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

              public class ShowEntityInfoByGuidSolution {

<!-- PDF page 3064 -->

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
                      ShowEntityInfoByGuidRequest request = new ShowEntityInfoByGuidRequest();
                      request.withGuid("{guid}");
                      try {
                         ShowEntityInfoByGuidResponse response = client.showEntityInfoByGuid(request);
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
                     request = ShowEntityInfoByGuidRequest()
                     request.guid = "{guid}"

<!-- PDF page 3065 -->

response = client.show_entity_info_by_guid(request)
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

                  request := &model.ShowEntityInfoByGuidRequest{}
                  request.Guid = "{guid}"
                  response, err := client.ShowEntityInfoByGuid(request)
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

                  200            ok。

                  400            BadRequest。

<!-- PDF page 3066 -->

状态码          描述

               401          Unauthorized。

               403          Forbidden。

               404          Not Found。
