---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "集群管理"
operation_id: "ShowEnterpriseProjects"
method: "GET"
path: "/v1.1/{project_id}/enterprise-projects"
risk_level: "read"
deprecated: false
source_pages: [117, 118, 119, 120, 121, 122]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.1.7 查询所有集群的企业项目ID - ShowEnterpriseProjects

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 117 -->

## 功能介绍
              查询当前项目下的所有集群的企业项目ID。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1.1/{project_id}/enterprise-projects

<!-- PDF page 118 -->

**表 4-40 路径参数**

               参数               是否必选            参数类型          描述

               project_id       是               String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 4-41 请求 Header 参数**

               参数               是否必选            参数类型          描述

               X-Auth-Token     是               String        用户Token，使用Token认证时
                                                              必选。通过调用IAM服务的“获
                                                              取用户Token”接口获取响应消
                                                              息头中X-Subject-Token的值。

## 响应参数
              状态码：200

**表 4-42 响应 Body 参数**

               参数                   参数类型                 描述

               resources            Array of             集群企业项目列表。
                                    CdmClusterEnter
                                    priseProject
                                    objects

**表 4-43 CdmClusterEnterpriseProject**

               参数                   参数类型                 描述

               cluster_id           String               集群ID。

               sys_tags             Array of sys_tags    企业项目列表。
                                    objects

**表 4-44 sys_tags**

               参数                   参数类型                 描述

               value                String               企业项目ID。

<!-- PDF page 119 -->

参数                        参数类型                      描述

                  key                       String                    该值目前固定为
                                                                      “_sys_enterprise_project_id”。

## 请求示例
              GET /v1.1/1551c7f6c808414d8e9f3c514a170f2e/enterprise-projects

## 响应示例
              状态码：200
              请求成功。
              {
                  "resources" : [ {
                    "cluster_id" : "2b2a676f-0b91-4ad5-8c24-ec61be586fd1",
                    "sys_tags" : [ {
                      "key" : "_sys_enterprise_project_id",
                      "value" : "1ce45885-4033-40d2-bdde-d4dbaceb387d"
                    }]
                  }, {
                    "cluster_id" : "387f8b24-c4b0-4211-97fe-745d0e88dc88",
                    "sys_tags" : [ {
                      "key" : "_sys_enterprise_project_id",
                      "value" : 0
                    }]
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
              import com.huaweicloud.sdk.cdm.v1.region.CdmRegion;
              import com.huaweicloud.sdk.cdm.v1.*;
              import com.huaweicloud.sdk.cdm.v1.model.*;

              public class ShowEnterpriseProjectsSolution {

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

<!-- PDF page 120 -->

.withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      CdmClient client = CdmClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(CdmRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowEnterpriseProjectsRequest request = new ShowEnterpriseProjectsRequest();
                      try {
                         ShowEnterpriseProjectsResponse response = client.showEnterpriseProjects(request);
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
              from huaweicloudsdkcdm.v1.region.cdm_region import CdmRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkcdm.v1 import *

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

                  client = CdmClient.new_builder() \
                     .with_credentials(credentials) \
                     .with_region(CdmRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = ShowEnterpriseProjectsRequest()
                     response = client.show_enterprise_projects(request)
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

<!-- PDF page 121 -->

"github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                  cdm "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1"
                  "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/model"
                  region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/region"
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

                  hcClient, err := cdm.CdmClientBuilder().
                     WithRegion(region.ValueOf("<YOUR REGION>")).
                     WithCredential(auth).
                     SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := cdm.NewCdmClient(hcClient)

                  request := &model.ShowEnterpriseProjectsRequest{}
                  response, err := client.ShowEnterpriseProjects(request)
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

                  200             请求成功。

                  400             请求错误。

                  401             鉴权失败。

                  403             没有操作权限。

<!-- PDF page 122 -->

状态码          描述

               404          找不到资源。

               500          服务内部错误，具体返回错误码请参考错误码。

               503          服务不可用。

## 错误码
              请参见错误码。
