---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "对账作业接口"
operation_id: "ListConsistencyTask"
method: "GET"
path: "/v2/{project_id}/quality/consistency-tasks"
risk_level: "read"
deprecated: false
source_pages: [2945, 2946, 2947, 2948, 2949, 2950]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.4.1 获取对账作业列表 - ListConsistencyTask

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2945 -->

## 功能介绍
              获取对账作业列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/consistency-tasks

**表 9-70 路径参数**

               参数               是否必选            参数类型           描述

               project_id       是               String         项目ID，获取方法请参见项目ID
                                                               和账号ID。

**表 9-71 Query 参数**

               参数               是否必选            参数类型           描述

               category_id      否               Long           目录ID。

               name             否               String         name。

<!-- PDF page 2946 -->

参数              是否必选           参数类型          描述

               schedule_stat   否              String        调度状态：UNKNOWN表示未
               us                                           知，NOT_START表示未启动，
                                                            SCHEDULING表示调度中，
                                                            FINISH_SUCCESS表示正常结
                                                            束，KILL表示手动停止，
                                                            RUNNING_EXCEPTION表示运
                                                            行失败。

               start_time      否              Long          最近运行时间查询区间的开始时
                                                            间，13位时间戳(精确到毫秒)。

               end_time        否              Long          最近运行时间查询区间的结束时
                                                            间，13位时间戳(精确到毫秒)。

               creator         否              String        创建人。

               limit           否              Long          分页条数，最大值为100。

               offset          否              Long          分页偏移量，最小值0

## 请求参数

**表 9-72 请求 Header 参数**

               参数              是否必选           参数类型          描述

               workspace       是              String        DataArts Studio工作空间ID，
                                                            获取方法请参见实例ID和工作空
                                                            间ID。

               X-Auth-Token    是              String        IAM Token，Token获取请参见
                                                            认证鉴权。

## 响应参数
              状态码：200

**表 9-73 响应 Body 参数**

               参数                  参数类型                描述

               count               Long                总条数。

               resources           Array of            分页数据。
                                   QualityTaskOver
                                   viewVO_2 objects

<!-- PDF page 2947 -->

**表 9-74 QualityTaskOverviewVO_2**
               参数                  参数类型        描述

               id                  Long        对账作业ID。

               name                String      对账作业名称。

               category_id         Long        目录ID。

               schedule_status     String      调度状态，UNKNOWN表示未知，
                                               NOT_START表示未启动，SCHEDULING
                                               表示调度中，FINISH_SUCCESS表示正常
                                               结束，KILL表示手动停止，
                                               RUNNING_EXCEPTION表示运行失败。

               schedule_period     String      调度周期，MINUTE表示按分钟调度，
                                               HOUR表示按小时调度，DAY表示按天调
                                               度，WEEK表示按周调度。

               schedule_interval   String      调度间隔，当调度周期为分钟、小时、
                                               天时，间隔时间为数字，而当调度周期
                                               为周时，调度间隔为星期的英文，如：
                                               每周一、周二调度时，schedule_interval
                                               为"MONDAY,TUESDAY"。

               create_time         Long        创建时间，13位时间戳（精确到毫
                                               秒）。

               last_run_time       Long        最新运行时间，13位时间戳（精确到毫
                                               秒）。

               creator             String      创建者。

              状态码：400

**表 9-75 响应 Body 参数**
               参数                  参数类型        描述

               error_code          String      错误码，如DQC.0000表示请求处理成
                                               功。

               error_msg           String      错误信息。

              状态码：500

<!-- PDF page 2948 -->

**表 9-76 响应 Body 参数**
                  参数                        参数类型                      描述

                  error_code                String                    错误码，如DQC.0000表示请求处理成
                                                                      功。

                  error_msg                 String                    错误信息。

## 请求示例
              无

## 响应示例
              状态码：200
              Success 返回的是InstanceVO
              {
                  "count" : 1,
                  "resources" : [ {
                    "id" : 1012386182149165000,
                    "name" : "test",
                    "category_id" : 0,
                    "schedule_status" : "NOT_START",
                    "schedule_period" : null,
                    "schedule_interval" : null,
                    "create_time" : 1661413275050,
                    "last_run_time" : null,
                    "creator" : "ei"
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

              public class ListConsistencyTaskSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");

<!-- PDF page 2949 -->

String projectId = "{project_id}";

                      ICredential auth = new BasicCredentials()
                           .withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ListConsistencyTaskRequest request = new ListConsistencyTaskRequest();
                      try {
                         ListConsistencyTaskResponse response = client.listConsistencyTask(request);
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
                     request = ListConsistencyTaskRequest()
                     response = client.list_consistency_task(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 2950 -->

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

                  request := &model.ListConsistencyTaskRequest{}
                  response, err := client.ListConsistencyTask(request)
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

                  200            Success 返回的是InstanceVO

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
