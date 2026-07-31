---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "ListSecurityDatasourceActions"
method: "GET"
path: "/v1/{project_id}/security/permission-sets/datasource/actions"
risk_level: "read"
deprecated: false
source_pages: [3805, 3806, 3807, 3808, 3809, 3810]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.17 查询数据操作信息 - ListSecurityDatasourceActions

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3805 -->

## 功能介绍
              查询数据操作信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/permission-sets/datasource/actions

**表 12-81 路径参数**

                  参数                  是否必选           参数类型       描述

                  project_id          是              String     项目ID，获取方法请参见项目ID
                                                                和账号ID。

<!-- PDF page 3806 -->

**表 12-82 Query 参数**
               参数              是否必选       参数类型     描述

               parent_permis   是          String   父权限集ID。获取方法请参见查
               sion_set_id                         询权限集列表
                                                   注意：
                                                   ● 当该值为0时，则所有库表均
                                                     支持查询。
                                                   ● 当该值为父权限集ID时，则
                                                     基于父权限集中的权限查
                                                     询。

               cluster_id      是          String   集群ID，获取方法请参见查询单
                                                   个数据连接信息
                                                   ● 查询Hive和DWS数据源操作
                                                     信息时该数值为必填项，当
                                                     数据源为DLI时无需填写。

               datasource_ty   是          String   数据源类型
               pe                                  ● HIVE数据源
                                                   ● DWS数据源
                                                   ● DLI数据源

               database_na     否          String   数据库名
               me                                  注意：该值作为查询关键字时，
                                                   不能与url同时存在，需要指定
                                                   其一进行查询。
               schema_name     否          String   schema名称。

               table_name      否          String   数据表名称。

               column_name     否          String   数据字段名称。

               url             否          String   url路径名称
                                                   注意：该值作为查询关键字时，
                                                   不能与database_name同时存
                                                   在，需要指定其一进行查询

## 请求参数

**表 12-83 请求 Header 参数**
               参数              是否必选       参数类型     描述

               workspace       是          String   工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

<!-- PDF page 3807 -->

参数                  是否必选                 参数类型               描述

                  X-Auth-Token        是                    String             IAM Token，通过调用IAM服务
                                                                              获取用户Token接口获取（响应
                                                                              消息头中X-Subject-Token的
                                                                              值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-84 响应 Body 参数**

                  参数                        参数类型                      描述

                  permission_action         Array of strings          权限操作列表。
                  s

              状态码：400

**表 12-85 响应 Body 参数**

                  参数                        参数类型                      描述

                  error_code                String                    错误码。

                  error_msg                 String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-sets/datasource/actions?
              parent_permission_set_id=0&cluster_id=dc425074-26b3-479c-9e2f-
              b103c0cdd90f&datasource_type=HIVE&database_name=bigdatatest

              {
                  "parent_permission_set_id" : "0",
                  "cluster_id" : "dc425074-26b3-479c-9e2f-b103c0cdd90f",
                  "datasource_type" : "HIVE",
                  "database_name" : "bigdatatest"
              }

## 响应示例
              状态码：200

              OK
              {
                "permission_actions" : [ "ALL", "SELECT", "UPDATE", "CREATE", "DROP", "ALTER", "INDEX", "READ",
              "WRITE" ]
              }

<!-- PDF page 3808 -->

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

              public class ListSecurityDatasourceActionsSolution {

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
                      ListSecurityDatasourceActionsRequest request = new ListSecurityDatasourceActionsRequest();
                      try {
                         ListSecurityDatasourceActionsResponse response = client.listSecurityDatasourceActions(request);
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

<!-- PDF page 3809 -->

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
                     request = ListSecurityDatasourceActionsRequest()
                     response = client.list_security_datasource_actions(request)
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

                  request := &model.ListSecurityDatasourceActionsRequest{}
                  response, err := client.ListSecurityDatasourceActions(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 3810 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          OK

               400          Bad Request
