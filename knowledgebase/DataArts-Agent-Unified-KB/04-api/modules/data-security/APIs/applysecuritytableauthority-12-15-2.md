---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限审批接口"
operation_id: "ApplySecurityTableAuthority"
method: "POST"
path: "/v1/{project_id}/security/permission-application/table"
risk_level: "write"
deprecated: false
source_pages: [4165, 4166, 4167, 4168, 4169, 4170]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.15.2 提交表权限申请 - ApplySecurityTableAuthority

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4165 -->

## 功能介绍
              提交表权限申请

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/permission-application/table

**表 12-436 路径参数**
               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 12-437 请求 Header 参数**
               参数              是否必选             参数类型            描述

               X-Auth-Token    是                String          IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值）使用Token认证时必选。

<!-- PDF page 4166 -->

**表 12-438 请求 Body 参数**
               参数              是否必选          参数类型              描述

               approver        否             TableApprov       申请审批人，由 /v1/
                                             er object         {project_id}/security/
                                                               permission-application/table/
                                                               approvers返回

               table_info      否             ListSecurityT     申请的表信息
                                             ableApprover
                                             sRequestBod
                                             y object

               proposers       否             Array of          申请人列表
                                             TablePropose
                                             rs objects

               reason          否             String            申请理由

**表 12-439 TableApprover**
               参数              是否必选          参数类型              描述

               id              否             String            审批人id

               name            否             String            审批人姓名

               permission_se   否             String            权限集id
               t_id

               type            否             Integer           审批人类型, 0 用户 1 用户组 2
                                                               角色（空间管理员）

               workspace_id    否             String            空间id

               table_approve   否             String            安全管理员：
               r_type                                          SECURITY_MANAGER，空间权
                                                               限集管理员
                                                               WORKSPACE_PERMISSION_SE
                                                               T_MANAGER，权限集管理员
                                                               PERMISSION_SET_MANAGER

**表 12-440 ListSecurityTableApproversRequestBody**
               参数              是否必选          参数类型              描述

               instance_id     否             String            实例id

               datasource_ty   否             String            数据源类型,hive,dws,dli
               pe

<!-- PDF page 4167 -->

参数               是否必选         参数类型             描述

               cluster_id       否            String           集群id,dli传DLI，dws和mrs-
                                                              hive传对应的集群id

               schema_name      否            String           schema名称，dws需要传这个
                                                              字段

               database_na      否            String           数据库名称
               me

               table_name       否            String           表名称

               expire_time      否            Long             权限到期时间时间戳，毫秒。

**表 12-441 TableProposers**

               参数               是否必选         参数类型             描述

               id               否            String           申请人id，权限组id

               name             否            String           申请人姓名

               type             否            Integer          审批人类型, 0 用户 1 用户组

## 响应参数
              状态码：200

**表 12-442 响应 Body 参数**

               参数                   参数类型               描述

               describe             String             描述

               permission_center    String             审批页面地址
               _url

               workspace_id         String             工作空间id

               application_id       String             工单id

              状态码：400

**表 12-443 响应 Body 参数**

               参数                   参数类型               描述

               error_code           String             错误码。

<!-- PDF page 4168 -->

参数                         参数类型                        描述

               error_msg                  String                      错误描述。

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
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ApplySecurityTableAuthoritySolution {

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
                   ApplySecurityTableAuthorityRequest request = new ApplySecurityTableAuthorityRequest();
                   try {
                      ApplySecurityTableAuthorityResponse response = client.applySecurityTableAuthority(request);
                      System.out.println(response.toString());
                   } catch (ConnectionException e) {
                      e.printStackTrace();
                   } catch (RequestTimeoutException e) {
                      e.printStackTrace();
                   } catch (ServiceResponseException e) {
                      e.printStackTrace();
                      System.out.println(e.getHttpStatusCode());

<!-- PDF page 4169 -->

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
                     request = ApplySecurityTableAuthorityRequest()
                     response = client.apply_security_table_authority(request)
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

<!-- PDF page 4170 -->

WithProjectId(projectId).
                    Build()

                  client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ApplySecurityTableAuthorityRequest{}
                  response, err := client.ApplySecurityTableAuthority(request)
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
