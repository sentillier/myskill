---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "运维管理接口"
operation_id: "ListInstances"
method: "GET"
path: "/v2/{project_id}/quality/instances"
risk_level: "read"
deprecated: false
source_pages: [2960, 2961, 2962, 2963, 2964, 2965]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.5.1 获取任务执行结果列表 - ListInstances

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2960 -->

## 功能介绍
              获取任务执行结果列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/instances

**表 9-89 路径参数**

               参数              是否必选             参数类型     描述

               project_id      是                String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

**表 9-90 Query 参数**

               参数              是否必选             参数类型     描述

               name            否                String   规则名称。

<!-- PDF page 2961 -->

参数              是否必选          参数类型            描述

               task_type       否             String          任务实例类型，QUALITY_TASK
                                                             表示质量作业，
                                                             CONSISTENCY_TASK表示对账
                                                             作业。

               run_status      否             String          状态，RUNNING表示运行中，
                                                             FAILED表示失败，ALARMING
                                                             表示报警，SUCCESS表示正
                                                             常，SUSPENDING表示暂停
                                                             中，UNKNOWN表示未定义。

               notify_status   否             String          通知状态，NOT_TRIGGERED表
                                                             示未触发，SUCCESS表示成
                                                             功，FAILED表示失败。

               start_time      否             Long            最近运行时间查询区间的开始时
                                                             间，13位时间戳(精确到毫秒)。

               end_time        否             Long            最近运行时间查询区间的结束时
                                                             间，13位时间戳(精确到毫秒)。

               limit           否             Integer         每页显示的条目数量，最大值为
                                                             100。

               offset          否             Integer         分页偏移量。

## 请求参数

**表 9-91 请求 Header 参数**

               参数              是否必选          参数类型            描述

               workspace       是             String          DataArts Studio工作空间ID，
                                                             获取方法请参见实例ID和工作空
                                                             间ID。

               X-Auth-Token    是             String          IAM Token，Token获取请参见
                                                             认证鉴权。

## 响应参数
              状态码：200

**表 9-92 响应 Body 参数**

               参数                  参数类型                描述

               count               Integer             个数。

<!-- PDF page 2962 -->

参数                参数类型              描述

               resources         Array of          resources。
                                 InstanceOvervie
                                 wVo objects

**表 9-93 InstanceOverviewVo**
               参数                参数类型              描述

               id                Long              作业实例ID。

               name              String            作业实例名称。

               task_id           Long              task id

               task_type         String            作业类型，QUALITY_TASK表示质量作
                                                   业，CONSISTENCY_TASK表示对账作
                                                   业。

               run_status        String            作业运行状态，RUNNING表示运行中，
                                                   FAILED表示失败，ALARMING表示报
                                                   警，SUCCESS表示正常。

               notify_status     String            提示状态，NOT_TRIGGERED表示未触
                                                   发，SUCCESS表示成功，FAILED表示失
                                                   败。

               start_time        Long              开始时间。

               end_time          Long              结束时间。

              状态码：400

**表 9-94 响应 Body 参数**
               参数                参数类型              描述

               error_code        String            错误码，如DQC.0000表示请求处理成
                                                   功。

               error_msg         String            错误信息。

              状态码：500

<!-- PDF page 2963 -->

**表 9-95 响应 Body 参数**
                  参数                        参数类型                   描述

                  error_code                String                 错误码，如DQC.0000表示请求处理成
                                                                   功。

                  error_msg                 String                 错误信息。

## 请求示例
              无

## 响应示例
              状态码：200
              Success
              {
                  "count" : 2,
                  "resources" : [ {
                    "id" : 1012386207306600400,
                    "name" : "test-1",
                    "task_id" : 1012385458115825700,
                    "task_type" : "QUALITY_TASK",
                    "run_status" : "SUCCESS",
                    "notify_status" : "NOT_TRIGGERED",
                    "start_time" : 1661413281000,
                    "end_time" : 1661413381000
                  }, {
                    "id" : 1012386190504218600,
                    "name" : "test-0",
                    "task_id" : 1012386182149165000,
                    "task_type" : "CONSISTENCY_TASK",
                    "run_status" : "SUCCESS",
                    "notify_status" : "NOT_TRIGGERED",
                    "start_time" : 1661413277000,
                    "end_time" : 1661413380000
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

              public class ListInstancesSolution {

<!-- PDF page 2964 -->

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
                      ListInstancesRequest request = new ListInstancesRequest();
                      try {
                         ListInstancesResponse response = client.listInstances(request);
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
                     request = ListInstancesRequest()
                     response = client.list_instances(request)
                     print(response)
                  except exceptions.ClientRequestException as e:

<!-- PDF page 2965 -->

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

                  request := &model.ListInstancesRequest{}
                  response, err := client.ListInstances(request)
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

                  200            Success

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
