---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据安全诊断接口"
operation_id: "ShowSecurityNoMaskingTableResult"
method: "GET"
path: "/v1/{project_id}/security/diagnose/masking-result"
risk_level: "read"
deprecated: false
source_pages: [4054, 4055, 4056, 4057, 4058]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.11.5 查询未进行静态脱敏任务的表信息 - ShowSecurityNoMaskingTableResult

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4054 -->

## 功能介绍
              查询未进行静态脱敏任务的表信息

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/diagnose/masking-result

**表 12-337 路径参数**

               参数                 是否必选         参数类型            描述

               project_id         是            String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

**表 12-338 Query 参数**

               参数                 是否必选         参数类型            描述

               limit              否            Integer         每页显示的条目数量。

               offset             否            Integer         偏移量，表示从此偏移量开始查
                                                               询，该值大于等于0。

               diagnose_id        是            String          诊断任务id，通过调用查询数据
                                                               权限控制模块诊断结果接口获
                                                               取。

<!-- PDF page 4055 -->

参数              是否必选           参数类型            描述

               datasource_ty   否              String          数据源类型
               pe                                             ● HIVE数据源
                                                              ● DWS数据源
                                                              ● DLI数据源

               database        否              String          数据库名称

               cluster_name    否              String          集群名称。

## 请求参数

**表 12-339 请求 Header 参数**

               参数              是否必选           参数类型            描述

               workspace       是              String          工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Auth-Token    是              String          IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-340 响应 Body 参数**

               参数                  参数类型                描述

               total               Integer             表总数

               tables              Array of            查询的表集合
                                   DiagnoseNoMask
                                   ingDetail objects

**表 12-341 DiagnoseNoMaskingDetail**

               参数                  参数类型                描述

               id                  String              详情uuid

               project_id          String              项目ID

               task_id             String              诊断任务id

<!-- PDF page 4056 -->

参数                         参数类型                   描述

                  datasource_type            String                 数据源类型

                  cluster_name               String                 集群名称

                  database                   String                 数据库名称

                  schema                     String                 schema名称

                  table                      String                 表名称

                  remark                     String                 详情评价

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/diagnose/masking-result?
              limit=10&offset=0&diagnose_id=695e9ea4dd864e55b5dbdd91ad61ebd0

## 响应示例
              状态码：200
              OK
              {
                  "total" : 1,
                  "tables" : [ {
                    "id" : "02520cbff97c58ed963844bf5590bded",
                    "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
                    "task_id" : "eb0e436378924a05878029e0b153a257",
                    "datasource_type" : "DWS",
                    "cluster_name" : "dws",
                    "database" : "test1",
                    "schema" : "public",
                    "table" : "table",
                    "remark" : "remark"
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

              public class ShowSecurityNoMaskingTableResultSolution {

                   public static void main(String[] args) {

<!-- PDF page 4057 -->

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
                    ShowSecurityNoMaskingTableResultRequest request = new
              ShowSecurityNoMaskingTableResultRequest();
                    try {
                       ShowSecurityNoMaskingTableResultResponse response =
              client.showSecurityNoMaskingTableResult(request);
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
                   request = ShowSecurityNoMaskingTableResultRequest()
                   response = client.show_security_no_masking_table_result(request)
                   print(response)

<!-- PDF page 4058 -->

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

                  client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ShowSecurityNoMaskingTableResultRequest{}
                  response, err := client.ShowSecurityNoMaskingTableResult(request)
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

                  200            OK
