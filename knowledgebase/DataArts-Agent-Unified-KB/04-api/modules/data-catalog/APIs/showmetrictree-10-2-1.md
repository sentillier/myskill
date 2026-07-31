---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "指标资产接口"
operation_id: "ShowMetricTree"
method: "GET"
path: "/v3/{project_id}/asset/metric-tree"
risk_level: "read"
deprecated: false
source_pages: [3025, 3026, 3027, 3028, 3029, 3030]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.2.1 查询指标资产目录树 - ShowMetricTree

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3025 -->

## 功能介绍
              查询指标资产目录树。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3026 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v3/{project_id}/asset/metric-tree

**表 10-21 路径参数**
               参数              是否必选             参数类型          描述

               project_id      是                String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 10-22 请求 Header 参数**
               参数              是否必选             参数类型          描述

               X-Auth-Token    是                String        用户Token，使用Token认证时
                                                              必选。通过调用IAM服务的“获
                                                              取用户Token”接口获取响应消
                                                              息头中X-Subject-Token的值。

               workspace       是                String        工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

## 响应参数
              状态码：200

**表 10-23 响应 Body 参数**
               参数                  参数类型                  描述

               architecture        Array of              结构体系。
                                   ArchitectureStati
                                   stic objects

<!-- PDF page 3027 -->

**表 10-24 ArchitectureStatistic**

               参数                  参数类型                描述

               children            Array of            子指标。
                                   ArchitectureStati
                                   stic objects

               count               Integer             子指标个数。

               guid                String              资产guid。

               name                String              名称。

              状态码：401

**表 10-25 响应 Body 参数**

               参数                  参数类型                描述

               error_code          String              错误码。

               error_msg           String              错误描述。

              状态码：403

**表 10-26 响应 Body 参数**

               参数                  参数类型                描述

               error_code          String              错误码。

               error_msg           String              错误描述。

              状态码：404

**表 10-27 响应 Body 参数**

               参数                  参数类型                描述

               error_code          String              错误码。

               error_msg           String              错误描述。

## 请求示例
              无

<!-- PDF page 3028 -->

## 响应示例
              状态码：200
              metric assets。
              {
                  "architecture" : [ {
                   "children" : [ {
                     "children" : null,
                     "count" : 1,
                     "guid" : "f31ad3b7-5c54-45e3-8afe-369c43d45438",
                     "name" : "process_name_second"
                   } ],
                   "count" : 0,
                   "guid" : "64db45a2-38d1-453d-bb13-404dde03fedc",
                   "name" : "process_name_first"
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

              public class ShowMetricTreeSolution {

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
                     ShowMetricTreeRequest request = new ShowMetricTreeRequest();
                     try {
                        ShowMetricTreeResponse response = client.showMetricTree(request);
                        System.out.println(response.toString());
                     } catch (ConnectionException e) {
                        e.printStackTrace();
                     } catch (RequestTimeoutException e) {
                        e.printStackTrace();

<!-- PDF page 3029 -->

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
                     request = ShowMetricTreeRequest()
                     response = client.show_metric_tree(request)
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

<!-- PDF page 3030 -->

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

                  request := &model.ShowMetricTreeRequest{}
                  response, err := client.ShowMetricTree(request)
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

                  200            metric assets。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found。
