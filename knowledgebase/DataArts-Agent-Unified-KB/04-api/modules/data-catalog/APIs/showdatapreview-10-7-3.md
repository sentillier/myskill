---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "资产信息"
operation_id: "ShowDataPreview"
method: "GET"
path: "/v3/{project_id}/asset/entities/guid/{guid}/preview"
risk_level: "read"
deprecated: false
source_pages: [3126, 3127, 3128, 3129, 3130, 3131]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.7.3 表数据预览 - ShowDataPreview

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3126 -->

## 功能介绍
              表数据预览

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v3/{project_id}/asset/entities/guid/{guid}/preview

**表 10-174 路径参数**
               参数              是否必选             参数类型             描述

               project_id      是                String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               guid            是                String           资产guid，获取方法请参见数据
                                                                 资产guid。

<!-- PDF page 3127 -->

**表 10-175 Query 参数**
               参数               是否必选       参数类型     描述

               data_connecti    否          String   连接id
               on_id

               data_type        否          String   数据源表类型，取值范围：
                                                    hive_table、dws_table、
                                                    dli_table、
                                                    dli_table_managed、
                                                    dli_table_external、
                                                    dli_table_view、mysql_table、
                                                    gbase_table、postgre_table、
                                                    hbase_table、dm_table、
                                                    doris_table、sqlserver_table。

               database         否          String   database名称

               schema           否          String   schema名称

               table            否          String   table名称

               datasource_w     否          String   数据源空间id
               orkspace_id

               partitions_con   否          String   分区名称，hive类型数据源可使
               dition                               用预览分区中数据

## 请求参数

**表 10-176 请求 Header 参数**
               参数               是否必选       参数类型     描述

               X-Auth-Token     是          String   用户Token，使用Token认证时
                                                    必选。通过调用IAM服务的“获
                                                    取用户Token”接口获取响应消
                                                    息头中X-Subject-Token的值。

               workspace        是          String   工作空间ID，获取方法请参见实
                                                    例ID和工作空间ID。

## 响应参数
              状态码：200

<!-- PDF page 3128 -->

**表 10-177 响应 Body 参数**

               参数             参数类型               描述

               rows           Array<Array<Obje   表中数据信息列表
                              ct>>

               schema         Array of objects   字段信息列表

              状态码：400

**表 10-178 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

               error_msg      String             错误描述。

              状态码：401

**表 10-179 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

               error_msg      String             错误描述。

              状态码：403

**表 10-180 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

               error_msg      String             错误描述。

              状态码：404

**表 10-181 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

<!-- PDF page 3129 -->

参数                        参数类型                      描述

                  error_msg                 String                    错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              OK
              {
                  "rows" : null,
                  "schema" : [ {
                    "name" : "string"
                  }, {
                    "school" : "string"
                  }, {
                    "id" : "int"
                  }, {
                    "address" : "string"
                  }]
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

              public class ShowDataPreviewSolution {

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

<!-- PDF page 3130 -->

DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowDataPreviewRequest request = new ShowDataPreviewRequest();
                      request.withGuid("{guid}");
                      try {
                         ShowDataPreviewResponse response = client.showDataPreview(request);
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
                     request = ShowDataPreviewRequest()
                     request.guid = "{guid}"
                     response = client.show_data_preview(request)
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

<!-- PDF page 3131 -->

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

                  request := &model.ShowDataPreviewRequest{}
                  request.Guid = "{guid}"
                  response, err := client.ShowDataPreview(request)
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

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden

                  404            Not Found
