---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "基线运维"
operation_id: "ListSearchFactoryEvents"
method: "GET"
path: "/v2/{project_id}/factory/aiops/{instance_id}/event"
risk_level: "read"
deprecated: false
source_pages: [625, 626, 627, 628, 629, 630, 631]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.4.1 查询事件列表 - ListSearchFactoryEvents

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 625 -->

## 功能介绍
              查询事件列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/factory/aiops/{instance_id}/event

**表 6-125 路径参数**

               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

               instance_id     是                String          DataArts Studio实例ID，获取
                                                                方法请参见实例ID和工作空间
                                                                ID。

<!-- PDF page 626 -->

**表 6-126 Query 参数**
               参数             是否必选       参数类型      描述

               workspace_id   是          String    工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

               name           否          String    基线任务名称。

               task_name      否          String    作业名称

               owner_name     否          String    责任人名称。

               type           否          String    事件类型:
                                                   ● ERROR: 出错
                                                   ● SLOW_DOWN: 变慢
                                                   默认查询全部事件类型。

               status         否          String    事件状态:
                                                   ● NEW_DISCOVERY: 新发现
                                                   ● PROCESSING: 处理中
                                                   ● RESTORED: 已恢复
                                                   ● IGNORED: 已忽略

               order_by       否          String    排序规则，示例
                                                   happen_time_ms asc asc，表
                                                   示按照优先级升序排序，有如下
                                                   取值：
                                                   ● happen_time_ms asc asc: 按
                                                     照触发事件升序。
                                                   ● happen_time_ms asc desc:
                                                     按照触发事件降序。
                                                   默认不排序。

               start_time     否          Long      创建时间检索区间，起始时间
                                                   戳，单位毫秒。默认为当天0点
                                                   0分0秒，当end_time有值时，
                                                   该值不能为空。

               end_time       否          Long      创建时间检索区间，终止时间
                                                   戳，单位毫秒。默认为当天23
                                                   点59分59秒，当start_time有值
                                                   时，该值不能为空，最大查询范
                                                   围为180天。

               offset         否          Integer   分页列表的页数，默认值为1。
                                                   取值范围大于等于1。

               limit          否          Integer   分页返回结果，指定每页最大记
                                                   录数。范围[1,100]
                                                   默认值：10

<!-- PDF page 627 -->

## 请求参数

**表 6-127 请求 Header 参数**

               参数              是否必选           参数类型           描述

               X-Auth-Token    否              String         IAM Token，通过调用IAM服务
                                                             获取用户Token接口获取（响应
                                                             消息头中X-Subject-Token的
                                                             值），使用Token认证时必选，
                                                             最小长度：0，最大长度：
                                                             4096。

               X-Project-Id    否              String         project_id，项目编号。获取方
                                                             法请参见项目ID和账号ID，
                                                             多project场景采用AK/SK认证的
                                                             接口请求，则该字段必选。

               workspace       是              String         工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

## 响应参数
              状态码：200

**表 6-128 响应 Body 参数**

               参数                  参数类型                描述

               events              Array of events     事件。
                                   objects

               total               Integer             总数。

**表 6-129 events**

               参数                  参数类型                描述

               id                  String              事件ID。

               name                String              事件名称。

               type                String              事件类型，取值为ERROR和
                                                       SLOW_DOWN。

               status              String              事件状态，取值为NEW_DISCOVERY、
                                                       PROCESSING、RESTORED和
                                                       IGNORED。

               baseline_name       String              基线任务名称。

<!-- PDF page 628 -->

参数                      参数类型                     描述

                  task_name               String                   作业名称。

                  task_id                 String                   作业ID。

                  task_version            Integer                  作业版本号。

                  happen_time             Integer                  发生时间戳，单位毫秒。

                  owner_name              String                   责任人用户名称。

              状态码：400

**表 6-130 响应 Body 参数**
                  参数                      参数类型                     描述

                  error_code              String                   错误码。

                  error_msg               String                   错误描述。

## 请求示例
              查询事件列表。
              GET /v2/62099355b894428e8916573ae635f1f9/factory/aiops/65212faf-91e2-4914-a116-be71b1aaf49e/
              event

## 响应示例
              状态码：200
              调用成功的响应体。
              {
                  "total" : 38,
                  "events" : [ {
                    "id" : "1088289210953121954",
                    "name" : "4031_shell#Thu Dec 18 06:26:32 CST 2025#ERROR",
                    "type" : "ERROR",
                    "status" : "NEW_DISCOVERY",
                    "baseline_name" : "4031_shell",
                    "task_name" : "job_4031_shell",
                    "task_id" : "935334",
                    "task_version" : 3,
                    "happen_time" : 1766010392378,
                    "owner_name" : "zhuangzhaodian"
                  }, {
                    "id" : "2147524399834547463",
                    "name" : "4541_shell#Wed Dec 17 23:26:48 CST 2025#ERROR",
                    "type" : "ERROR",
                    "status" : "NEW_DISCOVERY",
                    "baseline_name" : "4541_shell",
                    "task_name" : "job_0047111_shell",
                    "task_id" : "935332",
                    "task_version" : 14,
                    "happen_time" : 1765985208900,

<!-- PDF page 629 -->

"owner_name" : "zhuangzhaodian"
                  }]
              }

              状态码：400
              调用失败的返回体。
              {
                  "error_msg" : "The value of parameter [workspace_id] does not exist, please check again its value.",
                  "error_code" : "DLF.21203"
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

              public class ListSearchFactoryEventsSolution {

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
                      ListSearchFactoryEventsRequest request = new ListSearchFactoryEventsRequest();
                      request.withInstanceId("{instance_id}");
                      try {
                         ListSearchFactoryEventsResponse response = client.listSearchFactoryEvents(request);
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

<!-- PDF page 630 -->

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
                     request = ListSearchFactoryEventsRequest()
                     request.instance_id = "{instance_id}"
                     response = client.list_search_factory_events(request)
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

                  auth, err := basic.NewCredentialsBuilder().
                    WithAk(ak).
                    WithSk(sk).
                    WithProjectId(projectId).
                    SafeBuild()

<!-- PDF page 631 -->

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

                  request := &model.ListSearchFactoryEventsRequest{}
                  request.InstanceId = "{instance_id}"
                  response, err := client.ListSearchFactoryEvents(request)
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
                  状态码             描述

                  200             调用成功的响应体。

                  400             调用失败的返回体。
