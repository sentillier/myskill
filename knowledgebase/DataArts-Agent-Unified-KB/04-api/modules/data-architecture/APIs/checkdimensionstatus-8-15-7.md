---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "维度接口"
operation_id: "CheckDimensionStatus"
method: "GET"
path: "/v2/{project_id}/design/dimension/database"
risk_level: "read"
deprecated: false
source_pages: [1998, 1999, 2000, 2001, 2002, 2003, 2004]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.15.7 查看逆向维度表任务 - CheckDimensionStatus

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1998 -->

## 功能介绍
              查看逆向维度表任务。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/dimension/database

<!-- PDF page 1999 -->

**表 8-1030 路径参数**
               参数             是否必选              参数类型          描述

               project_id     是                 String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 8-1031 请求 Header 参数**
               参数             是否必选              参数类型          描述

               X-Auth-Token   是                 String        IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）
                                                              使用Token认证时必选。

               workspace      是                 String        工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Project-Id   否                 String        项目ID，获取方法请参见项目ID
                                                              和账号ID。
                                                              多project场景采用AK/SK认证的
                                                              接口请求，则该字段必选。

               Content-Type   否                 String        默认值：application/
                                                              json;charset=UTF-8
                                                              可选，有Body体的情况下必
                                                              选，没有Body体则无需填写和
                                                              校验。

## 响应参数
              状态码：200

**表 8-1032 响应 Body 参数**
               参数                 参数类型                   描述

               data               data object            data，统一的返回结果的最外层数据结
                                                         构。

<!-- PDF page 2000 -->

**表 8-1033 data**
               参数                 参数类型              描述

               value              BatchOperationV   value，统一的返回结果的外层数据结
                                  O object          构。

**表 8-1034 BatchOperationVO**
               参数                 参数类型              描述

               id                 String            批量审批ID，ID字符串。

               tenant_id          String            项目ID。

               group_id           String            组ID，ID字符串。

               biz_name           String            业务名。

               biz_id             String            业务ID，ID字符串。

               operation_status   String            操作结果类型枚举。RUNNING(运行
                                                    中)、SUCCESS(操作成功)、FAILED(操
                                                    作失败)。
                                                    枚举值：
                                                    ● RUNNING: 运行中
                                                    ● SUCCESS: 操作成功
                                                    ● FAILED: 操作失败

               operation_type     String            批量操作类型。
                                                    枚举值：
                                                    ● PUBLISH: 发布
                                                    ● APPROVAL: 审批
                                                    ● ER_REVERSE_DB: 关系建模逆向数据
                                                      库
                                                    ● TRANSFORM_LOGIC_MODEL: 逻辑
                                                      模型转物理模型

               biz_info           String            业务详情。

               create_by          String            创建人。

               remark             String            remark信息。

               total              Integer           总数。

               success            Integer           操作成功个数。

               failed             Integer           操作失败个数。

               rate               String            当前进度。

               logs               String            日志。

<!-- PDF page 2001 -->

参数                      参数类型                      描述

                  groups                  Array of                  分组信息。
                                          BatchOperationV
                                          O objects

              状态码：400

**表 8-1035 响应 Body 参数**
                  参数                      参数类型                      描述

                  data                    Object                    返回的数据信息。

              状态码：401

**表 8-1036 响应 Body 参数**
                  参数                      参数类型                      描述

                  data                    Object                    返回的数据信息。

              状态码：403

**表 8-1037 响应 Body 参数**
                  参数                      参数类型                      描述

                  data                    Object                    返回的数据信息。

## 请求示例
              逆向数据库时，查看逆向任务。
              GET https://{endpoint}/v2/{project_id}/design/dimension/database

## 响应示例
              状态码：200
              Success
              {
                  "data" : {
                   "value" : {
                    "id" : null,
                    "tenant_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-eeb055e69c624311b6b9cfee89a4ec70",
                    "group_id" : "1231306126000304128",
                    "biz_name" : null,

<!-- PDF page 2002 -->

"biz_id" : null,
                          "operation_status" : "RUNNING",
                          "operation_type" : "DIMENSION_REVERSE_DB",
                          "biz_info" : null,
                          "create_by" : "test_user",
                          "remark" : null,
                          "total" : 1,
                          "success" : 0,
                          "failed" : 0,
                          "rate" : "0.00",
                          "logs" : null,
                          "groups" : null
                      }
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

              public class CheckDimensionStatusSolution {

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
                           CheckDimensionStatusRequest request = new CheckDimensionStatusRequest();
                           try {
                              CheckDimensionStatusResponse response = client.checkDimensionStatus(request);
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

<!-- PDF page 2003 -->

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
                     request = CheckDimensionStatusRequest()
                     response = client.check_dimension_status(request)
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

<!-- PDF page 2004 -->

client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.CheckDimensionStatusRequest{}
                  response, err := client.CheckDimensionStatus(request)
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

                  200           Success

                  400           BadRequest

                  401           Unauthorized

                  403           Forbidden
