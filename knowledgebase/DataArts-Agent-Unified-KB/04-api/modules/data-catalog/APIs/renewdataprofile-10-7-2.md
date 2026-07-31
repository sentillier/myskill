---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "资产信息"
operation_id: "RenewDataProfile"
method: "POST"
path: "/v3/{project_id}/asset/profile/columns"
risk_level: "write"
deprecated: false
source_pages: [3119, 3120, 3121, 3122, 3123, 3124, 3125, 3126]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.7.2 指定字段采集概要 - RenewDataProfile

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3119 -->

## 功能介绍
              指定字段采集概要信息接口。

<!-- PDF page 3120 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v3/{project_id}/asset/profile/columns

**表 10-165 路径参数**

               参数              是否必选            参数类型         描述

               project_id      是               String       项目ID，获取方法请参见项目ID
                                                            和账号ID。

## 请求参数

**表 10-166 请求 Header 参数**

               参数              是否必选            参数类型         描述

               X-Auth-Token    是               String       用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

               workspace       是               String       工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

**表 10-167 请求 Body 参数**

               参数              是否必选            参数类型         描述

               dw_id           否               String       连接id。

               db_type         否               String       数据源类型。枚举值：
                                                            ● DWS
                                                            ● DLI

               database_na     否               String       数据库名称。
               me

<!-- PDF page 3121 -->

参数               是否必选       参数类型            描述

               table_name       否          String          表名称。

               table_id         否          String          表ID。

               column_name      否          Array of        待更新概要字段列表。
               s                           TableColumn
                                           DTO objects

               fields_name      否          Array of        字段名称列表。
                                           strings

               queue            否          String          执行更新语句队列。

               unique           否          Boolean         是否采集唯一值。

               time_profile     否          Boolean         时间档案。

               sample           否          String          数据采样方式。枚举值：
                                                           ● 基于全量数据：0
                                                           ● 基于采样数据，采样数量为
                                                             N条：非0整数，默认值
                                                             undefined
                                                           ● 基于全量数据，随机取百分
                                                             比数据：random拼接非0整
                                                             数，如random10。默认值
                                                             randomundefined

               job_id           否          String          作业id。

               cancel           否          Boolean         是否取消。

               auto_stop        否          Boolean         是否自动停止。

               obsconfig        否          OBSCommon       obs配置，概要采集不涉及。
                                           Config object

**表 10-168 TableColumnDTO**
               参数               是否必选       参数类型            描述

               column_name      否          String          字段名称。

               description      否          String          字段描述。

               type             否          String          字段类型。

               is_partition_c   否          Boolean         是否是分区字段。
               olumn

<!-- PDF page 3122 -->

**表 10-169 OBSCommonConfig**
               参数             是否必选         参数类型           描述

               column_map     否            Object         Map<String, String>结构，
                                                          key：字段名称，value：字段信
                                                          息

               path           否            String         路径。

               delimiter      否            String         分隔符。

               quote          否            String         引用。

               escape         否            String         规避。

               header         否            Boolean        是否是标头。

               data_type      否            String         数据类型。

               date_format    否            String         数据格式。

               timestamp_fo   否            String         时间格式。
               rmat

               null_value     否            String         为空时默认值。

               comment        否            String         注解。

               parse_mode     否            String         解析模式。

               join_table     否            String         联表。

## 响应参数
              状态码：200
              Success。
              状态码：400

**表 10-170 响应 Body 参数**
               参数                 参数类型               描述

               error_code         String             错误码。

               error_msg          String             错误描述。

              状态码：401

<!-- PDF page 3123 -->

**表 10-171 响应 Body 参数**

                  参数                      参数类型                    描述

                  error_code              String                  错误码。

                  error_msg               String                  错误描述。

              状态码：403

**表 10-172 响应 Body 参数**

                  参数                      参数类型                    描述

                  error_code              String                  错误码。

                  error_msg               String                  错误描述。

              状态码：404

**表 10-173 响应 Body 参数**

                  参数                      参数类型                    描述

                  error_code              String                  错误码。

                  error_msg               String                  错误描述。

## 请求示例
              {
                  "dw_id" : "003b3ed52daf41e6829a0bc74526f5f7",
                  "db_type" : "DLI",
                  "database_name" : "default",
                  "table_name" : "a1",
                  "queue" : "default",
                  "unique" : false,
                  "sample" : "0",
                  "column_names" : [ {
                    "column_name" : "q1",
                    "description" : "",
                    "type" : "double"
                  }]
              }

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

<!-- PDF page 3124 -->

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

              public class RenewDataProfileSolution {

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
                      RenewDataProfileRequest request = new RenewDataProfileRequest();
                      try {
                         RenewDataProfileResponse response = client.renewDataProfile(request);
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

<!-- PDF page 3125 -->

ak = os.environ["CLOUD_SDK_AK"]
                  sk = os.environ["CLOUD_SDK_SK"]
                  projectId = "{project_id}"

                  credentials = BasicCredentials(ak, sk, projectId)

                  client = DataArtsStudioClient.new_builder() \
                     .with_credentials(credentials) \
                     .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = RenewDataProfileRequest()
                     response = client.renew_data_profile(request)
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

                  request := &model.RenewDataProfileRequest{}
                  response, err := client.RenewDataProfile(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 3126 -->

## 状态码
               状态码          描述

               200          Success。

               400          BadRequest。

               401          Unauthorized。

               403          Forbidden。

               404          Not Found。
