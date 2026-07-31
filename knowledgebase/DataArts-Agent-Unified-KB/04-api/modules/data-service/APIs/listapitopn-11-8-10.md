---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "总览接口"
operation_id: "ListApiTopN"
method: "GET"
path: "/v1/{project_id}/service/statistic/apis-top-n/{api_id}"
risk_level: "read"
deprecated: false
source_pages: [3680, 3681, 3682, 3683, 3684, 3685]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.8.10 查询指定API应用调用TopN - ListApiTopN

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3680 -->

## 功能介绍
              查询指定API应用调用TopN。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/statistic/apis-top-n/{api_id}

**表 11-308 路径参数**

                  参数                     是否必选       参数类型          描述

                  project_id             是          String        项目ID，获取方法请参见项目ID
                                                                  和账号ID。

                  api_id                 是          String        API编号。

<!-- PDF page 3681 -->

**表 11-309 Query 参数**
               参数             是否必选       参数类型      描述

               instance_id    否          String    集群ID编号。

               start_time     是          Long      开始时间（13位时间戳）。

               end_time       是          Long      结束时间（13位时间戳）。

               time_unit      是          String    时间单位。
                                                   枚举值：
                                                   ● HOUR：小时为单位
                                                   ● DAY：天为单位

               top_num        是          Integer   前几名。

               order_by       是          String    排序条件。
                                                   枚举值：
                                                   ● CALL_NUM：总调用次数
                                                   ● SUCCESS_NUM：调用成功
                                                     次数
                                                   ● FAIL_NUM：调用失败次数
                                                   ● LEGAL_NUM：合法次数
                                                   ● ILLEGAL_NUM：非法次数
                                                   ● COST_TIME_AVG：平均时长
                                                   ● SUCCESS_COST_TIME_AVG
                                                     ：成功平均时长
                                                   ● FAIL_COST_TIME_AVG：失
                                                     败平均时长
                                                   ● SUCCESS_RATE：成功率
                                                   ● FAIL_RATE：失败率
                                                   ● LEGAL_RATE：合法率
                                                   ● ILLEGAL_RATE：非法率

## 请求参数

**表 11-310 请求 Header 参数**
               参数             是否必选       参数类型      描述

               X-Auth-Token   是          String    用户Token，使用Token认证时
                                                   必选。通过调用IAM服务的“获
                                                   取用户Token”接口获取响应消
                                                   息头中X-Subject-Token的值。

<!-- PDF page 3682 -->

参数              是否必选             参数类型          描述

               workspace       是                String        工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               Dlm-Type        否                String        数据服务的版本类型，指定
                                                              SHARED共享版或EXCLUSIVE专
                                                              享版。

               Content-Type    是                String        消息体的类型（格式），有
                                                              Body体的情况下必选，没有
                                                              Body体无需填写。如果请求消
                                                              息体中含有中文字符，则需要通
                                                              过charset=utf8指定中文字符
                                                              集，例如取值为：application/
                                                              json;charset=utf8。

## 响应参数
              状态码：200

**表 11-311 响应 Body 参数**
               参数                  参数类型                  描述

               statistics          Array of              调用信息列表。
                                   StatisticForCallD
                                   etail objects

**表 11-312 StatisticForCallDetail**
               参数                  参数类型                  描述

               id                  String                统计对象编号。

               name                String                统计对象名称。

               call_num            Integer               调用总量。

               success_num         Integer               成功调用量(取数成功)。

               fail_num            Integer               失败调用量(取数失败)。

               legal_num           Integer               合法调用量(通过校验)。

               illegal_num         Integer               非法调用量(无法通过校验)。

              状态码：400

<!-- PDF page 3683 -->

**表 11-313 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

## 请求示例
              查询指定API应用调用TopN。
              /v1/0833a5737480d53b2f250010d01a7b88/service/statistic/apis-top-n/
              760715eb1bfce0c575abab3be3bd41e6

## 响应示例
              状态码：200
              查询指定api 应用调用TopN成功。
              {
                  "statistics" : [ {
                   "id" : "3423634676234236674",
                   "name" : "统计对象名称",
                   "call_num" : 0,
                   "success_num" : 0,
                   "fail_num" : 0,
                   "legal_num" : 0,
                   "illegal_num" : 0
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

              public class ListApiTopNSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");
                    String projectId = "{project_id}";

<!-- PDF page 3684 -->

ICredential auth = new BasicCredentials()
                           .withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ListApiTopNRequest request = new ListApiTopNRequest();
                      request.withApiId("{api_id}");
                      try {
                         ListApiTopNResponse response = client.listApiTopN(request);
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
                     request = ListApiTopNRequest()
                     request.api_id = "{api_id}"
                     response = client.list_api_top_n(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 3685 -->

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

                  request := &model.ListApiTopNRequest{}
                  request.ApiId = "{api_id}"
                  response, err := client.ListApiTopN(request)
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

                  200            查询指定api 应用调用TopN成功。

                  400            BadRequest。
