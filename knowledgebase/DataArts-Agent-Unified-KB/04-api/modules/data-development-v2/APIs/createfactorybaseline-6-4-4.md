---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "基线运维"
operation_id: "CreateFactoryBaseline"
method: "POST"
path: "/v2/{project_id}/factory/aiops/{instance_id}/baseline"
risk_level: "write"
deprecated: false
source_pages: [644, 645, 646, 647, 648, 649, 650, 651, 652]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.4.4 创建基线任务 - CreateFactoryBaseline

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 644 -->

## 功能介绍
              创建基线任务。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/factory/aiops/{instance_id}/baseline

<!-- PDF page 645 -->

**表 6-145 路径参数**

               参数             是否必选       参数类型     描述

               project_id     是          String   项目ID，获取方法请参见项目ID
                                                  和账号ID。

               instance_id    是          String   DataArts Studio实例ID，获取
                                                  方法请参见实例ID和工作空间
                                                  ID。

## 请求参数

**表 6-146 请求 Header 参数**

               参数             是否必选       参数类型     描述

               X-Auth-Token   否          String   IAM Token，通过调用IAM服务
                                                  获取用户Token接口获取（响应
                                                  消息头中X-Subject-Token的
                                                  值），使用Token认证时必选，
                                                  最小长度：0，最大长度：
                                                  4096。

               X-Project-Id   否          String   project_id，项目编号。获取方
                                                  法请参见项目ID和账号ID，
                                                  多project场景采用AK/SK认证的
                                                  接口请求，则该字段必选。

               workspace      是          String   工作空间ID，获取方法请参见实
                                                  例ID和工作空间ID。

               Content-Type   是          String   默认值：application/
                                                  json;charset=UTF-8
                                                  可选，有Body体的情况下必
                                                  选，没有Body体则无需填写和
                                                  校验。

**表 6-147 请求 Body 参数**

               参数             是否必选       参数类型     描述

               workspace_id   是          String   工作空间ID，获取方法请参见实
                                                  例ID和工作空间ID。

               name           是          String   基线任务名称。只能包含：英文
                                                  字母、数字、中文、中划线、下
                                                  划线和点号，且长度不超过128
                                                  位。

               owner_name     是          String   责任人用户名称。

<!-- PDF page 646 -->

参数              是否必选       参数类型           描述

               type            是          String         基线任务类型。取值为 DAY和
                                                         HOUR。

               sla_task_ids    是          Array of       保障作业ID列表，作业ID可通过
                                          strings        查询作业详情接口获取。

               priority        是          Integer        优先级，取值范围是1到5。

               buffer          是          Integer        预警余量。单位毫秒，取值范围
                                                         在0到86400000之间，且必须是
                                                         整数分钟级别的毫秒。

               enable          是          Boolean        是否生效，取值为true或者
                                                         false。默认为true。

               alarm_enable    是          Boolean        报警是否打开，取值为true或者
                                                         false，默认为true。

               sign_enable     是          Boolean        基线签署是否打开，取值为true
                                                         或者false。默认为false。

               sla_hour        是          String         天基线承诺小时。

               sla_min         是          String         天基线承诺分钟。

               baseline_alar   是          Boolean        基线报警是否打开，取值为true
               m_enable                                  或者false。

               smn_topics      否          Array of       SMN主题列表。
                                          SmnTopicReq
                                          uest objects

               event_smn_to    否          Array of       事件报警信息。
               pics                       SmnTopicReq
                                          uest objects

               event_alarm     否          Array of       事件告警开启类型，取值为
                                          strings        ERROR：出错，
                                                         SLOW_DOWN：变慢。

               period          否          Array of       当type取值为HOUR时，该值需
                                          PeriodObject   要填写。
                                          objects

**表 6-148 SmnTopicRequest**
               参数              是否必选       参数类型           描述

               name            是          String         主题名称。

               urn             是          String         smn urn，可以在SMN服务查看
                                                         对应主题的urn。

