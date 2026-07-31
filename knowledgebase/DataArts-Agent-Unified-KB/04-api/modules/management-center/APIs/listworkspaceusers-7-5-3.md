---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "工作空间用户管理"
operation_id: "ListWorkspaceusers"
method: "GET"
path: "/v2/{project_id}/{workspace_id}/users"
risk_level: "read"
deprecated: false
source_pages: [765, 766, 767, 768, 769, 770, 771]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.5.3 获取工作空间用户信息 - ListWorkspaceusers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 765 -->

## 功能介绍
              获取工作空间用户信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/{workspace_id}/users

**表 7-101 路径参数**

               参数               是否必选            参数类型      描述

               project_id       是               String    项目ID，获取方法请参见项目ID
                                                          和账号ID。

               workspace_id     是               String    工作空间ID ，获取方法请参见
                                                          实例ID和工作空间ID。

**表 7-102 Query 参数**

               参数               是否必选            参数类型      描述

               limit            否               String    每次查询的数据连接条数的限制
                                                          量。

<!-- PDF page 766 -->

参数             是否必选            参数类型          描述

               offset         否               String        每次查询的数据连接条数的分页
                                                            页码。

## 请求参数

**表 7-103 请求 Header 参数**

               参数             是否必选            参数类型          描述

               X-Auth-Token   是               String        用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

## 响应参数
              状态码：200

**表 7-104 响应 Body 参数**

               参数                 参数类型                 描述

               count              Integer              当前工作空间用户记录数。

               total_page         Integer              查询结果总页数。

               data               Array of             工作空间用户列表。
                                  ApigWorkspaceU
                                  serbody objects

**表 7-105 ApigWorkspaceUserbody**

               参数                 参数类型                 描述

               id                 String               记录id，主键标识。

               user_id            String               用户id。

               user_name          String               用户名。

               domain_id          String               租户id。

               domain_name        String               租户名。

               display_user_nam   String               租户名。
               e

<!-- PDF page 767 -->

参数                  参数类型         描述

               domain_owner        Boolean      是否是空间所有者。

               description         String       工作空间用户信息描述。

               workspace_id        String       工作空间ID ，获取方法请参见实例ID和
                                                工作空间ID。

               roles               Array of     角色列表。
                                   ApigRoleVo
                                   objects

               create_time         Number       创建时间。

               create_user         String       创建人员。

               update_time         Number       更新时间。

               update_user         String       更新人员。

               type                Integer      用户类型。
                                                枚举值：
                                                ● 0：用户
                                                ● 1：用户组

**表 7-106 ApigRoleVo**

               参数                  参数类型         描述

               role_id             String       角色id信息。

               role_code           String       角色编码信息。

               role_name           String       角色名称。

               description         String       角色描述。

              状态码：400

**表 7-107 响应 Body 参数**

               参数                  参数类型         描述

               error_msg           String       返回的错误信息。

               error_code          String       返回的错误码。

              状态码：500

<!-- PDF page 768 -->

**表 7-108 响应 Body 参数**

                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：200

              Success，返回用户信息列表。
              {
                  "data" : [ {
                    "id" : "8a94806d82ecb1520182ede0a4780003",
                    "description" : null,
                    "roles" : [ {
                      "description" : null,
                      "role_id" : "r00001",
                      "role_code" : "admin",
                      "role_name" : "管理员"
                    } ],
                    "type" : 0,
                    "user_id" : "0833a573fe80d5401f6dc010a775569a",
                    "user_name" : "user_example",
                    "domain_id" : "0833a5736980d53b0f22c0102ffcbfc0",
                    "domain_name" : "user_example",
                    "display_user_name" : "user_example",
                    "workspace_id" : "1c97c55078d14e45a15ca7900ab75e63",
                    "create_time" : 1661848298614,
                    "create_user" : "0833a573fe80d5401f6dc010a775569a",
                    "update_time" : 1661848298614,
                    "updata_user" : "0833a573fe80d5401f6dc010a775569a",
                    "domain_owner" : true
                  } ],
                  "count" : 1,
                  "total_page" : 1
              }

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

<!-- PDF page 769 -->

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

              public class ListWorkspaceusersSolution {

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
                      ListWorkspaceusersRequest request = new ListWorkspaceusersRequest();
                      request.withWorkspaceId("{workspace_id}");
                      try {
                         ListWorkspaceusersResponse response = client.listWorkspaceusers(request);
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

<!-- PDF page 770 -->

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
                   request = ListWorkspaceusersRequest()
                   request.workspace_id = "{workspace_id}"
                   response = client.list_workspaceusers(request)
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

<!-- PDF page 771 -->

return
                  }

                  client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.ListWorkspaceusersRequest{}
                  request.WorkspaceId = "{workspace_id}"
                  response, err := client.ListWorkspaceusers(request)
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

                  200            Success，返回用户信息列表。

                  400            BadRequest。

                  500            Internal Server Error。
