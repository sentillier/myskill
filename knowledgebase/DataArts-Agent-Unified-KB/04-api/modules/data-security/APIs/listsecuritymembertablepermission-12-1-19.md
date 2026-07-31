---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "ListSecurityMemberTablePermission"
method: "GET"
path: "/v1/{project_id}/security/member-permission/{user_id}"
risk_level: "read"
deprecated: false
source_pages: [3815, 3816, 3817, 3818, 3819, 3820]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.19 查询用户表权限清单 - ListSecurityMemberTablePermission

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3815 -->

## 功能介绍
              查询用户表权限清单

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/member-permission/{user_id}

<!-- PDF page 3816 -->

**表 12-94 路径参数**
               参数              是否必选       参数类型       描述

               project_id      是          String     项目ID，获取方法请参见项目ID
                                                     和账号ID。

               user_id         是          String     IAM用户id

**表 12-95 Query 参数**
               参数              是否必选       参数类型       描述

               feature         否          String     权限清单场景类型，
                                                     PERMISSION_LIST

               limit           否          Integer    每页显示的条目数量。

               offset          否          Integer    偏移量，表示从此偏移量开始查
                                                     询，该值大于等于0。

               datasource_ty   否          String     数据源类型,hive,dws,dli
               pe

               cluster_name    否          String     集群名称

               database_na     否          String     数据库名称
               me

               schema_name     否          String     schema名称

               table_name      否          String     表名称

               fuzzy_table_n   否          String     表名（模糊匹配）
               ame

               workspace_ids   否          Array of   工作空间id列表
                                          strings

## 请求参数

**表 12-96 请求 Header 参数**
               参数              是否必选       参数类型       描述

               workspace       是          String     工作空间ID，获取方法请参见实
                                                     例ID和工作空间ID。

               X-Auth-Token    是          String     IAM Token，通过调用IAM服务
                                                     获取用户Token接口获取（响应
                                                     消息头中X-Subject-Token的
                                                     值）使用Token认证时必选。

<!-- PDF page 3817 -->

## 响应参数
              状态码：200

**表 12-97 响应 Body 参数**
               参数                  参数类型             描述

               total               Integer          权限总数

               member_permissi     Array of         成员权限列表（包含权限集的和权限审
               on_list             MemberPermissi   批）
                                   on objects

**表 12-98 MemberPermission**
               参数                  参数类型             描述

               permission_set_id   String           权限集ID

               permission_source   String           权限来源：1、权限集名称。2、权限审
                                                    批

               permission_action   String           权限类别
               s                                    ● ALL 所有权限
                                                    ● SELECT 查询
                                                    ● UPDATE 修改表
                                                    ● CREATE 创建表
                                                    ● DROP 删除表
                                                    ● ALTER 修改表结构
                                                    ● INDEX 即将到期
                                                    ● LOCK 加锁
                                                    ● READ 读
                                                    ● WRITE 写

               url                 String           Hive数据源，指定url权限的策略信息

               datasource_type     String           数据源类型

               cluster_name        String           集群名

               database_name       String           数据库名

               schema_name         String           schema名

               table_name          String           表名

               column_name         String           列名

<!-- PDF page 3818 -->

## 请求示例
              无

## 响应示例
              状态码：200
              ok
              {
                  "total" : 1,
                  "member_permission_list" : [ {
                    "database_name" : "dls",
                    "datasource_type" : "HIVE",
                    "schema_name" : null,
                    "table_name" : "dls_hive_samples_101",
                    "column_name" : "test_column",
                    "cluster_name" : "mrs_cluster",
                    "permission_actions" : "SELECT",
                    "permission_set_id" : null,
                    "permission_source" : "权限审批",
                    "url" : null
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

              public class ListSecurityMemberTablePermissionSolution {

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
                      ListSecurityMemberTablePermissionRequest request = new

<!-- PDF page 3819 -->

ListSecurityMemberTablePermissionRequest();
                    request.withUserId("{user_id}");
                    try {
                        ListSecurityMemberTablePermissionResponse response =
              client.listSecurityMemberTablePermission(request);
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
                   request = ListSecurityMemberTablePermissionRequest()
                   request.user_id = "{user_id}"
                   response = client.list_security_member_table_permission(request)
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

<!-- PDF page 3820 -->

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

                  request := &model.ListSecurityMemberTablePermissionRequest{}
                  request.UserId = "{user_id}"
                  response, err := client.ListSecurityMemberTablePermission(request)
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

                  200            ok
