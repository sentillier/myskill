---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "资产管理接口"
operation_id: "CreateOrUpdateAsset"
method: "POST"
path: "/v3/{project_id}/asset"
risk_level: "write"
deprecated: false
source_pages: [3066, 3067, 3068, 3069, 3070, 3071, 3072, 3073, 3074]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.4.3 添加或修改资产 - CreateOrUpdateAsset

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3066 -->

## 功能介绍
              添加或修改资产。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v3/{project_id}/asset

**表 10-86 路径参数**

               参数              是否必选         参数类型     描述

               project_id      是            String   项目ID，获取方法请参见项目ID
                                                     和账号ID。

## 请求参数

**表 10-87 请求 Header 参数**

               参数              是否必选         参数类型     描述

               X-Auth-Token    是            String   用户Token，使用Token认证时
                                                     必选。通过调用IAM服务的“获
                                                     取用户Token”接口获取响应消
                                                     息头中X-Subject-Token的值。

<!-- PDF page 3067 -->

参数                是否必选       参数类型             描述

               workspace         是          String           工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

**表 10-88 请求 Body 参数**
               参数                是否必选       参数类型             描述

               entity            是          AtlasAssetEn     资产信息。
                                            tity object

               referred_entiti   否          Object           关联资产map Map(String,
               es                                            AtlasAssetEntity)，key：
                                                             guid，value：资产信息。

**表 10-89 AtlasAssetEntity**
               参数                是否必选       参数类型             描述

               type_name         是          String           类型名称。

               guid              否          String           资产guid。

               version           否          Integer          版本。

               update_time       否          Number           修改时间。

               update_user       否          String           修改人。

               create_time       否          Number           创建时间。

               create_user       否          String           创建人。

               display_text      否          String           展示。

               status            否          String           状态。枚举值：
                                                             ● ACTIVE 正常
                                                             ● DELETED 已删除

               classifications   否          Array of         分类信息。
                                            AtlasClassific
                                            ationInfo
                                            objects

               meanings          否          Array of         关联任务。
                                            TermAssignm
                                            entHeader
                                            objects

<!-- PDF page 3068 -->

参数               是否必选            参数类型          描述

               relation_ship_   否               Object        实体map Map(String,
               attributes                                     Object)，key：关联关系类型：
                                                              value：关联关系信息。

               attributes       是               Object        实体map Map(String,
                                                              Object)，key：属性名称，
                                                              value：属性值。

**表 10-90 AtlasClassificationInfo**
               参数               是否必选            参数类型          描述

               entity_guid      否               String        资产guid。

               propagate        否               Boolean       是否传播。

               validity_perio   否               Array of      时间信息。
               ds                               TimeBoundar
                                                y objects

               type_name        否               String        类型名称。

               attributes       否               Object        实体map Map(String,
                                                              Object)，key：属性名称，
                                                              value：属性值。

**表 10-91 TimeBoundary**
               参数               是否必选            参数类型          描述

               start_time       否               String        开始时间。

               end_time         否               String        结束时间。

               time_zone        否               String        时区。

**表 10-92 TermAssignmentHeader**
               参数               是否必选            参数类型          描述

               confidence       否               Integer       信任id。

               steward          否               String        管理员。

               source           否               String        来源。

<!-- PDF page 3069 -->

参数              是否必选         参数类型          描述

               status          否            String        状态 枚举值：DISCOVERED、
                                                          PROPOSED、IMPORTED、
                                                          VALIDATED、DEPRECATED、
                                                          OBSOLETE、OTHER。

               create_user     否            String        创建人。

               expression      否            String        表达式。

               display_text    否            String        展示信息。

               term_guid       否            String        标签guid。

               relation_guid   否            String        关联guid。

## 响应参数
              状态码：200
              OK。
              状态码：400

**表 10-93 响应 Body 参数**

               参数                  参数类型              描述

               error_code          String            错误码。

               error_msg           String            错误描述。

              状态码：401

**表 10-94 响应 Body 参数**

               参数                  参数类型              描述

               error_code          String            错误码。

               error_msg           String            错误描述。

              状态码：403

**表 10-95 响应 Body 参数**

               参数                  参数类型              描述

               error_code          String            错误码。

<!-- PDF page 3070 -->

参数                    参数类型                     描述

                  error_msg             String                   错误描述。

              状态码：404

**表 10-96 响应 Body 参数**
                  参数                    参数类型                     描述

                  error_code            String                   错误码。

                  error_msg             String                   错误描述。

              状态码：500

**表 10-97 响应 Body 参数**
                  参数                    参数类型                     描述

                  error_code            String                   错误码。

                  error_msg             String                   错误描述。

