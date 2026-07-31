---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "ShowTableData"
method: "GET"
path: "/v1/{project_id}/datamap/entities/guid/{guid}/preview"
risk_level: "read"
deprecated: false
source_pages: [3296, 3297, 3298, 3299, 3300, 3301]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.14 数据预览(邀测) - ShowTableData

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3296 -->

## 功能介绍
              表数据预览，展示10条数据，该接口功能处于邀测阶段，后续将随功能公测将逐步开
              放。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/datamap/entities/guid/{guid}/preview

**表 10-418 路径参数**

               参数                是否必选             参数类型         描述

               project_id        是                String       项目ID，获取方法请参见项目ID
                                                               和账号ID。

<!-- PDF page 3297 -->

参数              是否必选            参数类型          描述

               guid            是               String        资产guid，获取方法请参见数据
                                                             资产guid。

**表 10-419 Query 参数**

               参数              是否必选            参数类型          描述

               data_connecti   否               String        数据连接id。
               on_id

               source_type     否               String        数据源类型。

               database        否               String        database名称。

               schema          否               String        schema名称。

               table           否               String        table名称。

               queue           否               String        队列名称。

## 请求参数

**表 10-420 请求 Header 参数**

               参数              是否必选            参数类型          描述

               X-Auth-Token    是               String        用户Token，使用Token认证时
                                                             必选。通过调用IAM服务的“获
                                                             取用户Token”接口获取响应消
                                                             息头中X-Subject-Token的值。

               instance        是               String        实例ID，获取方法请参见实例ID
                                                             和工作空间ID。

## 响应参数
              状态码：200

**表 10-421 响应 Body 参数**

               参数                  参数类型                 描述

               rows                Array<Array<Obje     表中数据信息列表
                                   ct>>

               schema              Array of objects     字段信息列表

<!-- PDF page 3298 -->

状态码：400

**表 10-422 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：401

**表 10-423 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：403

**表 10-424 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：404

**表 10-425 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：500

**表 10-426 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码。

<!-- PDF page 3299 -->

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

              public class ShowTableDataSolution {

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

<!-- PDF page 3300 -->

DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowTableDataRequest request = new ShowTableDataRequest();
                      request.withGuid("{guid}");
                      try {
                         ShowTableDataResponse response = client.showTableData(request);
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
                     request = ShowTableDataRequest()
                     request.guid = "{guid}"
                     response = client.show_table_data(request)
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

<!-- PDF page 3301 -->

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

                  request := &model.ShowTableDataRequest{}
                  request.Guid = "{guid}"
                  response, err := client.ShowTableData(request)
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

                  500            InternalServerError
