---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "工作空间用户管理"
operation_id: "ListWorkspaceRoles"
method: "GET"
path: "/v2/{project_id}/users/role"
risk_level: "read"
deprecated: false
source_pages: [753, 754, 755, 756, 757, 758, 759]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.5.1 获取工作空间用户角色 - ListWorkspaceRoles

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 753 -->

## 功能介绍
              获取工作空间用户角色。

## 调用方法
              请参见如何调用API。

<!-- PDF page 754 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/users/role

**表 7-86 路径参数**

               参数              是否必选             参数类型     描述

               project_id      是                String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

**表 7-87 Query 参数**

               参数              是否必选             参数类型     描述

               instance_id     否                String   DataArts Studio实例ID，获取
                                                         方法请参见实例ID和工作空间
                                                         ID，不能与workspace_id同时
                                                         为空。

               workspace_id    否                String   工作空间ID，获取方法请参见实
                                                         例ID和工作空间ID，不能与
                                                         instance_id同时为空。

## 请求参数

**表 7-88 请求 Header 参数**

               参数              是否必选             参数类型     描述

               X-Auth-Token    是                String   用户Token，使用Token认证时
                                                         必选。通过调用IAM服务的“获
                                                         取用户Token”接口获取响应消
                                                         息头中X-Subject-Token的值。

## 响应参数
              状态码：200

<!-- PDF page 755 -->

**表 7-89 响应 Body 参数**
               参数                 参数类型         描述

               [数组元素]             Array of     获取DataArtsStudio工作空间角色列表
                                  ApigRoleVo   信息。
                                  objects

**表 7-90 ApigRoleVo**
               参数                 参数类型         描述

               role_id            String       角色id信息。

               role_code          String       角色编码信息。

               role_name          String       角色名称。

               description        String       角色描述。

              状态码：400

**表 7-91 响应 Body 参数**
               参数                 参数类型         描述

               error_msg          String       返回的错误信息。

               error_code         String       返回的错误码。

              状态码：500

**表 7-92 响应 Body 参数**
               参数                 参数类型         描述

               error_msg          String       返回的错误信息。

               error_code         String       返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：200
              Success，返回用户角色信息列表。

<!-- PDF page 756 -->

[{
                "role_id" : "r00001",
                "role_code" : "admin",
                "role_name" : "管理员",
                "description" : null
              }, {
                "role_id" : "r00002",
                "role_code" : "developer",
                "role_name" : "开发者",
                "description" : null
              }, {
                "role_id" : "r00003",
                "role_code" : "operator",
                "role_name" : "运维者",
                "description" : null
              }, {
                "role_id" : "r00004",
                "role_code" : "viewer",
                "role_name" : "访客",
                "description" : null
              }]

              状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",
                  "error_msg" : "The operation failed， detail msg {0}."
              }

              状态码：500
              Internal Server Error。
              {
                  "error_code" : "DAYU.3531",
                  "error_msg" : "Internal server error: {0}"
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

              public class ListWorkspaceRolesSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");

<!-- PDF page 757 -->

String projectId = "{project_id}";

                      ICredential auth = new BasicCredentials()
                           .withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ListWorkspaceRolesRequest request = new ListWorkspaceRolesRequest();
                      try {
                         ListWorkspaceRolesResponse response = client.listWorkspaceRoles(request);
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
                     request = ListWorkspaceRolesRequest()
                     response = client.list_workspace_roles(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 758 -->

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

                  request := &model.ListWorkspaceRolesRequest{}
                  response, err := client.ListWorkspaceRoles(request)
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

                  200             Success，返回用户角色信息列表。

<!-- PDF page 759 -->

状态码          描述

               400          BadRequest。

               500          Internal Server Error。
