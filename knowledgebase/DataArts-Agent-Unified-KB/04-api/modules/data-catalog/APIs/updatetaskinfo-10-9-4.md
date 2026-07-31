---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "元数据采集任务接口"
operation_id: "UpdateTaskInfo"
method: "PUT"
path: "/v3/{project_id}/metadata/tasks/{task_id}"
risk_level: "write"
deprecated: false
source_pages: [3181, 3182, 3183, 3184, 3185, 3186, 3187, 3188]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.9.4 编辑采集任务 - UpdateTaskInfo

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3181 -->

## 功能介绍
              编辑采集任务。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3182 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v3/{project_id}/metadata/tasks/{task_id}

**表 10-261 路径参数**

               参数              是否必选            参数类型           描述

               project_id      是               String         项目ID，获取方法请参见项目ID
                                                              和账号ID。

               task_id         是               String         任务id。

## 请求参数

**表 10-262 请求 Header 参数**

               参数              是否必选            参数类型           描述

               X-Auth-Token    是               String         用户Token，使用Token认证时
                                                              必选。通过调用IAM服务的“获
                                                              取用户Token”接口获取响应消
                                                              息头中X-Subject-Token的值。

               workspace       是               String         工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

**表 10-263 请求 Body 参数**

               参数              是否必选            参数类型           描述

               id              否               String         任务id。

               name            是               String         任务名称。

               description     否               String         任务描述。

               user_id         是               String         用户id。

               create_time     否               String         创建时间。

               project_id      否               String         产品id。

               dir_id          是               String         目录id。

<!-- PDF page 3183 -->

参数              是否必选       参数类型           描述

               schedule_conf   是          SchedulerInf   调度信息。
               ig                         o object

               parameter_co    否          Array of       自定义元数据信息。
               nfig                       CustomMeta
                                          data objects

               update_time     否          String         修改时间。

               user_name       否          String         用户名。

               path            否          String         路径。

               last_run_time   否          String         最后一次执行时间。

               start_time      否          String         开始时间。

               end_time        否          String         结束时间。

               next_run_time   否          String         下一次执行时间。

               duty_person     否          String         责任人。

               update_type     否          String         修改类型。

               data_source_t   是          String         数据来源类型。
               ype

               task_config     是          Object         任务信息Map(String, Object)。
                                                         key：属性名称，value：属性
                                                         值。

               data_source_    否          String         数据来源工作空间id。
               workspace_id

**表 10-264 SchedulerInfo**
               参数              是否必选       参数类型           描述

               cron_expressi   否          String         表达式。
               on

               end_time        否          String         结束时间。

               max_time_out    否          Integer        最大超时时间。

               interval        否          String         间隔。

               schedule_type   否          String         调度类型。

               start_time      否          String         开始时间。

               job_id          否          Integer        工作id。

               enabled         否          Integer        启用。

<!-- PDF page 3184 -->

**表 10-265 CustomMetadata**

               参数            是否必选         参数类型          描述

               description   否            String        描述。

               type          否            String        类型。

               task_id       否            String        任务id。

## 响应参数
              状态码：200

              OK。

              状态码：400

**表 10-266 响应 Body 参数**

               参数                参数类型              描述

               error_code        String            错误码。

               error_msg         String            错误描述。

              状态码：401

**表 10-267 响应 Body 参数**

               参数                参数类型              描述

               error_code        String            错误码。

               error_msg         String            错误描述。

              状态码：403

**表 10-268 响应 Body 参数**

               参数                参数类型              描述

               error_code        String            错误码。

               error_msg         String            错误描述。

              状态码：404

<!-- PDF page 3185 -->

**表 10-269 响应 Body 参数**
                  参数                      参数类型                        描述

                  error_code              String                      错误码。

                  error_msg               String                      错误描述。

## 请求示例
              {
                  "id" : null,
                  "data_source_type" : "DLI",
                  "description" : "",
                  "name" : "test采集110",
                  "user_id" : "0833a573fe80d5401f6dc010a775569a",
                  "dir_id" : "0",
                  "task_config" : {
                    "data_connection_name" : "dli_test",
                    "data_connection_id" : "14bb947454e64de784eadaab759081e8",
                    "databaseName" : [ "ygy1" ],
                    "tableName" : [ "ygy1.ygy" ],
                    "alive_object_policy" : "3",
                    "deleted_object_policy" : "3",
                    "enableDataProfile" : false,
                    "enableDataClassification" : false,
                    "enable_table_filter_by_regex" : false
                  },
                  "schedule_config" : {
                    "schedule_type" : "RUN_ONCE",
                    "max_time_out" : 10
                  }
              }

## 响应示例
              无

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

              public class UpdateTaskInfoSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running

<!-- PDF page 3186 -->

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
                      UpdateTaskInfoRequest request = new UpdateTaskInfoRequest();
                      request.withTaskId("{task_id}");
                      try {
                         UpdateTaskInfoResponse response = client.updateTaskInfo(request);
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
                     request = UpdateTaskInfoRequest()
                     request.task_id = "{task_id}"
                     response = client.update_task_info(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)

<!-- PDF page 3187 -->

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

                  request := &model.UpdateTaskInfoRequest{}
                  request.TaskId = "{task_id}"
                  response, err := client.UpdateTaskInfo(request)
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

<!-- PDF page 3188 -->

状态码          描述

               404          Not Found。
