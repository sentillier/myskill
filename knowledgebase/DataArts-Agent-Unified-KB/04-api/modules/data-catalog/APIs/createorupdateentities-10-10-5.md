---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "CreateOrUpdateEntities"
method: "POST"
path: "/v1/{project_id}/datamap/entities"
risk_level: "write"
deprecated: false
source_pages: [3234, 3235, 3236, 3237, 3238, 3239, 3240, 3241]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.5 创建或修改资产(邀测) - CreateOrUpdateEntities

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3234 -->

## 功能介绍
              创建或修改资产，该接口功能处于邀测阶段，后续将随功能公测将逐步开放。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/datamap/entities

<!-- PDF page 3235 -->

**表 10-333 路径参数**

               参数                是否必选       参数类型            描述

               project_id        是          String          项目ID，获取方法请参见项目ID
                                                            和账号ID。

## 请求参数

**表 10-334 请求 Header 参数**

               参数                是否必选       参数类型            描述

               X-Auth-Token      是          String          用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

               instance          是          String          实例ID，获取方法请参见实例ID
                                                            和工作空间ID。

**表 10-335 请求 Body 参数**

               参数                是否必选       参数类型            描述

               entity            否          Entity object   资产信息。

               referred_entiti   否          Object          关联资产信息，结构体
               es                                           Map<String, Entity>。key：资
                                                            产guid，value：资产信息。

**表 10-336 Entity**

               参数                是否必选       参数类型            描述

               version           否          Number          数据版本。

               relationship_a    否          Object          关联关系属性，数据类型
               ttributes                                    Map<String, Object>，key：关
                                                            系类型：value：关联关系对
                                                            象。

               super_type_na     否          Array of        父类资产类型。
               mes                          strings

               business_attri    否          Object          业务属性，数据类型
               butes                                        Map<String, Map<String,
                                                            Object>>，key：业务关系类
                                                            型，value：业务关系。

<!-- PDF page 3236 -->

参数               是否必选       参数类型             描述

               multi_attribut   否          Object           承担密级和标签的多值对象数据
               es                                           结构，数据结构Map<String,
                                                            List<Map<String, Object>>>，
                                                            key：综合关系类型，value：综
                                                            合关系。

               privilege_info   否          EntityPrivileg   实体特权信息。
                                           eInfo object

               extended_attri   否          Object           拓展属性，数据结构
               butes                                        Map<String, Object>，key：拓
                                                            展属性，value：拓展属性值。

               guid             否          String           资产guid。

               type_name        否          String           资产类型名称。

               type_display_    否          String           类型展示名称。
               name

               display_text     否          String           展示名称。

               attributes       否          Object           资产属性，Map<String,
                                                            Object>。key：属性，value：
                                                            属性值。

               updated_attri    否          Array of         修改属性列表。
               butes                       strings

               project_id       否          String           项目id。

               domain_id        否          String           主账号id。

               instance_id      否          Array of         实例化id。
                                           strings

               workspace_id     否          Array of         空间id列表。
                                           strings

               status           否          String           状态。

               created_by       否          String           创建人。

               updated_by       否          String           修改人。

               create_time      否          String           创建时间。

               update_time      否          String           修改时间。

<!-- PDF page 3237 -->

**表 10-337 EntityPrivilegeInfo**

               参数                是否必选         参数类型            描述

               privileges        否            Array of        特权列表。
                                              strings

               inherit_privile   否            Array of        继承特权列表。
               ges                            strings

## 响应参数
              状态码：200

              OK。

              状态码：400

**表 10-338 响应 Body 参数**

               参数                    参数类型                描述

               error_code            String              错误码。

               error_msg             String              错误描述。

              状态码：401

**表 10-339 响应 Body 参数**

               参数                    参数类型                描述

               error_code            String              错误码。

               error_msg             String              错误描述。

              状态码：403

**表 10-340 响应 Body 参数**

               参数                    参数类型                描述

               error_code            String              错误码。

               error_msg             String              错误描述。

              状态码：404

<!-- PDF page 3238 -->

**表 10-341 响应 Body 参数**
                  参数                         参数类型                       描述

                  error_code                 String                     错误码。

                  error_msg                  String                     错误描述。

              状态码：500

**表 10-342 响应 Body 参数**
                  参数                         参数类型                       描述

                  error_code                 String                     错误码。

                  error_msg                  String                     错误描述。

## 请求示例
              {
                  "entity" : {
                   "guid" : -1,
                   "attributes" : {
                     "owner" : "username",
                     "is_favorite" : 0,
                     "qualifiedName" : "dws@a96be22c-77f3-46ea-96ab-c8913052ec7d",
                     "favorites_count" : 0,
                     "description" : "This temp entity was generated from DLF lineage service",
                     "clusterId" : "",
                     "click_through" : 10,
                     "baseType" : "Source",
                     "path" : "",
                     "catalogId" : "",
                     "workspaceVsId" : { },
                     "createTime" : 0,
                     "port" : 8000,
                     "sourceType" : "dws",
                     "name" : "dws_4autotest1_nomodify",
                     "host" : "",
                     "id" : "f9338475eb8c4cbda61b85c05908a432",
                     "projectId" : ""
                   },
                   "status" : "ACTIVE",
                   "version" : 0,
                   "type_name" : "dataasset.Source",
                   "type_display_name" : "数据源",
                   "project_id" : 123456,
                   "domain_id" : 123456,
                   "instance_id" : [ "123456" ],
                   "workspace_id" : [ "123456" ],
                   "updated_by" : "username",
                   "create_time" : 0,
                   "update_time" : 0,
                   "super_type_names" : [ "base.Asset", "base.Infrastructure" ],
                   "business_attributes" : {
                     "businessName" : {
                       "confidence" : 1.0,
                       "name" : "dws0505",
                       "confirmed" : true
                     }

<!-- PDF page 3239 -->

},
                    "multi_attributes" : {
                      "tags" : [ {
                        "confidence" : 1.0,
                        "name" : "个人数据误删",
                        "confirmed" : false
                      }]
                    },
                    "privilege_info" : {
                      "privileges" : [ ],
                      "inherit_privileges" : [ ]
                    },
                    "extended_attributes" : { },
                    "display_text" : "dws0505"
                  },
                  "referred_entities" : null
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

              public class CreateOrUpdateEntitiesSolution {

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
                      CreateOrUpdateEntitiesRequest request = new CreateOrUpdateEntitiesRequest();
                      try {
                         CreateOrUpdateEntitiesResponse response = client.createOrUpdateEntities(request);
                         System.out.println(response.toString());
                      } catch (ConnectionException e) {
                         e.printStackTrace();

<!-- PDF page 3240 -->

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
                     request = CreateOrUpdateEntitiesRequest()
                     response = client.create_or_update_entities(request)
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

<!-- PDF page 3241 -->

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

                  request := &model.CreateOrUpdateEntitiesRequest{}
                  response, err := client.CreateOrUpdateEntities(request)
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
                  状态码             描述

                  200             OK。

                  400             BadRequest。

                  401             Unauthorized。

                  403             Forbidden。

                  404             Not Found。

                  500             InternalServerError。
