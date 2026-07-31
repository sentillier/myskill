---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "ListFactoryPendingItems"
method: "GET"
path: "/v2/{project_id}/factory/pending-items"
risk_level: "read"
deprecated: false
source_pages: [537, 538, 539, 540, 541, 542, 543]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.5 查询待发布包列表 - ListFactoryPendingItems

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 537 -->

## 功能介绍
              查询待发布包列表

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/factory/pending-items

**表 6-26 路径参数**

               参数                   是否必选                 参数类型          描述

               project_id           是                    String        项目ID，获取方法请参见项目ID
                                                                       和账号ID。

**表 6-27 Query 参数**

               参数                   是否必选                 参数类型          描述

               submit_user_n        否                    String        提交人。
               ame

               item_name            否                    String        任务名称。

               update_type          否                    String        变更类型。

               task_type            否                    String        任务类型。

               start_time           否                    String        开始时间。

<!-- PDF page 538 -->

参数             是否必选           参数类型           描述

               end_time       否              String         结束时间。

               limit          否              Integer        分页返回结果，指定每页最大记
                                                            录数。范围[1,100]
                                                            默认值：10

               offset         否              Integer        分页列表的页数，默认值为0。
                                                            取值范围大于等于0。

## 请求参数

**表 6-28 请求 Header 参数**
               参数             是否必选           参数类型           描述

               workspace      是              String         工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               X-Auth-Token   否              String         IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值），使用Token认证时必选，
                                                            最小长度：0，最大长度：
                                                            4096。

               X-Project-Id   否              String         project_id，项目编号。获取方
                                                            法请参见项目ID和账号ID，
                                                            多project场景采用AK/SK认证的
                                                            接口请求，则该字段必选。

## 响应参数
              状态码：200

**表 6-29 响应 Body 参数**
               参数                 参数类型                 描述

               data               Array of data        待发布包信息
                                  objects

               total              Integer              待发布包数量

<!-- PDF page 539 -->

**表 6-30 data**
               参数                      参数类型                    描述

               deployed_version        Integer                 已发布节点版本

               item_name               String                  任务名称

               package_flag            Integer                 打包状态，0表示未打包。

               pending_item_id         String                  待发布包ID

               pending_version         Integer                 待发布包版本

               project_id              String                  租户id+空间id

               submit_timestam         Long                    提交时间
               p

               submit_user_id          String                  提交人id

               submit_user_nam         String                  提交人名称
               e

               task_id                 String                  任务id

               task_type               Integer                 任务类型，取值为1和2。
                                                               1: job
                                                               2: script

               update_type             Integer                 变更类型，取值为1，2和3.
                                                               1: 新增
                                                               2: 变更
                                                               3: 删除

              状态码：400

**表 6-31 响应 Body 参数**
               参数                      参数类型                    描述

               error_code              String                  错误码。

               error_msg               String                  错误描述。

## 请求示例
              查询待发布包列表
              GET /v2/62099355b894428e8916573ae635f1f9/factory/pending-items

<!-- PDF page 540 -->

## 响应示例
              状态码：200
              返回待发布包列表信息。
              {
                  "data" : [ {
                    "deployed_version" : 0,
                    "item_name" : "job_0242",
                    "package_flag" : 0,
                    "pending_item_id" : "4",
                    "pending_version" : 1,
                    "project_id" : "62099355b894428e8916573ae635f1f9-workspace-e265f808151d458bb7967e0aaf42d146",
                    "submit_timestamp" : 1747106103570,
                    "submit_user_id" : "f8ccc2ff3c7748e8a7bfede38ae1cffa",
                    "submit_user_name" : "fengqijie",
                    "task_id" : "451",
                    "task_type" : 1,
                    "update_type" : 1
                  }, {
                    "deployed_version" : 0,
                    "item_name" : "job_0994",
                    "package_flag" : 0,
                    "pending_item_id" : "3",
                    "pending_version" : 1,
                    "project_id" : "62099355b894428e8916573ae635f1f9-workspace-e265f808151d458bb7967e0aaf42d146",
                    "submit_timestamp" : 1747106092403,
                    "submit_user_id" : "f8ccc2ff3c7748e8a7bfede38ae1cffa",
                    "submit_user_name" : "fengqijie",
                    "task_id" : "450",
                    "task_type" : 1,
                    "update_type" : 1
                  } ],
                  "total" : 2
              }

              状态码：400
              失败，返回信息
              {
                  "error_code" : "DLF.3051",
                  "error_msg" : "The request parameter is invalid."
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

              public class ListFactoryPendingItemsSolution {

                   public static void main(String[] args) {

<!-- PDF page 541 -->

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
                      ListFactoryPendingItemsRequest request = new ListFactoryPendingItemsRequest();
                      try {
                         ListFactoryPendingItemsResponse response = client.listFactoryPendingItems(request);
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
                     request = ListFactoryPendingItemsRequest()
                     response = client.list_factory_pending_items(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)

<!-- PDF page 542 -->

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

                  request := &model.ListFactoryPendingItemsRequest{}
                  response, err := client.ListFactoryPendingItems(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 543 -->

## 状态码
               状态码          描述

               200          返回待发布包列表信息。

               400          失败，返回信息
