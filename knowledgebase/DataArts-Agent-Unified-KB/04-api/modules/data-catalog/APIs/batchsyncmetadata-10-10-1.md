---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "BatchSyncMetadata"
method: "POST"
path: "/v1/{project_id}/metadata/async-bulk"
risk_level: "write"
deprecated: false
source_pages: [3202, 3203, 3204, 3205, 3206, 3207, 3208, 3209, 3210]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.1 元数据实时同步接口(邀测) - BatchSyncMetadata

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3202 -->

## 功能介绍
              元数据实时同步接口，支持批量。该接口功能处于邀测阶段，后续将随功能公测将逐
              步开放。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3203 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/metadata/async-bulk

**表 10-291 路径参数**

               参数              是否必选           参数类型           描述

               project_id      是              String         项目ID，获取方法请参见项目ID
                                                             和账号ID。

## 请求参数

**表 10-292 请求 Header 参数**

               参数              是否必选           参数类型           描述

               X-Auth-Token    是              String         用户Token，使用Token认证时
                                                             必选。通过调用IAM服务的“获
                                                             取用户Token”接口获取响应消
                                                             息头中X-Subject-Token的值。

**表 10-293 请求 Body 参数**

               参数              是否必选           参数类型           描述

               engine          否              String         引擎服务名称。

               engine_versio   否              String         引擎版本信息。
               n

               instance_id     否              String         引擎的实例ID， MRS、DWS必
                                                             填。

               project_id      否              String         项目ID，DLI必填。

               events          否              Array of       资产信息。
                                              CatalogMeta
                                              DataEventInf
                                              o objects

<!-- PDF page 3204 -->

**表 10-294 CatalogMetaDataEventInfo**
               参数            是否必选           参数类型   描述

               event_ts      否              Long   事件发生时的时间戳。

<!-- PDF page 3205 -->

参数           是否必选       参数类型     描述

               event_type   否          String   事件类型，
                                                ● AddForeignKeyEvent 添加外
                                                  键
                                                ● AddNotNullConstraintEvent
                                                  添加不为空约束
                                                ● AddPrimaryKeyEvent 添加
                                                  主键
                                                ● AddUniqueConstraintEvent
                                                  添加唯一约束
                                                ● AlterDatabaseEvent 修改数
                                                  据库
                                                ● AddPartitionEvent 添加分区
                                                ● AlterPartitionEvent 修改分
                                                  区
                                                ● AlterTableEvent 修改表
                                                ● AlterCatalogEvent 修改目录
                                                ● CreateCatalogEvent创建目
                                                  录
                                                ● CreateDatabaseEvent 创建
                                                  数据库
                                                ● CreateFunctionEvent 创建函
                                                  数
                                                ● CreateTableEvent 创建表
                                                ● DropConstraintEvent 删除约
                                                  束
                                                ● DropDatabaseEvent删除数
                                                  据库
                                                ● DropFunctionEvent删除函数
                                                ● DropPartitionEvent删除分区
                                                ● DropTableEvent删除表
                                                ● DropCatalogEvent删除目录
                                                ● AddIndexEvent 添加索引
                                                ● AlterIndexEvent 修改索引
                                                ● DropIndexEvent 删除索引
                                                ● AlterSchemaEvent修改
                                                  schema
                                                ● CreateSchemaEvent创建
                                                  schema
                                                ● DropSchemaEvent 删除
                                                  schema
                                                ● AlterColumnEvent 修改字段

<!-- PDF page 3206 -->

参数             是否必选          参数类型          描述

                                                          ● AddColumnEvent添加字段
                                                          ● DropColumnEvent删除字段
                                                          ● AlterTriggerEvent修改触发
                                                            器
                                                          ● AddTriggerEvent 添加触发
                                                            器
                                                          ● DropTriggerEvent删除触发
                                                            器

               event_messag   否             Object        事件消息，
               e                                          Map<String,Object>结构。

## 响应参数
              状态码：200

**表 10-295 响应 Body 参数**
               参数                 参数类型               描述

               success            Boolean            是否成功。

              状态码：400

**表 10-296 响应 Body 参数**
               参数                 参数类型               描述

               error_code         String             错误码。

               error_msg          String             错误描述。

              状态码：401

**表 10-297 响应 Body 参数**
               参数                 参数类型               描述

               error_code         String             错误码。

               error_msg          String             错误描述。

              状态码：403

<!-- PDF page 3207 -->

**表 10-298 响应 Body 参数**
                  参数                       参数类型                      描述

                  error_code               String                    错误码。

                  error_msg                String                    错误描述。

              状态码：404

**表 10-299 响应 Body 参数**
                  参数                       参数类型                      描述

                  error_code               String                    错误码。

                  error_msg                String                    错误描述。

## 请求示例
              {
                  "engine" : "MRS",
                  "engine_version" : "3.1.2",
                  "instance_id" : "4bacc6b5-9e94-4938-ac3f-3c3a7cd56c01",
                  "events" : [ {
                    "event_ts" : 0,
                    "event_type" : "CreateTableEvent",
                    "event_message" : {
                      "table" : {
                        "tableName" : "testTb1"
                      }
                    }
                  }]
              }

## 响应示例
              状态码：200
              OK。
              {
                  "success" : true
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

<!-- PDF page 3208 -->

import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class BatchSyncMetadataSolution {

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
                      BatchSyncMetadataRequest request = new BatchSyncMetadataRequest();
                      try {
                         BatchSyncMetadataResponse response = client.batchSyncMetadata(request);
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

<!-- PDF page 3209 -->

.build()

                  try:
                     request = BatchSyncMetadataRequest()
                     response = client.batch_sync_metadata(request)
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

                  request := &model.BatchSyncMetadataRequest{}
                  response, err := client.BatchSyncMetadata(request)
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

                  200            OK。

<!-- PDF page 3210 -->

状态码          描述

               400          BadRequest。

               401          Unauthorized。

               403          Forbidden。

               404          Not Found。
