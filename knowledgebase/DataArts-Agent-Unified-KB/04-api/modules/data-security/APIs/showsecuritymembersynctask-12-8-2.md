---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "用户同步接口"
operation_id: "ShowSecurityMemberSyncTask"
method: "GET"
path: "/v1/{project_id}/security/member-sync-tasks/{task_id}"
risk_level: "read"
deprecated: false
source_pages: [3981, 3982, 3983, 3984, 3985, 3986]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.8.2 查询单个用户同步任务 - ShowSecurityMemberSyncTask

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3981 -->

## 功能介绍
              查询单个用户同步任务。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/member-sync-tasks/{task_id}

**表 12-260 路径参数**

               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

               task_id         是               String          用户同步任务id。

## 请求参数

**表 12-261 请求 Header 参数**

               参数              是否必选            参数类型            描述

               workspace       是               String          工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

               X-Auth-Token    是               String          IAM Token，通过调用IAM服务
                                                               获取用户Token接口获取（响应
                                                               消息头中X-Subject-Token的
                                                               值）使用Token认证时必选。

## 响应参数
              状态码：200

<!-- PDF page 3982 -->

**表 12-262 响应 Body 参数**
               参数                  参数类型       描述

               id                  String     用户同步任务id。

               project_id          String     项目ID。

               domain_id           String     租户ID。

               instance_id         String     实例ID。

               data_connection_    String     数据连接工作空间ID。
               workspace

               cluster_type        String     集群类型
                                              ● MRS集群
                                              ● DWS集群

               data_connection_i   String     数据连接id。
               d

               data_connection_    String     数据连接名称。
               name

               cluster_id          String     集群id。

               cluster_name        String     集群名称。

               schedule_start_ho   Integer    调度开始时间, 单位为小时, 0~23。
               ur

               schedule_end_hou    Integer    调度结束时间, 单位为小时, 0~23。
               r

               schedule_period     String     调度周期
                                              ● MINUTE 分钟为单位调度
                                              ● HOUR 小时为单位调度

               schedule_interval   Integer    调度间隔。

               schedule_status     String     调度状态
                                              ● NOT_SCHEDULE 未启用任务调度
                                              ● SCHEDULING 任务调度中

               sync_status         String     同步状态
                                              ● UNKNOWN 未知
                                              ● NOT_SYNC 未同步
                                              ● SYNCING 同步中
                                              ● SYNC_SUCCESS 同步成功
                                              ● SYNC_FAIL 同步失败

               sync_msg            String     同步日志。

<!-- PDF page 3983 -->

参数                      参数类型                       描述

                  sync_time               Long                       同步时间。

                  create_time             Long                       创建时间。

                  create_user             String                     创建者。

                  update_time             Long                       更新时间。

                  update_user             String                     更新者。

              状态码：400

**表 12-263 响应 Body 参数**
                  参数                      参数类型                       描述

                  error_code              String                     错误码。

                  error_msg               String                     错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              OK
              {
                "cluster_id" : "c94a9133-ef65-47ad-9483-bfa8c5eaa101",
                "cluster_name" : "dws_ssl_4autotest_nomodify",
                "cluster_type" : "DWS",
                "create_time" : 1710856132000,
                "create_user" : "ei_dayu_xxxx_01",
                "data_connection_id" : "3190d3fa8bad4de19c20572b181eb00c",
                "data_connection_name" : "dws_0319",
                "data_connection_workspace" : "f7bc8f2a71524d268c4293974e3dc35b",
                "domain_id" : "0833a5736980d53b0f22c0102ffcbfc0",
                "id" : "088c2b59114405ab4fbc0df5bd05202b",
                "instance_id" : "dd97167b873d4a79b2aad54d4370a3bc",
                "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
                "schedule_end_hour" : 6,
                "schedule_interval" : 4,
                "schedule_period" : "HOUR",
                "schedule_start_hour" : 0,
                "schedule_status" : "NOT_SCHEDULE",
                "sync_msg" : "[2024-03-20 10:25:54] ===> Submit job to datamanager failed:[{\"duration\":0.0,\"jobId
              \":\"9324a84d-e151-44ee-aafc-c6a6c2084b0c\",\"jobType\":\"\",\"message\":\"ERROR: role \\
              \"iam_group_xxxx\\\" cannot be dropped because some objects depend on it\\n Detail: target of row level
              security policy dls_xxxx_userANDgroups on table all_data_type_0805_03\\ntarget of row level security policy
              dls_xxxx_ALLgroups on table all_data_type_0805_03\\ntarget of row level security policy dls_xxxx_asdasdsd
              on table absx\",\"rowCount\":0,\"rows\":[],\"schema\":[],\"status\":\"FAILED\",\"totalRowCount\":0}]",
                "sync_status" : "SYNC_FAIL",
                "sync_time" : 1710901516000,

<!-- PDF page 3984 -->

"update_time" : 1710856132000,
                  "update_user" : "ei_dayu_xxxx_01"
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

              public class ShowSecurityMemberSyncTaskSolution {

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
                       ShowSecurityMemberSyncTaskRequest request = new ShowSecurityMemberSyncTaskRequest();
                       request.withTaskId("{task_id}");
                       try {
                          ShowSecurityMemberSyncTaskResponse response = client.showSecurityMemberSyncTask(request);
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

<!-- PDF page 3985 -->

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
                   request = ShowSecurityMemberSyncTaskRequest()
                   request.task_id = "{task_id}"
                   response = client.show_security_member_sync_task(request)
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

                request := &model.ShowSecurityMemberSyncTaskRequest{}
                request.TaskId = "{task_id}"

<!-- PDF page 3986 -->

response, err := client.ShowSecurityMemberSyncTask(request)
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
                  状态码           描述

                  200           OK

                  400           Bad Request
