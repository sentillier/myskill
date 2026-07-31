---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "ListSecurityPermissionSets"
method: "GET"
path: "/v1/{project_id}/security/permission-sets"
risk_level: "read"
deprecated: false
source_pages: [3724, 3725, 3726, 3727, 3728, 3729, 3730]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.2 查询权限集列表 - ListSecurityPermissionSets

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3724 -->

## 功能介绍
              查询权限集列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/permission-sets

<!-- PDF page 3725 -->

**表 12-6 路径参数**
               参数              是否必选       参数类型      描述

               project_id      是          String    项目ID，获取方法请参见项目ID
                                                    和账号ID。

**表 12-7 Query 参数**
               参数              是否必选       参数类型      描述

               limit           否          Integer   每页显示的条目数量。

               offset          否          Integer   偏移量，表示从此偏移量开始查
                                                    询，该值大于等于0。

               name            否          String    名称。

               parent_id       否          String    父权限集id。

               type_filter     否          String    权限集类型过
                                                    滤,TOP_PERMISSION_SET,SUB_
                                                    PERMISSION_SET,ALL_PERMIS
                                                    SION_SET。

               manager_id      否          String    管理员id。

               manager_na      否          String    管理员名称。
               me

               manager_type    否          String    管理员类
                                                    型,USER,USER_GROUP。

               datasource_ty   否          String    数据源类型
               pe                                   ● HIVE数据源
                                                    ● DWS数据源
                                                    ● DLI数据源

               sync_status     否          String    同步状
                                                    态,UNKNOWN,NOT_SYNC,SYN
                                                    CING,SYNC_SUCCESS,SYNC_FA
                                                    IL

               order_by        否          String    排序参数,
                                                    NAME,CREATE_TIME,UPDATE_
                                                    TIME。

               order_by_asc    否          Boolean   是否升序（仅指定排序参数时有
                                                    效）。

<!-- PDF page 3726 -->

## 请求参数

**表 12-8 请求 Header 参数**

               参数                是否必选          参数类型           描述

               workspace         是             String         工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Auth-Token      是             String         IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-9 响应 Body 参数**

               参数                    参数类型               描述

               total                 Integer            总条数。

               permission_sets       Array of           权限集列表。
                                     PermissionSet
                                     objects

**表 12-10 PermissionSet**

               参数                    参数类型               描述

               id                    String             编号。

               parent_id             String             父权限集id。

               name                  String             名称。

               description           String             描述。

               type                  String             权限集类型, COMMON,
                                                        MRS_MANAGED

               managed_cluster_      String             纳管角色所在集群id（仅纳管类权限集需
               id                                       要）。

               managed_cluster_      String             纳管角色所在集群名称（仅纳管类权限
               name                                     集需要）。

               project_id            String             项目id。

               domain_id             String             租户id。

<!-- PDF page 3727 -->

参数                      参数类型                     描述

                  instance_id             String                   实例id。

                  manager_id              String                   管理员id。

                  manager_name            String                   管理员名称。

                  manager_type            String                   管理员类型。

                  datasource_type         String                   数据源类型。

                  sync_status             String                   同步状
                                                                   态,UNKNOWN,NOT_SYNC,SYNCING,SY
                                                                   NC_SUCCESS,SYNC_FAIL

                  sync_msg                String                   同步信息。

                  sync_time               Long                     同步时间。

                  create_time             Long                     创建时间。

                  create_user             String                   创建者。

                  update_time             Long                     更新时间。

                  update_user             String                   更新者。

              状态码：400

**表 12-11 响应 Body 参数**

                  参数                      参数类型                     描述

                  error_code              String                   错误码。

                  error_msg               String                   错误描述。

## 请求示例
              v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-sets?
              offset=0&limit=10&type_filter=TOP_PERMISSION_SET

## 响应示例
              状态码：200
              OK
              {
                  "permission_sets" : [ {
                   "create_time" : 1698202688000,
                   "create_user" : "ei_dayu_test_01",
                   "datasource_type" : null,
                   "description" : "test permission set",
                   "domain_id" : "0833a5736980d53b0f22c0102ffcbfc0",

<!-- PDF page 3728 -->

"id" : "fea96c90024711b8bf8d6886407b814b",
                    "instance_id" : "dd97167b873d4a79b2aad54d4370a3bc",
                    "managed_cluster_id" : null,
                    "managed_cluster_name" : null,
                    "manager_id" : "b43927a45a514e93ba70524b28923500",
                    "manager_name" : "common_user",
                    "manager_type" : "USER",
                    "name" : "test_permission_set",
                    "parent_id" : "0",
                    "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
                    "sync_msg" : null,
                    "sync_status" : "NOT_SYNC",
                    "sync_time" : null,
                    "type" : "COMMON",
                    "update_time" : 1698202688000,
                    "update_user" : "ei_dayu_test_01"
                  } ],
                  "total" : 1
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

              public class ListSecurityPermissionSetsSolution {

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
                     ListSecurityPermissionSetsRequest request = new ListSecurityPermissionSetsRequest();
                     try {
                        ListSecurityPermissionSetsResponse response = client.listSecurityPermissionSets(request);
                        System.out.println(response.toString());
                     } catch (ConnectionException e) {
                        e.printStackTrace();
                     } catch (RequestTimeoutException e) {
                        e.printStackTrace();
                     } catch (ServiceResponseException e) {

<!-- PDF page 3729 -->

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
                     request = ListSecurityPermissionSetsRequest()
                     response = client.list_security_permission_sets(request)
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

<!-- PDF page 3730 -->

WithAk(ak).
                    WithSk(sk).
                    WithProjectId(projectId).
                    Build()

                  client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ListSecurityPermissionSetsRequest{}
                  response, err := client.ListSecurityPermissionSets(request)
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

                  400            Bad Request