<!-- PDF page 647 -->

参数              是否必选         参数类型           描述

               notify_metho    是            String         告警方式：主题、责任人、值班
               d                                           表和钉钉机器人，取值如下：
                                                           ● SUBJECT: 主题
                                                           ● OWNER： 责任人
                                                           ● DUTY_SCHEDULE: 值班表
                                                           ● DINGDING: 钉钉机器人

               protocol        否            String         告警协议：短信、邮件、电话，
                                                           示例：["email"] "email"：邮件
                                                           传输协议,"sms"：短信传输协
                                                           议,"callnotify":语音,
                                                           "dingding":个人钉钉。

               other_persons   否            String         抄送人，示例：["lin","hua"]。

               max_send_tim    是            Integer        最大告警次数，取值为 [1,
               es                                          50]。

               send_interval   是            Integer        告警间隔，取值为[5, 60]，单
                                                           位：分钟。

               duty_schedule   否            String         值班表名称。
               _name

               smn_config_n    否            String         机器人名称。
               ame

**表 6-149 PeriodObject**

               参数              是否必选         参数类型           描述

               period_num      是            Integer        周期，取值为1到24。

               period_time     是            String         小时:分钟，样例：00:59

## 响应参数
              状态码：200

              成功，状态响应200。

              状态码：400

**表 6-150 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码。

<!-- PDF page 648 -->

参数                         参数类型                      描述

                  error_msg                  String                    错误描述。

## 请求示例
              创建基线任务。
              POST /v2/62099355b894428e8916573ae635f1f9/factory/aiops/65212faf-91e2-4914-a116-be71b1aaf49e/
              baseline

              {
                  "workspace_id" : "62fbba734e634c5087656fc3ff7adf34",
                  "name" : "3333334457",
                  "owner_name" : "test",
                  "type" : "DAY",
                  "sla_task_ids" : [ "935280" ],
                  "priority" : 3,
                  "buffer" : 3600000,
                  "enable" : true,
                  "alarm_enable" : true,
                  "sign_enable" : false,
                  "sla_hour" : "00",
                  "sla_min" : "00",
                  "baseline_alarm_enable" : true,
                  "smn_topics" : [ {
                    "name" : null,
                    "urn" : null,
                    "notify_method" : "DUTY_SCHEDULE",
                    "protocol" : "[\"sms\",\"email\",\"callnotify\"]",
                    "other_persons" : null,
                    "max_send_times" : 1,
                    "send_interval" : 60,
                    "duty_schedule_name" : "444",
                    "smn_config_name" : null
                  } ],
                  "event_alarm" : [ ]
              }

## 响应示例
              状态码：400
              失败，返回信息。
              {
                  "error_msg" : "The value of parameter [owner_name] does not exist, please check again its value.",
                  "error_code" : "DLF.21203"
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              创建基线任务。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;

<!-- PDF page 649 -->

import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class CreateFactoryBaselineSolution {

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
                   CreateFactoryBaselineRequest request = new CreateFactoryBaselineRequest();
                   request.withInstanceId("{instance_id}");
                   CreateBaselineRequest body = new CreateBaselineRequest();
                   List<SmnTopicRequest> listbodySmnTopics = new ArrayList<>();
                   listbodySmnTopics.add(
                       new SmnTopicRequest()
                          .withNotifyMethod("DUTY_SCHEDULE")
                          .withProtocol("["sms","email","callnotify"]")
                          .withMaxSendTimes(1)
                          .withSendInterval(60)
                          .withDutyScheduleName("444")
                   );
                   List<String> listbodySlaTaskIds = new ArrayList<>();
                   listbodySlaTaskIds.add("935280");
                   body.withSmnTopics(listbodySmnTopics);
                   body.withBaselineAlarmEnable(true);
                   body.withSlaMin("00");
                   body.withSlaHour("00");
                   body.withSignEnable(false);
                   body.withAlarmEnable(true);
                   body.withEnable(true);
                   body.withBuffer(3600000);
                   body.withPriority(3);
                   body.withSlaTaskIds(listbodySlaTaskIds);
                   body.withType("DAY");
                   body.withOwnerName("test");
                   body.withName("3333334457");
                   body.withWorkspaceId("62fbba734e634c5087656fc3ff7adf34");
                   request.withBody(body);
                   try {
                       CreateFactoryBaselineResponse response = client.createFactoryBaseline(request);
                       System.out.println(response.toString());
                   } catch (ConnectionException e) {
                       e.printStackTrace();
                   } catch (RequestTimeoutException e) {
                       e.printStackTrace();
                   } catch (ServiceResponseException e) {

<!-- PDF page 650 -->

e.printStackTrace();
                          System.out.println(e.getHttpStatusCode());
                          System.out.println(e.getRequestId());
                          System.out.println(e.getErrorCode());
                          System.out.println(e.getErrorMsg());
                      }
                  }
              }

