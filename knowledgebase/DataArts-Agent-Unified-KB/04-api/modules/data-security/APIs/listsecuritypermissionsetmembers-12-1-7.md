---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "ListSecurityPermissionSetMembers"
method: "GET"
path: "/v1/{project_id}/security/permission-sets/{permission_set_id}/members"
risk_level: "read"
deprecated: false
source_pages: [3751, 3752, 3753, 3754, 3755, 3756]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.7 查询权限集成员列表 - ListSecurityPermissionSetMembers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3751 -->

## 功能介绍
              查询权限集成员列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/permission-sets/{permission_set_id}/members

**表 12-29 路径参数**
               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

               permission_se   是               String          权限集id。
               t_id

**表 12-30 Query 参数**
               参数              是否必选            参数类型            描述

               limit           否               Integer         每页显示的条目数量。

               offset          否               Integer         偏移量，表示从此偏移量开始查
                                                               询，该值大于等于0。

               member_nam      否               String          成员名称。
               e

               member_type     否               String          成员类型, USER, USER_GROUP,
                                                               WORKSPACE_ROLE。

               order_by        否               String          排序参数, CREATE_TIME,
                                                               MEMBER_NAME。

               order_by_asc    否               Boolean         是否升序（仅指定排序参数时有
                                                               效）。

<!-- PDF page 3752 -->

## 请求参数

**表 12-31 请求 Header 参数**

               参数              是否必选          参数类型           描述

               workspace       是             String         工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               X-Auth-Token    是             String         IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-32 响应 Body 参数**

               参数                  参数类型               描述

               total               Integer            总条数。

               permission_set_m    Array of           成员列表。
               embers              PermissionSetMe
                                   mber objects

**表 12-33 PermissionSetMember**

               参数                  参数类型               描述

               id                  String             id。

               permission_set_id   String             权限集id。

               project_id          String             项目id。

               instance_id         String             实例id。

               member_type         String             成员类型, 用户/用户组/工作空间角色(废
                                                      弃)/集群角色, USER, USER_GROUP,
                                                      WORKSPACE_ROLE, CLUSTER_ROLE

               member_id           String             成员id。

               member_name         String             成员名称。

               member_status       String             成员状态, NORMAL, UNFINISHED

               workspace           String             工作空间(仅工作空间角色需要)。

<!-- PDF page 3753 -->

参数                       参数类型                     描述

                  cluster_type             String                   集群类型(仅集群角色需要), MRS, DWS,
                                                                    DLI。

                  cluster_id               String                   集群id(仅集群角色需要)。

                  cluster_name             String                   集群名称(仅集群角色需要)。

                  create_time              Long                     创建时间。

                  create_user              String                   创建者。

                  deadline                 Long                     到期时间。

              状态码：400

**表 12-34 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码。

                  error_msg                String                   错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-sets/members

## 响应示例
              状态码：200

              OK
              {
                  "permission_set_members" : [ {
                    "cluster_id" : null,
                    "cluster_name" : null,
                    "cluster_type" : null,
                    "create_time" : 1698204793000,
                    "create_user" : "ei_dayu_test_01",
                    "deadline" : null,
                    "id" : "d9ff4b06db43e3d4f81de1e60077a480",
                    "instance_id" : "dd97167b873d4a79b2aad54d4370a3bc",
                    "member_id" : "b43927a45a514e93ba70524b28923500",
                    "member_name" : "common_user",
                    "member_status" : "NORMAL",
                    "member_type" : "USER",
                    "permission_set_id" : "fea96c90024711b8bf8d6886407b814b",
                    "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
                    "workspace" : null
                  } ],
                  "total" : 1
              }

<!-- PDF page 3754 -->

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

              public class ListSecurityPermissionSetMembersSolution {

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
                    ListSecurityPermissionSetMembersRequest request = new ListSecurityPermissionSetMembersRequest();
                    request.withPermissionSetId("{permission_set_id}");
                    try {
                        ListSecurityPermissionSetMembersResponse response =
              client.listSecurityPermissionSetMembers(request);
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

<!-- PDF page 3755 -->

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
                   request = ListSecurityPermissionSetMembersRequest()
                   request.permission_set_id = "{permission_set_id}"
                   response = client.list_security_permission_set_members(request)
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

                request := &model.ListSecurityPermissionSetMembersRequest{}
                request.PermissionSetId = "{permission_set_id}"
                response, err := client.ListSecurityPermissionSetMembers(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {

<!-- PDF page 3756 -->

fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码             描述

                  200             OK

                  400             Bad Request
