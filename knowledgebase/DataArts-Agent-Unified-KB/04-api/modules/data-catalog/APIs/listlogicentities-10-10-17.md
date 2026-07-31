---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "ListLogicEntities"
method: "GET"
path: "/v2/{project_id}/datamap/logicentitys/guid/{guid}"
risk_level: "read"
deprecated: false
source_pages: [3322, 3323, 3324, 3325, 3326, 3327, 3328, 3329]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.17 获取目录下逻辑实体(邀测) - ListLogicEntities

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3322 -->

## 功能介绍
              获取主题目录下逻辑实体信息。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3323 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/datamap/logicentitys/guid/{guid}

**表 10-447 路径参数**

               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

               guid            是               String          主题目录资产guid，获取方法请
                                                               参见数据资产guid。

## 请求参数

**表 10-448 请求 Header 参数**

               参数              是否必选            参数类型            描述

               X-Auth-Token    是               String          用户Token，使用Token认证时
                                                               必选。通过调用IAM服务的“获
                                                               取用户Token”接口获取响应消
                                                               息头中X-Subject-Token的值。

               instance        是               String          实例ID，获取方法请参见实例ID
                                                               和工作空间ID。

## 响应参数
              状态码：200

**表 10-449 响应 Body 参数**

               参数                  参数类型                 描述

               [数组元素]              Array of Entity      资产列表。
                                   objects

<!-- PDF page 3324 -->

**表 10-450 Entity**

               参数                    参数类型                 描述

               version               Number               数据版本。

               relationship_attrib   Object               关联关系属性，数据类型Map<String,
               utes                                       Object>，key：关系类型：value：关联
                                                          关系对象。

               super_type_names      Array of strings     父类资产类型。

               business_attribute    Object               业务属性，数据类型Map<String,
               s                                          Map<String, Object>>，key：业务关系
                                                          类型，value：业务关系。

               multi_attributes      Object               承担密级和标签的多值对象数据结构，
                                                          数据结构Map<String, List<Map<String,
                                                          Object>>>，key：综合关系类型，
                                                          value：综合关系。

               privilege_info        EntityPrivilegeInf   实体特权信息。
                                     o object

               extended_attribut     Object               拓展属性，数据结构Map<String,
               es                                         Object>，key：拓展属性，value：拓展
                                                          属性值。

               guid                  String               资产guid。

               type_name             String               资产类型名称。

               type_display_nam      String               类型展示名称。
               e

               display_text          String               展示名称。

               attributes            Object               资产属性，Map<String, Object>。
                                                          key：属性，value：属性值。

               updated_attribute     Array of strings     修改属性列表。
               s

               project_id            String               项目id。

               domain_id             String               主账号id。

               instance_id           Array of strings     实例化id。

               workspace_id          Array of strings     空间id列表。

               status                String               状态。

               created_by            String               创建人。

               updated_by            String               修改人。

               create_time           String               创建时间。

               update_time           String               修改时间。

<!-- PDF page 3325 -->

**表 10-451 EntityPrivilegeInfo**
               参数                   参数类型               描述

               privileges           Array of strings   特权列表。

               inherit_privileges   Array of strings   继承特权列表。

              状态码：400

**表 10-452 响应 Body 参数**
               参数                   参数类型               描述

               error_code           String             错误码。

               error_msg            String             错误描述。

              状态码：401

**表 10-453 响应 Body 参数**
               参数                   参数类型               描述

               error_code           String             错误码。

               error_msg            String             错误描述。

              状态码：403

**表 10-454 响应 Body 参数**
               参数                   参数类型               描述

               error_code           String             错误码。

               error_msg            String             错误描述。

              状态码：404

<!-- PDF page 3326 -->

**表 10-455 响应 Body 参数**
               参数                       参数类型                     描述

               error_code               String                   错误码。

               error_msg                String                   错误描述。

              状态码：500

**表 10-456 响应 Body 参数**
               参数                       参数类型                     描述

               error_code               String                   错误码。

               error_msg                String                   错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              OK。
              [{
               "guid" : "3ec2aee915ba8f9c2cad41344333f398",
               "attributes" : {
                 "approvalOwner" : "",
                 "owner" : "",
                 "code" : "test12",
                 "qualifiedName" : "slf_test1.test12@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-171abda634d44255961998b067bd2c40",
                 "description" : "无",
                 "updateTime" : "2025-02-26T09:15:46.094+00:00",
                 "baseType" : "LogicEntity",
                 "isHidden" : false,
                 "path" : "171abda634d44255961998b067bd2c40/slf_test1",
                 "nameEng" : "",
                 "createBy" : "",
                 "selfDefinedFields" : "",
                 "catalogId" : "catalog@cn-north-7",
                 "createTime" : "2025-02-26T09:15:46.094+00:00",
                 "updateBy" : "",
                 "name" : "test12",
                 "alias" : "",
                 "id" : "",
                 "businessOwner" : "",
                 "publishStatus" : ""
               },
               "status" : "ACTIVE",
               "version" : 1,
               "type_name" : "datamgt.LogicEntity",
               "type_display_name" : "逻辑实体",
               "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
               "domain_id" : "0833a5736980d53b0f22c0102ffcbfc0",

<!-- PDF page 3327 -->

"instance_id" : [ "dd97167b873d4a79b2aad54d4370a3bc" ],
               "workspace_id" : [ "171abda634d44255961998b067bd2c40" ],
               "created_by" : "username",
               "updated_by" : "username",
               "create_time" : "2025-02-26T09:15:46.463+00:00",
               "update_time" : "2025-03-10T01:57:43.234+00:00",
               "super_type_names" : [ "base.Asset", "base.GovernanceAsset" ],
               "business_attributes" : {
                 "businessName" : {
                   "confidence" : 1,
                   "name" : "test12",
                   "confirmed" : true
                 },
                 "category" : {
                   "path" : "171abda634d44255961998b067bd2c40/slf_test1",
                   "confidence" : 1,
                   "confirmed" : true
                 }
               },
               "multi_attributes" : {
                 "classifications" : [ ],
                 "tags" : [ ]
               },
               "extended_attributes" : { },
               "display_text" : "test12"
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

              public class ListLogicEntitiesSolution {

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
                   ListLogicEntitiesRequest request = new ListLogicEntitiesRequest();
                   request.withGuid("{guid}");

<!-- PDF page 3328 -->

try {
                         ListLogicEntitiesResponse response = client.listLogicEntities(request);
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
                     request = ListLogicEntitiesRequest()
                     request.guid = "{guid}"
                     response = client.list_logic_entities(request)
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

<!-- PDF page 3329 -->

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

                  request := &model.ListLogicEntitiesRequest{}
                  request.Guid = "{guid}"
                  response, err := client.ListLogicEntities(request)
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
