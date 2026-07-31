---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "审批管理接口"
operation_id: "ListApprovers"
method: "GET"
path: "/v2/{project_id}/design/approvals/users"
risk_level: "read"
deprecated: false
source_pages: [1265, 1266, 1267, 1268, 1269, 1270, 1271, 1272]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.8.7 查询审批人列表 - ListApprovers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1265 -->

## 功能介绍
              查询审批人列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/approvals/users

**表 8-422 路径参数**

               参数              是否必选            参数类型         描述

               project_id      是               String       项目ID，获取方法请参见项目ID
                                                            和账号ID。

**表 8-423 Query 参数**

               参数              是否必选            参数类型         描述

               approver_nam    否               String       审核人姓名。
               e

               limit           否               Integer      每页查询条数，即查询Y条数
                                                            据。默认值50，取值范围
                                                            [1,100]。

<!-- PDF page 1266 -->

参数             是否必选              参数类型           描述

               offset         否                 Integer        查询起始坐标，即跳过X条数
                                                               据，仅支持0或limit的整数倍，
                                                               不满足则向下取整，默认值0。

## 请求参数

**表 8-424 请求 Header 参数**
               参数             是否必选              参数类型           描述

               X-Auth-Token   是                 String         IAM Token，通过调用IAM服务
                                                               获取用户Token接口获取（响应
                                                               消息头中X-Subject-Token的
                                                               值）
                                                               使用Token认证时必选。

               workspace      是                 String         工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

               X-Project-Id   否                 String         项目ID，获取方法请参见项目ID
                                                               和账号ID。
                                                               多project场景采用AK/SK认证的
                                                               接口请求，则该字段必选。

               Content-Type   否                 String         默认值：application/
                                                               json;charset=UTF-8
                                                               可选，有Body体的情况下必
                                                               选，没有Body体则无需填写和
                                                               校验。

## 响应参数
              状态码：200

**表 8-425 响应 Body 参数**
               参数                 参数类型                    描述

               data               data object             data，统一的返回结果的最外层数据结
                                                          构。

<!-- PDF page 1267 -->

**表 8-426 data**
               参数                  参数类型           描述

               value               value object   value，统一的返回结果的外层数据结
                                                  构。

**表 8-427 value**
               参数                  参数类型           描述

               total               Integer        总量。

               records             Array of       查询到的审批人对象（ApproverVO）数
                                   ApproverVO     组。
                                   objects

**表 8-428 ApproverVO**
               参数                  参数类型           描述

               id                  String         审批单ID，ID字符串。

               approver_name       String         审批人姓名。

               user_id             String         审批人ID。

               user_name           String         审批人名称。

               email               String         email信息。

               user_type           String         用户类型。
                                                  枚举值：
                                                  ● BIZ_METRIC_OWNER: 业务指标责任
                                                    人
                                                  ● APPROVER: 审批人
                                                  ● BIZ_METRIC_OWNER_AND_APPROV
                                                    ER: 业务指标责任人是审核人

               phone_number        String         电话号码。

               create_by           String         创建人。

               create_time         String         创建时间，格式遵循RFC3339，精确到
                                                  秒，UTC时区，即yyyy-mm-
                                                  ddTHH:MM:SSZ，如
                                                  1970-01-01T00:00:00Z。

               app_name            String         业务系统名称。

               topic_urn           String         smn主题urn。

<!-- PDF page 1268 -->

参数             参数类型      描述

               project_id     String    项目ID。

              状态码：400

**表 8-429 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：401

**表 8-430 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：403

**表 8-431 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：404

**表 8-432 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

<!-- PDF page 1269 -->

参数                              参数类型                              描述

                  error_msg                       String                            错误信息。

                  data                            Object                            返回的数据信息。

## 请求示例
              查询审批人列表。
              GET https://{endpoint}/v2/{project_id}/design/approvals/users

## 响应示例
              状态码：200
              Success，返回data数据是ApproverVO列表和数目。
              {
                "data" : {
                  "value" : {
                    "total" : 1,
                    "records" : [ {
                      "id" : "42821",
                      "approver_name" : "test_user",
                      "user_id" : "0833a573fe80d5401f6dc010a775569a",
                      "user_name" : "test_user",
                      "email" :
              "B***************************************************************************************************************************************
              ********************************************************user",
                      "user_type" : null,
                      "phone_number" :
              "B***************************************************************************************************************************************
              ***********************************************************E",
                      "create_by" : "test_user",
                      "create_time" : "2024-04-19T09:59:58.000Z",
                      "app_name" : "dlg_ds",
                      "topic_urn" : "urn:smn:xx-xx-xx:0833a5737480d53b2f25c010dc1a7b88:DataArts_Topic_Approver_xx-xx-
              xx_0833a5737480d53b2f25c010dc1a7b88_dlg_ds_d8wwN1SH",
                      "project_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3"
                    }]
                  }
                }
              }

              状态码：400
              BadRequest
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user request is illegal."
              }

              状态码：401
              Unauthorized
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "User authentication failed."
              }

              状态码：403

<!-- PDF page 1270 -->

Forbidden
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

              状态码：404
              Not Found
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The User Request API does not exist."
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

              public class ListApproversSolution {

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
                      ListApproversRequest request = new ListApproversRequest();
                      try {
                         ListApproversResponse response = client.listApprovers(request);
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

<!-- PDF page 1271 -->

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
                     request = ListApproversRequest()
                     response = client.list_approvers(request)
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

<!-- PDF page 1272 -->

client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ListApproversRequest{}
                  response, err := client.ListApprovers(request)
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

                  200            Success，返回data数据是ApproverVO列表和数目。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden

                  404            Not Found
