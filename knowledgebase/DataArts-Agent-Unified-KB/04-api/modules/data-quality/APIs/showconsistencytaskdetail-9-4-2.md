---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "对账作业接口"
operation_id: "ShowConsistencyTaskDetail"
method: "GET"
path: "/v2/{project_id}/quality/consistency-tasks/{id}"
risk_level: "read"
deprecated: false
source_pages: [2951, 2952, 2953, 2954, 2955, 2956, 2957]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.4.2 获取对账作业详情 - ShowConsistencyTaskDetail

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2951 -->

## 功能介绍
              获取对账作业详情。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/consistency-tasks/{id}

**表 9-77 路径参数**

               参数              是否必选             参数类型                描述

               project_id      是                String              项目ID，获取方法请参见项目ID
                                                                    和账号ID。

               id              是                String              对账作业ID。

## 请求参数

**表 9-78 请求 Header 参数**

               参数              是否必选             参数类型                描述

               workspace       是                String              DataArts Studio工作空间ID，
                                                                    获取方法请参见实例ID和工作空
                                                                    间ID。

               X-Auth-Token    是                String              IAM Token，Token获取请参见
                                                                    认证鉴权。

## 响应参数
              状态码：200

<!-- PDF page 2952 -->

**表 9-79 响应 Body 参数**
               参数                  参数类型              描述

               id                  Long              作业ID。

               name                String            作业名称。

               description         String            作业描述。

               category_id         Long              所属目录ID

               level               String            告警级别，SUGGEST表示提示，MINOR
                                                     表示一般，MAJOR表示严重，FATAL表
                                                     示致命。

               alarm_condition     String            统一告警条件。

               alarm_notify        Boolean           是否开启通知告警。

               alarm_notify_type   String            告警通知类型，TRIGGER_ALARM表示触
                                                     发告警，RUN_SUCCESS表示运行成功，
                                                     TRIGGER_ALARM_AND_RUNNING_SU
                                                     CCESS表示触发告警和运行成功。

               alarm_notify_topi   String            通知主题名
               c

               schedule_type       String            调度类型，ONCE表示单次调度，
                                                     PERIODIC表示周期性调度。

               schedule_period     String            调度周期，MINUTE表示按分钟调度，
                                                     HOUR表示按小时调度，DAY表示按天调
                                                     度，WEEK表示按周调度。

               schedule_interval   String            调度间隔，注意：当调度周期为分钟、
                                                     小时、天时，间隔时间为数字；而当调
                                                     度周期为周时，调度间隔为星期的英
                                                     文，如：每周一、周二调度时，
                                                     schedule_interval为
                                                     "MONDAY,TUESDAY"。

               schedule_start_ti   String            调度开始时间。
               me

               schedule_end_tim    String            调度结束时间。
               e

               create_time         Long              最近运行时间，13位时间戳（精确到毫
                                                     秒）。

               last_run_time       Long              最近运行时间，13位时间戳（精确到毫
                                                     秒）。

               sub_rules           Array of          子规则。
                                   ConsistencyRule
                                   DetailForOpenAp
                                   i objects

<!-- PDF page 2953 -->

**表 9-80 ConsistencyRuleDetailForOpenApi**
               参数                  参数类型                描述

               id                  Long                子规则ID。

               sub_rule_name       String              子规则名称。

               type                String              规则类型，SingleDatabase表示库级规
                                                       则，SingleTable表示表级规则，
                                                       SingleColumn表示字段级规则，
                                                       CrossColumn表示跨字段规则，
                                                       Customize表示自定义规则。

               template_id         Long                规则模板ID。

               connection          String              数据连接ID。

               connection_type     String              数据连接类型，DWS表示数据仓库服
                                                       务，Spark表示MRS服务的Spark组件、
                                                       Hive表示MRS服务的Hive组件等。

               databases           String              数据库名，当存在多个值时以逗号分
                                                       隔。

               sql                 String              自定义规则中的SQL脚本。

               tables              String              表名，当存在多个值时以逗号分隔。

               reference_tables    String              对照表名，当存在多个值时以逗号分
                                                       隔。

               columns             String              字段名，当存在多个值时以逗号分隔。

               reference_column    String              对照列名，当存在多个值时以逗号分
               s                                       隔。

               dimension           String              维度。

               queue               String              DLI队列。

               regular_expressio   String              当规则模板为正则表达式校验时的正则
               n                                       表达式。

               template_argume     String              模板参数。
               nts

               weight              Integer             规则权重。

               calculation_range   String              计算范围。

               calculation_range   String              计算范围SQL。
               _sql

               alarm_condition     String              告警表达式。

