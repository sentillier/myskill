---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据安全诊断接口"
operation_id: "ShowSecurityPermissionManagementDiagnoseResult"
method: "GET"
path: "/v1/{project_id}/security/diagnose/permission-management"
risk_level: "read"
deprecated: false
source_pages: [4043, 4044, 4045, 4046, 4047, 4048]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.11.3 查询数据权限控制模块诊断结果 - ShowSecurityPermissionManagementDiagnoseResult

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4043 -->

## 功能介绍
              查询数据权限控制模块诊断结果。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/diagnose/permission-management

<!-- PDF page 4044 -->

**表 12-324 路径参数**
               参数                是否必选          参数类型          描述

               project_id        是             String        项目ID，获取方法请参见项目ID
                                                             和账号ID。

## 请求参数

**表 12-325 请求 Header 参数**
               参数                是否必选          参数类型          描述

               workspace         是             String        工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

               X-Auth-Token      是             String        IAM Token，通过调用IAM服务
                                                             获取用户Token接口获取（响应
                                                             消息头中X-Subject-Token的
                                                             值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-326 响应 Body 参数**
               参数                    参数类型               描述

               task_id               String             诊断任务id。

               check_time            Long               最新检测时间。

               scanning              Boolean            是否正在诊断。

               high_permission       HighPermission     高权限管理诊断结果。
                                     object

               unreasonable_per      UnreasonablePer    权限控制合理性检测结果。
               mission               mission object

<!-- PDF page 4045 -->

**表 12-327 HighPermission**
                  参数                       参数类型                描述

                  result                   String              检测结果
                                                               ● NO_RISK 无风险
                                                               ● MEDIUM_RISK 中风险
                                                               ● HIGH_RISK 高风险
                                                               ● NOT_SCANNED 未扫描

                  workspace_admin          String              空间管理员用户列表。

                  security_administr       String              安全管理员用户列表。
                  ator

**表 12-328 UnreasonablePermission**
                  参数                       参数类型                描述

                  result                   String              检测结果
                                                               ● NO_RISK 无风险
                                                               ● MEDIUM_RISK 中风险
                                                               ● HIGH_RISK 高风险
                                                               ● NOT_SCANNED 未扫描

                  count                    Integer             存在风险的权限控制数量。

              状态码：400

**表 12-329 响应 Body 参数**
                  参数                       参数类型                描述

                  error_code               String              错误码。

                  error_msg                String              错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/diagnose/permission-management

## 响应示例
              状态码：200
              OK
              {
                  "check_time" : 1703488426000,

<!-- PDF page 4046 -->

"high_permission" : {
                    "result" : "MEDIUM_RISK",
                    "security_administrator" : "user1,user2,user3",
                    "workspace_admin" : "user1,user2,user3"
                  },
                  "scanning" : false,
                  "task_id" : "6f28400297cc4402adfb13ce7533f996",
                  "unreasonable_permission" : {
                    "count" : 7,
                    "result" : "MEDIUM_RISK"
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

              public class ShowSecurityPermissionManagementDiagnoseResultSolution {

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
                    ShowSecurityPermissionManagementDiagnoseResultRequest request = new
              ShowSecurityPermissionManagementDiagnoseResultRequest();
                    try {
                       ShowSecurityPermissionManagementDiagnoseResultResponse response =
              client.showSecurityPermissionManagementDiagnoseResult(request);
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

<!-- PDF page 4047 -->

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
                     request = ShowSecurityPermissionManagementDiagnoseResultRequest()
                     response = client.show_security_permission_management_diagnose_result(request)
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

<!-- PDF page 4048 -->

client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ShowSecurityPermissionManagementDiagnoseResultRequest{}
                  response, err := client.ShowSecurityPermissionManagementDiagnoseResult(request)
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
