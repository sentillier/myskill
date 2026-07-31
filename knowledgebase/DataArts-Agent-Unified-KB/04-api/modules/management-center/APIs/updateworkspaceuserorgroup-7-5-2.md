---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "工作空间用户管理"
operation_id: "UpdateWorkSpaceUserOrGroup"
method: "PUT"
path: "/v2/{project_id}/{workspace_id}/users/{user_id}"
risk_level: "write"
deprecated: false
source_pages: [759, 760, 761, 762, 763, 764, 765]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.5.2 编辑工作空间用户或用户组 - UpdateWorkSpaceUserOrGroup

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 759 -->

## 功能介绍
              编辑工作空间用户或用户组。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/{workspace_id}/users/{user_id}

**表 7-93 路径参数**
               参数               是否必选            参数类型            描述

               project_id       是               String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

               workspace_id     是               String          工作空间ID ，获取方法请参见
                                                                实例ID和工作空间ID。

               user_id          是               String          用户id，可在IAM侧用户信息中
                                                                查询。

<!-- PDF page 760 -->

## 请求参数

**表 7-94 请求 Header 参数**

               参数             是否必选       参数类型            描述

               X-Auth-Token   是          String          用户Token，使用Token认证时
                                                         必选。通过调用IAM服务的“获
                                                         取用户Token”接口获取响应消
                                                         息头中X-Subject-Token的值。

**表 7-95 请求 Body 参数**

               参数             是否必选       参数类型            描述

               type           是          Integer         用户类型。
                                                         枚举值：
                                                         ● 0：添加用户
                                                         ● 1：添加用户组。

               user_ids       否          Array of        用户列表信息，从获取工作空间
                                         ApigIamUser     用户信息列表中获取。
                                         Dto objects

               groups         否          Array of        用户组列表信息，从获取工作空
                                         Group objects   间用户信息列表中获取。

               roles_ids      是          Array of        空间角色列表，从获取工作空间
                                         ApigRole        用户信息列表中获取。
                                         objects

**表 7-96 ApigIamUserDto**

               参数             是否必选       参数类型            描述

               user_id        否          String          用户id，从获取工作空间用户信
                                                         息列表中获取。

               user_name      否          String          用户名，从获取工作空间用户信
                                                         息列表中获取。

               domain_id      否          String          租户id，从获取工作空间用户信
                                                         息列表中获取。

               domain_name    否          String          租户名，从获取工作空间用户信
                                                         息列表中获取。

               is_domain_ow   否          Boolean         是否是空间拥有者，从获取工作
               ner                                       空间用户信息列表中获取。

<!-- PDF page 761 -->

**表 7-97 Group**
                  参数                 是否必选         参数类型          描述

                  id                 否            String        用户组id，从获取工作空间用户
                                                                信息列表中获取。

                  name               否            String        用户组名，从获取工作空间用户
                                                                信息列表中获取。

**表 7-98 ApigRole**
                  参数                 是否必选         参数类型          描述

                  role_id            否            String        角色id，可以从角色列表信息中
                                                                获取，r00001：管理员；
                                                                r00002：开发者；r00003：运
                                                                维者；r00004：访客。

## 响应参数
              状态码：200
              Success，修改工作空间用户成功。
              状态码：400

**表 7-99 响应 Body 参数**
                  参数                     参数类型              描述

                  error_msg              String            返回的错误信息。

                  error_code             String            返回的错误码。

              状态码：500

**表 7-100 响应 Body 参数**
                  参数                     参数类型              描述

                  error_msg              String            返回的错误信息。

                  error_code             String            返回的错误码。

## 请求示例
              {
                  "user_ids" : [ {

<!-- PDF page 762 -->

"user_id" : "2d032145d82546b5b83cd7a6fd7d0afc",
                    "user_name" : "ei_dayu_n30011721",
                    "domain_id" : "0833a5736980d53b0f22c0102ffcbfc0",
                    "domain_name" : "user_example",
                    "is_domain_owner" : false
                  } ],
                  "roles_ids" : [ {
                    "role_id" : "r00003"
                  } ],
                  "type" : 0
              }

## 响应示例
              状态码：200
              Success，修改工作空间用户成功。
              {
                  "message" : null,
                  "is_success" : true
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

              public class UpdateWorkSpaceUserOrGroupSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running

<!-- PDF page 763 -->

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
                      UpdateWorkSpaceUserOrGroupRequest request = new UpdateWorkSpaceUserOrGroupRequest();
                      request.withWorkspaceId("{workspace_id}");
                      request.withUserId("{user_id}");
                      try {
                         UpdateWorkSpaceUserOrGroupResponse response = client.updateWorkSpaceUserOrGroup(request);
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
                     request = UpdateWorkSpaceUserOrGroupRequest()
                     request.workspace_id = "{workspace_id}"
                     request.user_id = "{user_id}"
                     response = client.update_work_space_user_or_group(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)

<!-- PDF page 764 -->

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
                      return
                  }

                  client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.UpdateWorkSpaceUserOrGroupRequest{}
                  request.WorkspaceId = "{workspace_id}"
                  request.UserId = "{user_id}"
                  response, err := client.UpdateWorkSpaceUserOrGroup(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 765 -->

## 状态码
               状态码          描述

               200          Success，修改工作空间用户成功。

               400          BadRequest。

               500          Internal Server Error。
