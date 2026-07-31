---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限应用接口"
operation_id: "ListSecurityDlfDataWareHouses"
method: "GET"
path: "/v1/{project_id}/security/fgac/dlf/datawarehouses"
risk_level: "read"
deprecated: false
source_pages: [3948, 3949, 3950, 3951, 3952, 3953]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.6.1 查询数据开发细粒度连接列表 - ListSecurityDlfDataWareHouses

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3948 -->

## 功能介绍
              查询数据开发细粒度连接列表（全量）。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/fgac/dlf/datawarehouses

**表 12-223 路径参数**

               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

<!-- PDF page 3949 -->

**表 12-224 Query 参数**

               参数             是否必选         参数类型           描述

               limit          否            Integer        每页显示的条目数量。

               offset         否            Integer        偏移量，表示从此偏移量开始查
                                                          询，该值大于等于0。

## 请求参数

**表 12-225 请求 Header 参数**

               参数             是否必选         参数类型           描述

               workspace      是            String         工作空间ID，获取方法请参见实
                                                          例ID和工作空间ID。

               X-Auth-Token   是            String         IAM Token，通过调用IAM服务
                                                          获取用户Token接口获取（响应
                                                          消息头中X-Subject-Token的
                                                          值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-226 响应 Body 参数**

               参数                 参数类型               描述

               dw_lists           Array of           数据开发细粒度连接列表。
                                  DataWareHouse
                                  DTO objects

**表 12-227 DataWareHouseDTO**

               参数                 参数类型               描述

               dw_id              String             数据连接ID。

               dw_name            String             数据连接名称。

               dw_type            String             数据连接类型：
                                                     ● HIVE数据源
                                                     ● DWS数据源
                                                     ● SPARK数据源

<!-- PDF page 3950 -->

参数                      参数类型                     描述

               dw_config               dw_config object         数据开发细粒度连接配置信息。

**表 12-228 dw_config**

               参数                      参数类型                     描述

               fgac_flag               Boolean                  是否开启细粒度认证,true表示开启细粒
                                                                度认证,false表示关闭细粒度认证。

               fgac_type               String                   细粒度认证类型，开启细粒度认证时才
                                                                生效。"0"表示开发态细粒度认证，支持
                                                                数据开发细粒度脚本运行、作业测试运
                                                                行，"1"表示调度态细粒度认证，支持数
                                                                据开发细粒度脚本运行、作业测试运
                                                                行、作业执行调度。

               fgac_conn_status        String                   数据源连通性测试状态：
                                                                ● UNKNOWN - 连通性未测试
                                                                ● TESTING - 连通性测试中
                                                                ● SUCCESS - 连通性测试成功
                                                                ● FAILED - 连通性测试失败

               fgac_conn_test_ti       Long                     最近一次连通性测试时间。
               me

               fgac_conn_test_er       String                   联通性测试失败信息，如果连通性测试
               ror                                              成功或者未测试联通性，失败信息为空
                                                                字符串。

              状态码：400

**表 12-229 响应 Body 参数**

               参数                      参数类型                     描述

               error_code              String                   错误码。

               error_msg               String                   错误描述。

## 请求示例
              v1/0833a5737480d53b2f25c010dc1a7b88/security/fgac/dlf/datawarehouses

## 响应示例
              状态码：200

<!-- PDF page 3951 -->

OK
              {
                  "dw_lists" : [ {
                   "dw_config" : {
                     "fgac_conn_status" : "SUCCESS",
                     "fgac_conn_test_error" : "",
                     "fgac_conn_test_time" : 1709175082675,
                     "fgac_flag" : false,
                     "fgac_type" : "0"
                   },
                   "dw_id" : "7c8a2d85d917492bb3195377cd9c36be",
                   "dw_name" : "hive",
                   "dw_type" : "HIVE"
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

              public class ListSecurityDlfDataWareHousesSolution {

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
                     ListSecurityDlfDataWareHousesRequest request = new ListSecurityDlfDataWareHousesRequest();
                     try {
                        ListSecurityDlfDataWareHousesResponse response = client.listSecurityDlfDataWareHouses(request);
                        System.out.println(response.toString());
                     } catch (ConnectionException e) {
                        e.printStackTrace();
                     } catch (RequestTimeoutException e) {
                        e.printStackTrace();
                     } catch (ServiceResponseException e) {
                        e.printStackTrace();
                        System.out.println(e.getHttpStatusCode());
                        System.out.println(e.getRequestId());

<!-- PDF page 3952 -->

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
                     request = ListSecurityDlfDataWareHousesRequest()
                     response = client.list_security_dlf_data_ware_houses(request)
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

<!-- PDF page 3953 -->

Build()

                  client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ListSecurityDlfDataWareHousesRequest{}
                  response, err := client.ListSecurityDlfDataWareHouses(request)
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