## 请求示例
              {
               "entity" : {
                "attributes" : {
                 "owner" : null,
                 "comments" : null,
                 "qualifiedName" : "postgres.dm_autotest.duoallfuhe013.dqc_create_timestamp@dws.dws-4autotest-
              nomodify.dws.myhuaweicloud.com-dws_4autotest_nomodify.0833a5737480d53b2f25c010dc1a7b88-
              workspace-1b59d3c777ad4d619b89eeac4f3cce87",
                 "isPartitionColumn" : false,
                 "description" : null,
                 "isPrimaryKey" : false,
                 "type" : "bigint",
                 "ordinalPosition" : 6,
                 "connectionType" : "dws",
                 "securityLevel" : null,
                 "connectionQName" : "dws@dws-4autotest-nomodify.dws.myhuaweicloud.com-
              dws_4autotest_nomodify.0833a5737480d53b2f25c010dc1a7b88-
              workspace-1b59d3c777ad4d619b89eeac4f3cce87",
                 "isNullable" : "true",
                 "name" : "dqc_create_timestamp",
                 "connectionId" : "null:8a94806e79e693a30179e972c4aa000c",
                 "alias" : null,
                 "table" : {
                   "uniqueAttributes" : {
                     "qualifiedName" : "postgres.dm_autotest.duoallfuhe013@dws.dws-4autotest-
              nomodify.dws.myhuaweicloud.com-dws_4autotest_nomodify.0833a5737480d53b2f25c010dc1a7b88-
              workspace-1b59d3c777ad4d619b89eeac4f3cce87"
                   },
                   "typeName" : "dws_table",
                   "name" : "duoallfuhe013",

<!-- PDF page 3071 -->

"guid" : "bc9af691-3401-4a7e-959f-413359dafeb6"
                    }
                  },
                  "classifications" : null,
                  "create_time" : 1662567796444,
                  "create_user" : "user_demo",
                  "display_text" : "dqc_create_timestamp",
                  "guid" : "266b1194-1713-47c9-94be-fdac82023f2f",
                  "meanings" : null,
                  "relation_ship_attributes" : {
                    "inputToProcesses" : [ ],
                    "meanings" : [ ],
                    "table" : {
                      "relationshipAttributes" : {
                        "typeName" : "dws_table_column"
                      },
                      "displayText" : "duoallfuhe013",
                      "relationshipGuid" : "f78811cb-0dd8-4459-8fda-54ca44d66005",
                      "typeName" : "dws_table",
                      "guid" : "bc9af691-3401-4a7e-959f-413359dafeb6",
                      "relationshipStatus" : "ACTIVE"
                    },
                    "outputFromProcesses" : [ ]
                  },
                  "status" : "ACTIVE",
                  "type_name" : "dws_column",
                  "update_time" : 1662567796444,
                  "update_user" : "user_demo",
                  "version" : 0
                },
                "referred_entities" : {
                  "dws@dws-4autotest-nomodify.dws.myhuaweicloud.com-
              dws_4autotest_nomodify.0833a5737480d53b2f25c010dc1a7b88-
              workspace-1b59d3c777ad4d619b89eeac4f3cce87" : {
                    "attributes" : {
                      "owner" : "user_demo",
                      "securityLevel" : null,
                      "createTime" : 0,
                      "port" : 8000,
                      "qualifiedName" : "dws@dws-4autotest-nomodify.dws.myhuaweicloud.com-
              dws_4autotest_nomodify.0833a5737480d53b2f25c010dc1a7b88-
              workspace-1b59d3c777ad4d619b89eeac4f3cce87",
                      "name" : "dws_test",
                      "host" : null,
                      "description" : null,
                      "id" : "8a94806e79e693a30179e972c4aa000c",
                      "connectionType" : "dws"
                    },
                    "classifications" : null,
                    "create_time" : 1665641601524,
                    "create_user" : "user_demo",
                    "display_text" : "dws_test",
                    "guid" : "46bdc502-7912-460f-9d67-15141e9ab096",
                    "meanings" : null,
                    "relation_ship_attributes" : {
                      "meanings" : [ ]
                    },
                    "status" : "ACTIVE",
                    "type_name" : "Connection",
                    "update_time" : 1669914264150,
                    "update_user" : "user_demo",
                    "version" : 0
                  }
                }
              }

## 响应示例
              无

<!-- PDF page 3072 -->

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

              public class CreateOrUpdateAssetSolution {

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
                      CreateOrUpdateAssetRequest request = new CreateOrUpdateAssetRequest();
                      try {
                         CreateOrUpdateAssetResponse response = client.createOrUpdateAsset(request);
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

<!-- PDF page 3073 -->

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
                     request = CreateOrUpdateAssetRequest()
                     response = client.create_or_update_asset(request)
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

                  request := &model.CreateOrUpdateAssetRequest{}
                  response, err := client.CreateOrUpdateAsset(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 3074 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          OK。

               400          BadRequest。

               401          Unauthorized。

               403          Forbidden。

               404          Not Found。

               500          InternalServerError。
