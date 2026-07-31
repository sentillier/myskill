---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "ListSecurityUserTablePermission"
method: "POST"
path: "/v1/{project_id}/security/permission-application/user-table-permissions"
risk_level: "read"
deprecated: false
source_pages: [3810, 3811, 3812, 3813, 3814, 3815]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.18 查询用户对表的权限 - ListSecurityUserTablePermission

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3810 -->

## 功能介绍
              查询用户对表的权限

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/permission-application/user-table-permissions

**表 12-86 路径参数**
               参数                是否必选          参数类型             描述

               project_id        是             String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

<!-- PDF page 3811 -->

## 请求参数

**表 12-87 请求 Header 参数**

               参数              是否必选       参数类型         描述

               instance        否          String       dataarts实例id

**表 12-88 请求 Body 参数**

               参数              是否必选       参数类型         描述

               table_list      否          Array of     需要查询的表
                                          table_list
                                          objects

               proposer        是          proposer     需要查询的人
                                          object

**表 12-89 table_list**

               参数              是否必选       参数类型         描述

               datasource_ty   是          String       必填，数据源类型，枚举：
               pe                                      HIVE、DLI、DWS

               cluster_id      否          String       数据源集群id ，Mrs和dws数据
                                                       源必填，dli数据源可不传

               database_na     是          String       必填，数据库名称
               me

               schema_name     否          String       Mrs、dli数据源非必填，dws数
                                                       据源必填，dws数据源Schema
                                                       名称

               table_name      是          String       必填，表名称

**表 12-90 proposer**

               参数              是否必选       参数类型         描述

               id              是          String       必填，用户、用户组id，iam接
                                                       口获取

               name            否          String       非必填，用户、用户组name，
                                                       iam接口获取

               type            是          Integer      必填，枚举，0用户

<!-- PDF page 3812 -->

## 响应参数
              状态码：200

**表 12-91 响应 Body 参数**
                  参数                参数类型                  描述

                  table_list        Array of table_list   需要查询的表
                                    objects

                  proposer          proposer object       需要查询的人

**表 12-92 table_list**
                  参数                参数类型                  描述

                  datasource_type   String                必填，数据源类型，枚举：HIVE、DLI、
                                                          DWS

                  cluster_id        String                数据源集群id ，Mrs和dws数据源必填，
                                                          dli数据源可不传

                  database_name     String                必填，数据库名称

                  schema_name       String                Mrs、dli数据源非必填，dws数据源必
                                                          填，dws数据源Schema名称

                  table_name        String                必填，表名称

**表 12-93 proposer**
                  参数                参数类型                  描述

                  id                String                必填，用户、用户组id，iam接口获取

                  name              String                非必填，用户、用户组name，iam接口
                                                          获取

                  type              Integer               必填，枚举，0用户

## 请求示例
              无

## 响应示例
              状态码：200
              ok
              {
                  "proposer" : {

<!-- PDF page 3813 -->

"id" : "c0d7abd912d840f0bd3e03eba249a0fc",
                    "name" : "lyh",
                    "type" : 0
                  },
                  "table_list" : [ {
                    "cluster_id" : "ddba4908-0316-4676-af32-313e9f25f322",
                    "database_name" : "dls",
                    "datasource_type" : "HIVE",
                    "schema_name" : null,
                    "table_name" : "dls_hive_samples_101"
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

              public class ListSecurityUserTablePermissionSolution {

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
                     ListSecurityUserTablePermissionRequest request = new ListSecurityUserTablePermissionRequest();
                     try {
                        ListSecurityUserTablePermissionResponse response = client.listSecurityUserTablePermission(request);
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

<!-- PDF page 3814 -->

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
                     request = ListSecurityUserTablePermissionRequest()
                     response = client.list_security_user_table_permission(request)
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

<!-- PDF page 3815 -->

dataartsstudio.DataArtsStudioClientBuilder().
                      WithRegion(region.ValueOf("<YOUR REGION>")).
                      WithCredential(auth).
                      Build())

                  request := &model.ListSecurityUserTablePermissionRequest{}
                  response, err := client.ListSecurityUserTablePermission(request)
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
