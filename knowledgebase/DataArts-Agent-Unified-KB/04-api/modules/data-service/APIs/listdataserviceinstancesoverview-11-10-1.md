---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "集群管理接口"
operation_id: "ListDataServiceInstancesOverview"
method: "GET"
path: "/v1/{project_id}/service/instances/overview"
risk_level: "read"
deprecated: false
source_pages: [3689, 3690, 3691, 3692, 3693, 3694, 3695]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.10.1 查询集群概览信息列表 - ListDataServiceInstancesOverview

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3689 -->

## 功能介绍
              查询集群概览信息列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 3690 -->

●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/instances/overview

**表 11-320 路径参数**
               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

**表 11-321 Query 参数**
               参数              是否必选             参数类型            描述

               limit           否                Integer         查询条数限制。

               offset          否                Integer         查询起始坐标。

               name            否                String          集群名称，该参数为模糊匹配。

               create_user     否                String          创建人名称。

## 请求参数

**表 11-322 请求 Header 参数**
               参数              是否必选             参数类型            描述

               X-Auth-Token    是                String          用户Token，使用Token认证时
                                                                必选。通过调用IAM服务的“获
                                                                取用户Token”接口获取响应消
                                                                息头中X-Subject-Token的值。

               workspace       是                String          工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               Dlm-Type        否                String          数据服务的版本类型，指定
                                                                SHARED共享版或EXCLUSIVE专
                                                                享版。

<!-- PDF page 3691 -->

参数                 是否必选           参数类型          描述

               Content-Type       否              String        消息体的类型（格式），有
                                                               Body体的情况下必选，没有
                                                               Body体无需填写。如果请求消
                                                               息体中含有中文字符，则需要通
                                                               过charset=utf8指定中文字符
                                                               集，例如取值为：application/
                                                               json;charset=utf8。

## 响应参数
              状态码：200

**表 11-323 响应 Body 参数**

               参数                     参数类型                描述

               total                  Integer             集群数量。

               scale_down             Boolean             是否支持缩容。

               scale_out              Boolean             是否支持扩容。

               instances              Array of            集群概览信息。
                                      InstanceOvervie
                                      wDTO objects

**表 11-324 InstanceOverviewDTO**

               参数                     参数类型                描述

               id                     String              集群ID。

               name                   String              集群名称。

               description            String              集群描述信息。

               external_address       String              公网IP地址。

               intranet_address       String              内网IPv4地址。

               intranet_address_i     String              内网IPv6地址。
               pv6

               public_zone_id         String              公网域名ID。

               public_zone_name       String              公网域名名称。

               private_zone_id        String              内网域名ID。

               private_zone_nam       String              内网域名名称。
               e

<!-- PDF page 3692 -->

参数                       参数类型                  描述

                  enterprise_project       String                企业项目ID。
                  _id

                  create_time              Long                  创建时间。

                  create_user              String                创建人。

                  current_namespac         Integer               当前工作空间已发布的API数量。
                  e_publish_api_nu
                  m

                  all_namespace_pu         Integer               所有工作空间已发布的API数量。
                  blish_api_num

                  api_publishable_n        Integer               集群API总配额。
                  um

                  deletable                Boolean               集群是否可以删除。

                  charge_status            String                集群计费状态，NO_CHARGE：未计
                                                                 费、CHARGED：已计费，GRACE：宽限
                                                                 期、RETENTION：保留期。

                  order_id                 String                订单ID。

              状态码：400

**表 11-325 响应 Body 参数**
                  参数                       参数类型                  描述

                  error_code               String                错误码。

                  error_msg                String                错误描述。

## 请求示例
              查询集群概览信息列表。
              /v1/0833a5737480d53b2f250010d01a7b88/service/instances/overview

## 响应示例
              状态码：200
              查询成功。
              {
                  "total" : 1,
                  "scale_down" : false,
                  "scale_out" : false,
                  "instances" : [ {
                    "id" : "c830776ec23fdffe237a44845f871180",

<!-- PDF page 3693 -->

"name" : "dlm_HCS_20240205",
                   "description" : "",
                   "external_address" : "100.85.122.140",
                   "intranet_address" : "192.168.0.157",
                   "intranet_address_ipv6" : "2407:c080:11f0:535:8b8f:1825:a0d8:669",
                   "private_zone_id" : null,
                   "private_zone_name" : null,
                   "public_zone_id" : null,
                   "public_zone_name" : null,
                   "enterprise_project_id" : "0",
                   "create_time" : 1708400912000,
                   "create_user" : "user",
                   "current_namespace_publish_api_num" : 1,
                   "all_namespace_publish_api_num" : 1,
                   "api_publishable_num" : 500,
                   "deletable" : true,
                   "charge_status" : "CHARGED",
                   "order_id" : "c0c3fd9770a54baa8a430ef82218732f"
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

              public class ListDataServiceInstancesOverviewSolution {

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
                    ListDataServiceInstancesOverviewRequest request = new ListDataServiceInstancesOverviewRequest();
                    try {
                        ListDataServiceInstancesOverviewResponse response =
              client.listDataServiceInstancesOverview(request);
                        System.out.println(response.toString());
                    } catch (ConnectionException e) {
                        e.printStackTrace();
                    } catch (RequestTimeoutException e) {

<!-- PDF page 3694 -->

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
                     request = ListDataServiceInstancesOverviewRequest()
                     response = client.list_data_service_instances_overview(request)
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

<!-- PDF page 3695 -->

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

                  request := &model.ListDataServiceInstancesOverviewRequest{}
                  response, err := client.ListDataServiceInstancesOverview(request)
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

                  200            查询成功。

                  400            BadRequest。
