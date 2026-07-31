---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "工作空间管理"
operation_id: "ListWorkspacesForUser"
method: "GET"
path: "/v1/{project_id}/{instance_id}/workspaces/{user_id}"
risk_level: "read"
deprecated: false
source_pages: [741, 742, 743, 744, 745, 746, 747]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.3.7 根据userId获取对应的工作空间集合 - ListWorkspacesForUser

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 741 -->

## 功能介绍
              根据userId获取该用户有权限的工作空间集合。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/{instance_id}/workspaces/{user_id}

<!-- PDF page 742 -->

**表 7-72 路径参数**
               参数             是否必选         参数类型           描述

               project_id     是            String         项目ID，获取方法请参见项目ID
                                                          和账号ID。

               instance_id    是            String         DataArts Studio实例ID，获取
                                                          方法请参见实例ID和工作空间
                                                          ID。

               user_id        是            String         用户Id

**表 7-73 Query 参数**
               参数             是否必选         参数类型           描述

               page-size      否            Integer        每页返回的数据大小。

               page-number    否            Integer        当前页数。

## 请求参数

**表 7-74 请求 Header 参数**
               参数             是否必选         参数类型           描述

               X-Auth-Token   否            String         用户Token，使用Token认证时
                                                          必选。通过调用IAM服务的“获
                                                          取用户Token”接口获取响应消
                                                          息头中X-Subject-Token的值。

## 响应参数
              状态码：200

**表 7-75 响应 Body 参数**
               参数                 参数类型               描述

               [数组元素]             Array of           IAM用户组信息。
                                  Workspacebody
                                  objects

<!-- PDF page 743 -->

**表 7-76 Workspacebody**
               参数                  参数类型       描述

               bad_record_locati   String     脏数据OBS路径。
               on_name

               description         String     工作空间描述。

               eps_id              String     企业项目ID，获取方法请参见项目ID和
                                              账号ID。

               job_log_location_   String     作业日志OBS路径。
               name

               name                String     工作空间名称。

               id                  String     工作空间ID ，获取方法请参见实例ID和
                                              工作空间ID。

               is_default          Integer    是否为默认空间，0为私有空间，1为默
                                              认空间，2为公共空间。

               owner_name          String     创建者名称。

               project_id          String     项目ID，获取方法请参见项目ID和账号
                                              ID。

               domain_id           String     租户id，可在IAM侧用户信息中查询账号
                                              ID。

               instance_id         String     DataArts Studio实例ID，获取方法请参
                                              见实例ID和工作空间ID。

               create_time         Number     创建时间。

               create_user         String     创建用户名称。

               member_num          Integer    当前工作空间成员数量。

               update_time         Number     更新时间。

               update_user         String     更新用户名称。

              状态码：400

**表 7-77 响应 Body 参数**
               参数                  参数类型       描述

               error_msg           String     返回的错误信息。

               error_code          String     返回的错误码。

              状态码：500

<!-- PDF page 744 -->

**表 7-78 响应 Body 参数**
                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

## 请求示例
              无

## 响应示例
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

              public class ListWorkspacesForUserSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");
                    String projectId = "{project_id}";

<!-- PDF page 745 -->

ICredential auth = new BasicCredentials()
                           .withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ListWorkspacesForUserRequest request = new ListWorkspacesForUserRequest();
                      request.withInstanceId("{instance_id}");
                      request.withUserId("{user_id}");
                      try {
                         ListWorkspacesForUserResponse response = client.listWorkspacesForUser(request);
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
                     request = ListWorkspacesForUserRequest()
                     request.instance_id = "{instance_id}"
                     request.user_id = "{user_id}"
                     response = client.list_workspaces_for_user(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 746 -->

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

                  request := &model.ListWorkspacesForUserRequest{}
                  request.InstanceId = "{instance_id}"
                  request.UserId = "{user_id}"
                  response, err := client.ListWorkspacesForUser(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 747 -->

## 状态码
               状态码           描述

               200           当前用户有权限的工作空间的集合

               400           BadRequest。

               500           Internal Server Error。
