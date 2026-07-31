---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "元数据采集任务接口"
operation_id: "ShowTaskInfo"
method: "GET"
path: "/v3/{project_id}/metadata/tasks/{task_id}"
risk_level: "read"
deprecated: false
source_pages: [3175, 3176, 3177, 3178, 3179, 3180, 3181]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.9.3 查询采集任务详情 - ShowTaskInfo

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3175 -->

## 功能介绍
              查询采集任务详情。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v3/{project_id}/metadata/tasks/{task_id}

**表 10-252 路径参数**

               参数              是否必选            参数类型           描述

               project_id      是               String         项目ID，获取方法请参见项目ID
                                                              和账号ID。

               task_id         是               String         任务id。

<!-- PDF page 3176 -->

## 请求参数

**表 10-253 请求 Header 参数**

               参数                是否必选           参数类型           描述

               X-Auth-Token      是              String         用户Token，使用Token认证时
                                                               必选。通过调用IAM服务的“获
                                                               取用户Token”接口获取响应消
                                                               息头中X-Subject-Token的值。

               workspace         是              String         工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

## 响应参数
              状态码：200

**表 10-254 响应 Body 参数**

               参数                    参数类型                描述

               id                    String              任务id。

               name                  String              任务名称。

               description           String              任务描述。

               user_id               String              用户id。

               create_time           String              创建时间。

               project_id            String              产品id。

               dir_id                String              目录id。

               schedule_config       SchedulerInfo       调度信息。
                                     object

               parameter_config      Array of            自定义元数据信息。
                                     CustomMetadata
                                     objects

               update_time           String              修改时间。

               user_name             String              用户名。

               path                  String              路径。

               last_run_time         String              最后一次执行时间。

               start_time            String              开始时间。

               end_time              String              结束时间。

               next_run_time         String              下一次执行时间。

<!-- PDF page 3177 -->

参数                 参数类型       描述

               duty_person        String     责任人。

               update_type        String     修改类型。

               data_source_type   String     数据来源类型。

               task_config        Object     任务信息Map(String, Object)。key：属
                                             性名称，value：属性值。

               data_source_work   String     数据来源工作空间id。
               space_id

**表 10-255 SchedulerInfo**

               参数                 参数类型       描述

               cron_expression    String     表达式。

               end_time           String     结束时间。

               max_time_out       Integer    最大超时时间。

               interval           String     间隔。

               schedule_type      String     调度类型。

               start_time         String     开始时间。

               job_id             Integer    工作id。

               enabled            Integer    启用。

**表 10-256 CustomMetadata**

               参数                 参数类型       描述

               description        String     描述。

               type               String     类型。

               task_id            String     任务id。

              状态码：400

**表 10-257 响应 Body 参数**

               参数                 参数类型       描述

               error_code         String     错误码。

<!-- PDF page 3178 -->

参数                         参数类型      描述

                  error_msg                  String    错误描述。

              状态码：401

**表 10-258 响应 Body 参数**
                  参数                         参数类型      描述

                  error_code                 String    错误码。

                  error_msg                  String    错误描述。

              状态码：403

**表 10-259 响应 Body 参数**
                  参数                         参数类型      描述

                  error_code                 String    错误码。

                  error_msg                  String    错误描述。

              状态码：404

**表 10-260 响应 Body 参数**
                  参数                         参数类型      描述

                  error_code                 String    错误码。

                  error_msg                  String    错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              OK。
              {
                  "create_time" : "1663573720930",
                  "data_source_type" : "HIVE",
                  "data_source_workspace_id" : null,

<!-- PDF page 3179 -->

"description" : "",
                  "dir_id" : "0",
                  "duty_person" : "user_demo",
                  "end_time" : "0",
                  "id" : "8a9480ed8353e491018354b87f63009e",
                  "last_run_time" : "1663574072000",
                  "name" : "采集验证一汽大众需求",
                  "next_run_time" : "0",
                  "parameter_config" : [ ],
                  "path" : "",
                  "project_id" : null,
                  "schedule_config" : [ {
                    "cron_expression" : null,
                    "enabled" : 4,
                    "end_time" : null,
                    "interval" : null,
                    "job_id" : 261593,
                    "max_time_out" : 60,
                    "schedule_type" : "RUN_ONCE",
                    "start_time" : null
                  } ],
                  "start_time" : "0",
                  "task_config" : [ ],
                  "update_time" : "1663573720930",
                  "update_type" : null,
                  "user_id" : "0833a573fe80d5401f6dc010a775569a",
                  "user_name" : "user_demo"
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

              public class ShowTaskInfoSolution {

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

<!-- PDF page 3180 -->

ShowTaskInfoRequest request = new ShowTaskInfoRequest();
                      request.withTaskId("{task_id}");
                      try {
                         ShowTaskInfoResponse response = client.showTaskInfo(request);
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
                     request = ShowTaskInfoRequest()
                     request.task_id = "{task_id}"
                     response = client.show_task_info(request)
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

<!-- PDF page 3181 -->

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

                  request := &model.ShowTaskInfoRequest{}
                  request.TaskId = "{task_id}"
                  response, err := client.ShowTaskInfo(request)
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
