---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限审批接口"
operation_id: "ListSecurityTableApprovers"
method: "POST"
path: "/v1/{project_id}/security/permission-application/table/approvers"
risk_level: "read"
deprecated: false
source_pages: [4160, 4161, 4162, 4163, 4164]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.15.1 获取表权限审批人列表 - ListSecurityTableApprovers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4160 -->

## 功能介绍
              获取表权限审批人列表

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/permission-application/table/approvers

**表 12-430 路径参数**

               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

<!-- PDF page 4161 -->

## 请求参数

**表 12-431 请求 Header 参数**
               参数               是否必选          参数类型          描述

               X-Auth-Token     是             String        IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值）使用Token认证时必选。

**表 12-432 请求 Body 参数**
               参数               是否必选          参数类型          描述

               instance_id      否             String        实例id

               datasource_ty    否             String        数据源类型,hive,dws,dli
               pe

               cluster_id       否             String        集群id,dli传DLI，dws和mrs-
                                                            hive传对应的集群id

               schema_name      否             String        schema名称，dws需要传这个
                                                            字段

               database_na      否             String        数据库名称
               me

               table_name       否             String        表名称

               expire_time      否             Long          权限到期时间时间戳，毫秒。

## 响应参数
              状态码：200

**表 12-433 响应 Body 参数**
               参数                   参数类型               描述

               approvers            Array of           审批人列表
                                    TableApprover
                                    objects

               has_table_rule       Boolean            是否已经有权限

<!-- PDF page 4162 -->

**表 12-434 TableApprover**

               参数                        参数类型                      描述

               id                        String                    审批人id

               name                      String                    审批人姓名

               permission_set_id         String                    权限集id

               type                      Integer                   审批人类型, 0 用户 1 用户组 2 角色（空
                                                                   间管理员）

               workspace_id              String                    空间id

               table_approver_ty         String                    安全管理员：SECURITY_MANAGER，空
               pe                                                  间权限集管理员
                                                                   WORKSPACE_PERMISSION_SET_MANA
                                                                   GER，权限集管理员
                                                                   PERMISSION_SET_MANAGER

              状态码：400

**表 12-435 响应 Body 参数**

               参数                        参数类型                      描述

               error_code                String                    错误码。

               error_msg                 String                    错误描述。

## 请求示例
              无

## 响应示例
              无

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

<!-- PDF page 4163 -->

import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ListSecurityTableApproversSolution {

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
                      ListSecurityTableApproversRequest request = new ListSecurityTableApproversRequest();
                      try {
                         ListSecurityTableApproversResponse response = client.listSecurityTableApprovers(request);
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

<!-- PDF page 4164 -->

try:
                     request = ListSecurityTableApproversRequest()
                     response = client.list_security_table_approvers(request)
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

                  request := &model.ListSecurityTableApproversRequest{}
                  response, err := client.ListSecurityTableApprovers(request)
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

                  400            Bad Request
