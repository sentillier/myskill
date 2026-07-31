---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "BatchDeleteSecurityPermissionSetMembers"
method: "POST"
path: "/v1/{project_id}/security/permission-sets/{permission_set_id}/members/"
risk_level: "write"
deprecated: false
source_pages: [3761, 3762, 3763, 3764, 3765]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.9 批量删除权限集成员 - BatchDeleteSecurityPermissionSetMembers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3761 -->

## 功能介绍
              批量删除权限集成员。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/permission-sets/{permission_set_id}/members/
              batch-delete

**表 12-40 路径参数**

                  参数                  是否必选           参数类型      描述

                  project_id          是              String    项目ID，获取方法请参见项目ID
                                                               和账号ID。

<!-- PDF page 3762 -->

参数                  是否必选               参数类型                描述

               permission_se       是                  String              权限集id。
               t_id

## 请求参数

**表 12-41 请求 Header 参数**
               参数                  是否必选               参数类型                描述

               workspace           是                  String              工作空间ID，获取方法请参见实
                                                                          例ID和工作空间ID。

               X-Auth-Token        是                  String              IAM Token，通过调用IAM服务
                                                                          获取用户Token接口获取（响应
                                                                          消息头中X-Subject-Token的
                                                                          值）使用Token认证时必选。

**表 12-42 请求 Body 参数**
               参数                  是否必选               参数类型                描述

               dw_id               否                  String              数据连接id。获取方法请参见查
                                                                          询数据连接列表。

               ids                 否                  Array of            权限集权限列表id。获取方法请
                                                      strings             参见查询权限集的权限列表。

## 响应参数
              状态码：204
              No Content
              状态码：400

**表 12-43 响应 Body 参数**
               参数                      参数类型                      描述

               error_code              String                    错误码。

               error_msg               String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-sets/members/batch-delete

<!-- PDF page 3763 -->

{
                  "dw_id" : null,
                  "ids" : [ "d9ff4b06db43e3d4f81de1e60077a480" ]
              }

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
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class BatchDeleteSecurityPermissionSetMembersSolution {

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
                    BatchDeleteSecurityPermissionSetMembersRequest request = new
              BatchDeleteSecurityPermissionSetMembersRequest();
                    request.withPermissionSetId("{permission_set_id}");
                    BatchDeleteBaseDTO body = new BatchDeleteBaseDTO();
                    List<String> listbodyIds = new ArrayList<>();
                    listbodyIds.add("d9ff4b06db43e3d4f81de1e60077a480");
                    body.withIds(listbodyIds);
                    request.withBody(body);
                    try {
                        BatchDeleteSecurityPermissionSetMembersResponse response =
              client.batchDeleteSecurityPermissionSetMembers(request);
                        System.out.println(response.toString());
                    } catch (ConnectionException e) {
                        e.printStackTrace();
                    } catch (RequestTimeoutException e) {
                        e.printStackTrace();
                    } catch (ServiceResponseException e) {

<!-- PDF page 3764 -->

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
                     request = BatchDeleteSecurityPermissionSetMembersRequest()
                     request.permission_set_id = "{permission_set_id}"
                     listIdsbody = [
                         "d9ff4b06db43e3d4f81de1e60077a480"
                     ]
                     request.body = BatchDeleteBaseDTO(
                         ids=listIdsbody
                     )
                     response = client.batch_delete_security_permission_set_members(request)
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

<!-- PDF page 3765 -->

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

                  request := &model.BatchDeleteSecurityPermissionSetMembersRequest{}
                  request.PermissionSetId = "{permission_set_id}"
                  var listIdsbody = []string{
                      "d9ff4b06db43e3d4f81de1e60077a480",
                  }
                  request.Body = &model.BatchDeleteBaseDto{
                      Ids: &listIdsbody,
                  }
                  response, err := client.BatchDeleteSecurityPermissionSetMembers(request)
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

                  204            No Content

                  400            Bad Request