## Python
              创建基线任务。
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
                     request = CreateFactoryBaselineRequest()
                     request.instance_id = "{instance_id}"
                     listSmnTopicsbody = [
                         SmnTopicRequest(
                            notify_method="DUTY_SCHEDULE",
                            protocol="["sms","email","callnotify"]",
                            max_send_times=1,
                            send_interval=60,
                            duty_schedule_name="444"
                         )
                     ]
                     listSlaTaskIdsbody = [
                         "935280"
                     ]
                     request.body = CreateBaselineRequest(
                         smn_topics=listSmnTopicsbody,
                         baseline_alarm_enable=True,
                         sla_min="00",
                         sla_hour="00",
                         sign_enable=False,
                         alarm_enable=True,
                         enable=True,
                         buffer=3600000,
                         priority=3,
                         sla_task_ids=listSlaTaskIdsbody,
                         type="DAY",
                         owner_name="test",
                         name="3333334457",
                         workspace_id="62fbba734e634c5087656fc3ff7adf34"
                     )

<!-- PDF page 651 -->

response = client.create_factory_baseline(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              创建基线任务。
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

                auth, err := basic.NewCredentialsBuilder().
                  WithAk(ak).
                  WithSk(sk).
                  WithProjectId(projectId).
                  SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

                hcClient, err := dataartsstudio.DataArtsStudioClientBuilder().
                   WithRegion(region.ValueOf("<YOUR REGION>")).
                   WithCredential(auth).
                   SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

                client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                request := &model.CreateFactoryBaselineRequest{}
                request.InstanceId = "{instance_id}"
                protocolSmnTopics:= "["sms","email","callnotify"]"
                dutyScheduleNameSmnTopics:= "444"
                var listSmnTopicsbody = []model.SmnTopicRequest{
                   {
                       NotifyMethod: "DUTY_SCHEDULE",
                       Protocol: &protocolSmnTopics,
                       MaxSendTimes: int32(1),
                       SendInterval: int32(60),
                       DutyScheduleName: &dutyScheduleNameSmnTopics,
                   },
                }

<!-- PDF page 652 -->

var listSlaTaskIdsbody = []string{
                      "935280",
                  }
                  request.Body = &model.CreateBaselineRequest{
                      SmnTopics: &listSmnTopicsbody,
                      BaselineAlarmEnable: true,
                      SlaMin: "00",
                      SlaHour: "00",
                      SignEnable: false,
                      AlarmEnable: true,
                      Enable: true,
                      Buffer: int32(3600000),
                      Priority: int32(3),
                      SlaTaskIds: listSlaTaskIdsbody,
                      Type: "DAY",
                      OwnerName: "test",
                      Name: "3333334457",
                      WorkspaceId: "62fbba734e634c5087656fc3ff7adf34",
                  }
                  response, err := client.CreateFactoryBaseline(request)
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

                  200           成功，状态响应200。

                  400           失败，返回信息。
