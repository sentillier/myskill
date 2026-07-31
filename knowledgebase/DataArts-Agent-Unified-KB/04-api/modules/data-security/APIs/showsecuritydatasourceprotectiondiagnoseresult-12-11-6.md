---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据安全诊断接口"
operation_id: "ShowSecurityDatasourceProtectionDiagnoseResult"
method: "GET"
path: "/v1/{project_id}/security/diagnose/datasource-protection"
risk_level: "read"
deprecated: false
source_pages: [4059, 4060, 4061, 4062, 4063, 4064, 4065]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.11.6 查询数据源防护模块诊断结果 - ShowSecurityDatasourceProtectionDiagnoseResult

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4059 -->

## 功能介绍
              查询数据源防护模块诊断结果

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/diagnose/datasource-protection

**表 12-342 路径参数**

               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

## 请求参数

**表 12-343 请求 Header 参数**

               参数              是否必选            参数类型            描述

               workspace       是               String          工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

               X-Auth-Token    是               String          IAM Token，通过调用IAM服务
                                                               获取用户Token接口获取（响应
                                                               消息头中X-Subject-Token的
                                                               值）使用Token认证时必选。

## 响应参数
              状态码：200

<!-- PDF page 4060 -->

**表 12-344 响应 Body 参数**
               参数                  参数类型                 描述

               task_id             String               诊断任务id

               scanning            Boolean              是否正在扫描

               check_time          Long                 最新检测时间。

               kerberos            SecurityCertificat   安全认证诊断结果
                                   ion object

               public_network_ac   PublicNetworkAc      公网访问诊断结果
               cess                cess object

               security_group      SecurityGroupRe      安全组诊断结果
                                   sult object

**表 12-345 SecurityCertification**
               参数                  参数类型                 描述

               result              String               检测结果
                                                        ● NO_RISK 无风险
                                                        ● MEDIUM_RISK 中风险
                                                        ● HIGH_RISK 高风险
                                                        ● NOT_SCANNED 未扫描

               kerberos_info       Array of             kerberos信息
                                   KerberosStatus
                                   objects

**表 12-346 KerberosStatus**
               参数                  参数类型                 描述

               cluster_id          String               集群id

               cluster_name        String               集群名称

               status              Boolean              是否开启了kerberos认证,true:开启，
                                                        false:未开启

<!-- PDF page 4061 -->

**表 12-347 PublicNetworkAccess**
               参数                  参数类型               描述

               result              String             检测结果
                                                      ● NO_RISK 无风险
                                                      ● MEDIUM_RISK 中风险
                                                      ● HIGH_RISK 高风险
                                                      ● NOT_SCANNED 未扫描

               public_network_in   Array of           kerberos信息
               fo                  PublicNetworkSt
                                   atus objects

**表 12-348 PublicNetworkStatus**
               参数                  参数类型               描述

               cluster_id          String             集群id

               cluster_name        String             集群名称

               status              Boolean            是否开启了公网访问,true:开启，false:未
                                                      开启

               ip                  String             公网ip地址

**表 12-349 SecurityGroupResult**
               参数                  参数类型               描述

               result              String             检测结果
                                                      ● NO_RISK 无风险
                                                      ● MEDIUM_RISK 中风险
                                                      ● HIGH_RISK 高风险
                                                      ● NOT_SCANNED 未扫描

               security_group      Array of           kerberos信息
                                   SecurityGroupSta
                                   tus objects

**表 12-350 SecurityGroupStatus**
               参数                  参数类型               描述

               cluster_id          String             集群id

<!-- PDF page 4062 -->

参数                        参数类型                       描述

                  cluster_name              String                     集群名称

                  security_group_na         String                     安全组名称
                  me

                  group_description         String                     风险说明

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/diagnose/datasource-protection

## 响应示例
              状态码：200
              OK
              {
                  "check_time" : 1716455965000,
                  "kerberos" : {
                    "kerberos_info" : [ {
                      "cluster_id" : "ec26b187-626a-4e89-bd1f-6824fbcfb2b6",
                      "cluster_name" : "mrs_noauth_autotest_do_not_del",
                      "status" : false
                    } ],
                    "result" : "MEDIUM_RISK"
                  },
                  "public_network_access" : {
                    "public_network_info" : [ {
                      "cluster_id" : "ec26b187-626a-4e89-bd1f-6824fbcfb2b6",
                      "cluster_name" : "mrs_noauth_autotest_do_not_del",
                      "ip" : "100.93.6.203",
                      "status" : true
                    } ],
                    "result" : "MEDIUM_RISK"
                  },
                  "scanning" : false,
                  "security_group" : {
                    "result" : "MEDIUM_RISK",
                    "security_group" : [ {
                      "cluster_id" : "ec26b187-626a-4e89-bd1f-6824fbcfb2b6",
                      "cluster_name" : "mrs_noauth_autotest_do_not_del",
                      "group_description" : "default",
                      "security_group_name" : "default"
                    }]
                  },
                  "task_id" : "bd10160985ff47dd8f1edf8115a3cec3"
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;

<!-- PDF page 4063 -->

import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ShowSecurityDatasourceProtectionDiagnoseResultSolution {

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
                    ShowSecurityDatasourceProtectionDiagnoseResultRequest request = new
              ShowSecurityDatasourceProtectionDiagnoseResultRequest();
                    try {
                       ShowSecurityDatasourceProtectionDiagnoseResultResponse response =
              client.showSecurityDatasourceProtectionDiagnoseResult(request);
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

<!-- PDF page 4064 -->

client = DataArtsStudioClient.new_builder() \
                     .with_credentials(credentials) \
                     .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = ShowSecurityDatasourceProtectionDiagnoseResultRequest()
                     response = client.show_security_datasource_protection_diagnose_result(request)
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

                  client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ShowSecurityDatasourceProtectionDiagnoseResultRequest{}
                  response, err := client.ShowSecurityDatasourceProtectionDiagnoseResult(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 4065 -->

## 状态码
               状态码          描述

               200          OK
