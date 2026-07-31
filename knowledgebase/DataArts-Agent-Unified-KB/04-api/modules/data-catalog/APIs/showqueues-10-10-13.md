---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "ShowQueues"
method: "GET"
path: "/v1/{project_id}/datamap/entities/queue"
risk_level: "read"
deprecated: false
source_pages: [3291, 3292, 3293, 3294, 3295, 3296]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.13 获取队列(邀测) - ShowQueues

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3291 -->

## 功能介绍
              获取队列列表，展示10条数据，该接口功能处于邀测阶段，后续将随功能公测将逐步
              开放。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/datamap/entities/queue

**表 10-410 路径参数**

               参数             是否必选            参数类型          描述

               project_id     是               String        项目ID，获取方法请参见项目ID
                                                            和账号ID。

## 请求参数

**表 10-411 请求 Header 参数**

               参数             是否必选            参数类型          描述

               X-Auth-Token   是               String        用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

               instance       是               String        实例ID，获取方法请参见实例ID
                                                            和工作空间ID。

## 响应参数
              状态码：200

<!-- PDF page 3292 -->

**表 10-412 响应 Body 参数**

               参数             参数类型               描述

               data           Array of objects   队列信息列表

              状态码：400

**表 10-413 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

               error_msg      String             错误描述。

              状态码：401

**表 10-414 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

               error_msg      String             错误描述。

              状态码：403

**表 10-415 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

               error_msg      String             错误描述。

              状态码：404

**表 10-416 响应 Body 参数**

               参数             参数类型               描述

               error_code     String             错误码。

               error_msg      String             错误描述。

<!-- PDF page 3293 -->

状态码：500

**表 10-417 响应 Body 参数**

                  参数                         参数类型                      描述

                  error_code                 String                    错误码。

                  error_msg                  String                    错误描述。

## 请求示例
              无

## 响应示例
              状态码：200

              OK
              {
                  "data" : [ {
                    "owner" : "DLI",
                    "default_spark_version" : "3.3.1",
                    "create_time" : 1553168198000,
                    "queue_type" : "sql",
                    "charging_mode" : 0,
                    "support_hetu_engine_versions" : [ "2.1.0" ],
                    "description" : "System queue for default, query on demand",
                    "support_spark_versions" : [ "3.3.1" ],
                    "queue_name" : "default",
                    "default_hetu_engine_version" : "2.1.0",
                    "cu_count" : 0,
                    "resource_mode" : 0,
                    "queue_id" : 0
                  }, {
                    "owner" : "username",
                    "default_spark_version" : "2.4.5",
                    "used_cu" : 4,
                    "create_time" : 1731584646976,
                    "queue_type" : "sql",
                    "charging_mode" : 1,
                    "cu_spec" : 16,
                    "description" : "",
                    "is_support_multiple_spark_driver" : true,
                    "support_spark_versions" : [ "2.4.5" ],
                    "platform" : "x86_64",
                    "queue_resource_type" : "container",
                    "labels" : "",
                    "queue_name" : "dlg_query",
                    "is_restarting" : false,
                    "enterprise_project_id" : "0",
                    "cu_count" : 16,
                    "max_cu_count" : 16,
                    "resource_mode" : 0,
                    "feature" : "",
                    "engine" : "spark",
                    "resource_id" : "ff1f7a5c-1085-49de-8e52-501291f696a6",
                    "queue_id" : 95674
                  }]
              }

<!-- PDF page 3294 -->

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

              public class ShowQueuesSolution {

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
                      ShowQueuesRequest request = new ShowQueuesRequest();
                      try {
                         ShowQueuesResponse response = client.showQueues(request);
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

<!-- PDF page 3295 -->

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
                     request = ShowQueuesRequest()
                     response = client.show_queues(request)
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

                  request := &model.ShowQueuesRequest{}
                  response, err := client.ShowQueues(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 3296 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          OK

               400          BadRequest

               401          Unauthorized

               403          Forbidden

               404          Not Found

               500          InternalServerError
