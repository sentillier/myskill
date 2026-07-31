---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "安全管理员接口"
operation_id: "ModifySecurityAdmin"
method: "POST"
path: "/v1/{project_id}/security/admin"
risk_level: "write"
deprecated: false
source_pages: [4099, 4100, 4101, 4102, 4103, 4104]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.13.2 创建或更新安全管理员 - ModifySecurityAdmin

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4099 -->

## 功能介绍
              创建或更新安全管理员。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/admin

**表 12-391 路径参数**

               参数                是否必选          参数类型     描述

               project_id        是             String   项目ID，获取方法请参见项目ID
                                                        和账号ID。

## 请求参数

**表 12-392 请求 Header 参数**

               参数                是否必选          参数类型     描述

               workspace         是             String   工作空间ID，获取方法请参见实
                                                        例ID和工作空间ID。

<!-- PDF page 4100 -->

参数             是否必选         参数类型          描述

               X-Auth-Token   是            String        IAM Token，通过调用IAM服务
                                                         获取用户Token接口获取（响应
                                                         消息头中X-Subject-Token的
                                                         值）使用Token认证时必选。

**表 12-393 请求 Body 参数**
               参数             是否必选         参数类型          描述

               manager_type   否            String        管理员类型, USER:用户,
                                                         USER_GROUP:用户组

               manager_id     否            String        管理员id, 管理员类型为用户时,
                                                         请传入iam用户id; 管理员类型
                                                         为用户组时, 请传入iam用户组id

               manager_na     否            String        管理员名称, 管理员类型为用户
               me                                        时, 请传入iam用户名称; 管理员
                                                         类型为用户组时, 请传入iam用
                                                         户组名称

## 响应参数
              状态码：200

**表 12-394 响应 Body 参数**
               参数                 参数类型              描述

               manager_type       String            管理员类型, USER:用户, USER_GROUP:
                                                    用户组

               manager_id         String            管理员id, 管理员类型为用户时, 请传入
                                                    iam用户id; 管理员类型为用户组时, 请传
                                                    入iam用户组id

               manager_name       String            管理员名称, 管理员类型为用户时, 请传
                                                    入iam用户名称; 管理员类型为用户组时,
                                                    请传入iam用户组名称

              状态码：400

<!-- PDF page 4101 -->

**表 12-395 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/admin

              {
                  "manager_type" : "USER",
                  "manager_id" : "0833a5737480d53b2f25c010dc1a7b88",
                  "manager_name" : "test_user"
              }

## 响应示例
              状态码：200
              OK
              {
                  "manager_type" : "USER",
                  "manager_id" : "0833a5737480d53b2f25c010dc1a7b88",
                  "manager_name" : "test_user"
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

              public class ModifySecurityAdminSolution {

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

<!-- PDF page 4102 -->

.withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ModifySecurityAdminRequest request = new ModifySecurityAdminRequest();
                      DlsAdmin body = new DlsAdmin();
                      body.withManagerName("test_user");
                      body.withManagerId("0833a5737480d53b2f25c010dc1a7b88");
                      body.withManagerType(DlsAdmin.ManagerTypeEnum.fromValue("USER"));
                      request.withBody(body);
                      try {
                         ModifySecurityAdminResponse response = client.modifySecurityAdmin(request);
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
                     request = ModifySecurityAdminRequest()
                     request.body = DlsAdmin(
                        manager_name="test_user",
                        manager_id="0833a5737480d53b2f25c010dc1a7b88",
                        manager_type="USER"
                     )
                     response = client.modify_security_admin(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)

<!-- PDF page 4103 -->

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

                  request := &model.ModifySecurityAdminRequest{}
                  managerNameDlsAdmin:= "test_user"
                  managerIdDlsAdmin:= "0833a5737480d53b2f25c010dc1a7b88"
                  managerTypeDlsAdmin:= model.GetDlsAdminManagerTypeEnum().USER
                  request.Body = &model.DlsAdmin{
                      ManagerName: &managerNameDlsAdmin,
                      ManagerId: &managerIdDlsAdmin,
                      ManagerType: &managerTypeDlsAdmin,
                  }
                  response, err := client.ModifySecurityAdmin(request)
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

<!-- PDF page 4104 -->

状态码          描述

               400          Bad Request
