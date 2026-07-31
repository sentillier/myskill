---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "资产信息"
operation_id: "ShowDataProfile"
method: "GET"
path: "/v3/{project_id}/asset/profile"
risk_level: "read"
deprecated: false
source_pages: [3113, 3114, 3115, 3116, 3117, 3118, 3119]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.7.1 查询概要 - ShowDataProfile

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3113 -->

## 功能介绍
              查询表中数据结构分布等概要信息，仅支持DWS、DLI类型数据源。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v3/{project_id}/asset/profile

**表 10-155 路径参数**

               参数               是否必选               参数类型     描述

               project_id       是                  String   项目ID，获取方法请参见项目ID
                                                            和账号ID。

**表 10-156 Query 参数**

               参数               是否必选               参数类型     描述

               dw_id            是                  String   数据连接ID。

               db_type          是                  String   数据库类型。

<!-- PDF page 3114 -->

参数              是否必选              参数类型           描述

               database_na     是                 String         数据库名称。
               me

               table_name      是                 String         表名。

## 请求参数

**表 10-157 请求 Header 参数**

               参数              是否必选              参数类型           描述

               X-Auth-Token    是                 String         用户Token，使用Token认证时
                                                                必选。通过调用IAM服务的“获
                                                                取用户Token”接口获取响应消
                                                                息头中X-Subject-Token的值。

               workspace       是                 String         工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

## 响应参数
              状态码：200

**表 10-158 响应 Body 参数**

               参数                    参数类型                 描述

               data                  ProfileInfo object   概要。

               rowkey                String               行键。

               status                String               状态。

**表 10-159 ProfileInfo**

               参数                    参数类型                 描述

               db_type               String               数据库类型。

               cancel                Boolean              是否取消。

               table_size            Number               表大小。

               database_name         String               数据库名。

               obs_common_conf String                     obs公共配置。
               ig

<!-- PDF page 3115 -->

参数                参数类型               描述

               total_row_count   String             总行数。

               fields_name       Array of strings   文件列表。

               table_name        String             表名。

               sample            String             样本。

               update_date       String             修改时间。

               row_count         Number             采样行数。

               column_count      Number             列数。

               unique            Boolean            是否唯一。

               auto_stop         Boolean            自动停止。

               time_profile      Boolean            时间档案

               queue             String             队列。

               dw_id             String             连接id。

               columns_metric    Object             列概要信息。

               columns_list      Array of           列信息。
                                 columnInfo
                                 objects

**表 10-160 columnInfo**
               参数                参数类型               描述

               column_name       String             列名称。

               description       String             描述。

               type              String             类型。

              状态码：400

**表 10-161 响应 Body 参数**
               参数                参数类型               描述

               error_code        String             错误码。

               error_msg         String             错误描述。

              状态码：401

<!-- PDF page 3116 -->

**表 10-162 响应 Body 参数**
                  参数                             参数类型     描述

                  error_code                     String   错误码。

                  error_msg                      String   错误描述。

              状态码：403

**表 10-163 响应 Body 参数**
                  参数                             参数类型     描述

                  error_code                     String   错误码。

                  error_msg                      String   错误描述。

              状态码：404

**表 10-164 响应 Body 参数**
                  参数                             参数类型     描述

                  error_code                     String   错误码。

                  error_msg                      String   错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              OK。
              {
                  "status" : "success",
                  "rowkey" : "1668584342946",
                  "data" : {
                    "db_type" : "DWS",
                    "cancel" : false,
                    "table_size" : 24576,
                    "database_name" : "wk",
                    "obs_common_config" : null,
                    "total_row_count" : 1,
                    "fields_name" : [ ],
                    "columns_metric" : {
                      "num" : {
                       "min" : null,
                       "avg" : null,
                       "top" : [ [ "1", null, 1 ] ],

<!-- PDF page 3117 -->

"null" : 1,
                          "max" : null,
                          "variance" : null,
                          "topcount" : 1,
                          "stddev_samp" : null,
                          "distinct" : "0",
                          "duplicate" : 0,
                          "nonNull" : "1"
                        },
                        "sno" : {
                          "avglength" : 4,
                          "distinct" : "1",
                          "duplicate" : 0,
                          "maxlength" : 4,
                          "minlength" : 4,
                          "nonNull" : "1",
                          "null" : 0,
                          "top" : [ [ "1", "adff", 1 ] ],
                          "topcount" : 1
                        }
                      },
                      "columns_list" : [ {
                        "column_name" : "sno",
                        "description" : "",
                        "type" : "character varying"
                      }, {
                        "column_name" : "bon1",
                        "description" : "",
                        "type" : "integer"
                      }]
                  }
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

              public class ShowDataProfileSolution {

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

<!-- PDF page 3118 -->

DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowDataProfileRequest request = new ShowDataProfileRequest();
                      try {
                         ShowDataProfileResponse response = client.showDataProfile(request);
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
                     request = ShowDataProfileRequest()
                     response = client.show_data_profile(request)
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

<!-- PDF page 3119 -->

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

                  request := &model.ShowDataProfileRequest{}
                  response, err := client.ShowDataProfile(request)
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

                  400            BadRequest。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found。