<!-- PDF page 2954 -->

状态码：400

**表 9-81 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DQC.0000表示请求处理成
                                                                    功。

                  error_msg                String                   错误信息。

              状态码：500

**表 9-82 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DQC.0000表示请求处理成
                                                                    功。

                  error_msg                String                   错误信息。

## 请求示例
              无

## 响应示例
              状态码：200
              Success 返回的是 InstanceVO。
              {
                  "id" : 1012386182149165000,
                  "name" : "test",
                  "description" : "",
                  "level" : "SUGGEST",
                  "alarm_condition" : null,
                  "alarm_notify" : false,
                  "alarm_notify_type" : null,
                  "alarm_notify_topic" : null,
                  "schedule_type" : "ONCE",
                  "schedule_period" : null,
                  "schedule_interval" : null,
                  "schedule_start_time" : null,
                  "schedule_end_time" : null,
                  "category_id" : 0,
                  "create_time" : 1661413275050,
                  "last_run_time" : null,
                  "sub_rules" : [ {
                    "id" : 1012386182602149900,
                    "sub_rule_name" : "qew",
                    "type" : "SingleTable",
                    "connection" : "43b9e6315eda4918970cfcbbbfb74cb1",
                    "connection_type" : "DWS",
                    "databases" : "1_database",
                    "sql" : "",

<!-- PDF page 2955 -->

"tables" : "1_database.dqc_test2",
                    "reference_tables" : null,
                    "columns" : "",
                    "reference_columns" : null,
                    "dimension" : null,
                    "queue" : "dlf_notdelete",
                    "regular_expression" : null,
                    "template_arguments" : null,
                    "weight" : 5,
                    "calculation_range" : "FULL_SCAN",
                    "calculation_range_sql" : "",
                    "alarm_condition" : "${1_1}>${2_1}",
                    "template_id" : 1
                  }, {
                    "id" : 1012386182631510000,
                    "sub_rule_name" : "qew",
                    "type" : "SingleTable",
                    "connection" : "43b9e6315eda4918970cfcbbbfb74cb1",
                    "connection_type" : "DWS",
                    "databases" : "1_database",
                    "sql" : "",
                    "tables" : "1_database.dqc_test2",
                    "reference_tables" : null,
                    "columns" : "",
                    "reference_columns" : null,
                    "dimension" : null,
                    "queue" : "dlf_notdelete",
                    "regular_expression" : null,
                    "template_arguments" : null,
                    "weight" : 5,
                    "calculation_range" : "FULL_SCAN",
                    "calculation_range_sql" : "",
                    "alarm_condition" : "${1_1}>${2_1}",
                    "template_id" : 1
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

              public class ShowConsistencyTaskDetailSolution {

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

<!-- PDF page 2956 -->

.withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowConsistencyTaskDetailRequest request = new ShowConsistencyTaskDetailRequest();
                      request.withId("{id}");
                      try {
                         ShowConsistencyTaskDetailResponse response = client.showConsistencyTaskDetail(request);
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
                     request = ShowConsistencyTaskDetailRequest()
                     request.id = "{id}"
                     response = client.show_consistency_task_detail(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              package main

<!-- PDF page 2957 -->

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

                  request := &model.ShowConsistencyTaskDetailRequest{}
                  request.Id = "{id}"
                  response, err := client.ShowConsistencyTaskDetail(request)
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

                  200            Success 返回的是 InstanceVO。

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
