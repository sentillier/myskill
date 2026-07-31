---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "ShowInstanceInfos"
method: "GET"
path: "/v1/{project_id}/datamap/node/{task_id}/instances"
risk_level: "read"
deprecated: false
source_pages: [3280, 3281, 3282, 3283, 3284, 3285]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.11 产出信息(邀测) - ShowInstanceInfos

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3280 -->

## 功能介绍
              查询表相关的作业算子运行实例信息，该接口功能处于邀测阶段，后续将随功能公测
              将逐步开放。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/datamap/node/{task_id}/instances

**表 10-392 路径参数**
               参数              是否必选           参数类型            描述

               project_id      是              String          项目ID，获取方法请参见项目ID
                                                              和账号ID。

               task_id         是              String          作业算子id，表关联作业算子列
                                                              表接口响应体的task_id。

**表 10-393 Query 参数**
               参数              是否必选           参数类型            描述

               workspace_id    否              String          空间ID，表关联作业算子列表接
                                                              口响应体的workspace_id。

               job_name        是              String          作业算子名称，表关联作业算子
                                                              列表接口响应体的job_name。

               start_time      是              Number          搜索参数时间范围的开始时间，
                                                              例：1705248000000。

               end_time        是              Number          搜索参数时间范围的结束时间,
                                                              例：1705311669796

               offset          是              Integer         分页参数偏移量。

               limit           是              Integer         分页参每页数量。

<!-- PDF page 3281 -->

## 请求参数

**表 10-394 请求 Header 参数**

               参数             是否必选          参数类型          描述

               X-Auth-Token   是             String        用户Token，使用Token认证时
                                                          必选。通过调用IAM服务的“获
                                                          取用户Token”接口获取响应消
                                                          息头中X-Subject-Token的值。

               instance       是             String        实例ID，获取方法请参见实例ID
                                                          和工作空间ID。

## 响应参数
              状态码：200

**表 10-395 响应 Body 参数**

               参数                 参数类型               描述

               status_code        Integer            响应码。

               body               String             响应体。

               header_map         Object             响应头信息。

              状态码：400

**表 10-396 响应 Body 参数**

               参数                 参数类型               描述

               error_code         String             错误码。

               error_msg          String             错误描述。

              状态码：401

**表 10-397 响应 Body 参数**

               参数                 参数类型               描述

               error_code         String             错误码。

               error_msg          String             错误描述。

<!-- PDF page 3282 -->

状态码：403

**表 10-398 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

              状态码：404

**表 10-399 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

              状态码：500

**表 10-400 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              OK。
              {
                "status_code" : 200,
                "body" : "{\n\t\"msg\":\"success\",\n\t\"rows\":[\n\t\t{\n\t\t\t\"endTime\":0,\n\t\t\t\"executionLogPath
              \":\"obs://dlf-log-0833a5737480d53b2f25c010dc1a7b88/b88c445407b24283aa949f9833a38fd8/etl-dli2dws/
              2024-01-11_09_01_39.684/ETL_Job_dli2dws/ETL_Job_dli2dws.job\",\n\t\t\t\"failCount\":-1,\n\t\t\t
              \"forceSuccess\":0,\n\t\t\t\"inputRowCount\":-1,\n\t\t\t\"jobId\":1,\n\t\t\t\"jobName\":\"ETL_Job_dli2dws\",\n
              \t\t\t\"outputRowCount\":-1,\n\t\t\t\"owner\":\"username\",\n\t\t\t\"planTime\":1704934907000,\n\t\t\t
              \"retryTimes\":0,\n\t\t\t\"runningData\":\"{\\\"obsDataPath\\\":\\\"obs://dlf-
              log-0833a5737480d53b2f25c010dc1a7b88/1e490376-4778-3a55-
              a2f5-76b4ac707a87/20240111090152_YqBe/obsData/\\\",\\\"jobId\\\":\\\"ca7ec295-0fe7-4fe9-
              bb2e-30f946334b28\\\",\\\"dliCurrentStep\\\":\\\"1\\\",\\\"firstTimeEtlSqlList\\\":\\\"Create table if NOT
              EXISTS wk.wk_shuju_temp_20240111090152_RVo0 (\\\\n num int,\\\\n sno string,\\\\n name string\\\\n)
              using csv options(\\\\n path 'obs://dlf-log-0833a5737480d53b2f25c010dc1a7b88/1e490376-4778-3a55-

<!-- PDF page 3283 -->

a2f5-76b4ac707a87/20240111090152_YqBe/obsData/',mode 'DROPMALFORMED'\\\\n);\\\\nINSERT into
              TABLE wk.wk_shuju_temp_20240111090152_RVo0\\\\n select\\\\n                num,\\\\n     sno,\\\\n   name\\\\n
              from wk.wk_shuju ;\\\\ndrop table if exists wk.wk_shuju_temp_20240111090152_RVo0;\\\",\\\"type\\\":\\
              \"DLI\\\"}\",\n\t\t\t\"runningParam\":\"{\\\"total\\\":1,\\\"rows\\\":[{\\\"name\\\":\\\"运行参数\\\",\\\"value\\
              \":\\\"com.hwclouds.dataide.lts.plugins.hwclouds.etl.ETLJobRunner;dps;dps\\\"}]}\",\n\t\t\t\"runningTime
              \":0,\n\t\t\t\"speed\":0.0,\n\t\t\t\"startTime\":1704934916000,\n\t\t\t\"status\":\"running\",\n\t\t\t
              \"submitTime\":1704934907691,\n\t\t\t\"taskId\":937987,\n\t\t\t\"taskName\":\"etl-dli2dws\",\n\t\t\t
              \"taskRunningLogId\":126074594,\n\t\t\t\"type\":\"ETLJob\",\n\t\t\t\"workspaceId
              \":\"b88c445407b24283aa949f9833a38fd8\",\n\t\t\t\"workspaceName\":\"kw_test\"\n\t\t}\n\t],\n\t\"success
              \":true,\n\t\"total\":1\n}",
                "header_map" : {
                  "Keep-Alive" : "timeout=20",
                  "Server" : "CloudMiddleWareTomcat",
                  "X-Request-Id" : "e8c092e7-2acf-4f26-ab84-80f296352d99-1704936562490-scheduler03",
                  "X-Content-Type-Options" : "nosniff",
                  "Connection" : "keep-alive",
                  "Pragma" : "no-cache",
                  "Date" : "Thu, 11 Jan 2024 01:29:22 GMT",
                  "X-Frame-Options" : "SAMEORIGIN",
                  "Cache-Control" : "no-cache, no-store, must-revalidate",
                  "Expires" : "Thu, 01 Jan 1970 00:00:00 GMT",
                  "X-XSS-Protection" : "1; mode=block",
                  "Content-Length" : "1692",
                  "Content-Type" : "application/json;charset=UTF-8"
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

              public class ShowInstanceInfosSolution {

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
                   ShowInstanceInfosRequest request = new ShowInstanceInfosRequest();
                   request.withTaskId("{task_id}");

<!-- PDF page 3284 -->

try {
                         ShowInstanceInfosResponse response = client.showInstanceInfos(request);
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
                     request = ShowInstanceInfosRequest()
                     request.task_id = "{task_id}"
                     response = client.show_instance_infos(request)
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

<!-- PDF page 3285 -->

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

                  request := &model.ShowInstanceInfosRequest{}
                  request.TaskId = "{task_id}"
                  response, err := client.ShowInstanceInfos(request)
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

                  500            InternalServerError。
