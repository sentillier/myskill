---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "关系建模接口"
operation_id: "ListWorkspaces"
method: "GET"
path: "/v2/{project_id}/design/workspaces"
risk_level: "read"
deprecated: false
source_pages: [2703, 2704, 2705, 2706, 2707, 2708, 2709, 2710]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.22.9 获取模型 - ListWorkspaces

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2703 -->

## 功能介绍
              获取当前空间下的全部模型信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/workspaces

<!-- PDF page 2704 -->

**表 8-1543 路径参数**

               参数             是否必选       参数类型      描述

               project_id     是          String    项目ID，获取方法请参见项目ID
                                                   和账号ID。

**表 8-1544 Query 参数**

               参数             是否必选       参数类型      描述

               workspace_ty   否          String    模型工作区类型枚举。
               pe                                  枚举值：
                                                   ● THIRD_NF: 关系建模
                                                   ● DIMENSION: 维度建模

               limit          否          Integer   每页查询条数，即查询Y条数
                                                   据。默认值50，取值范围
                                                   [1,100]。

               offset         否          Integer   查询起始坐标，即跳过X条数
                                                   据，仅支持0或limit的整数倍，
                                                   不满足则向下取整，默认值0。

               dw_type        否          String    数据连接类型，对应表所在的数
                                                   仓类型，取值可以为DWS、
                                                   MRS_HIVE、POSTGRESQL、
                                                   MRS_SPARK、CLICKHOUSE、
                                                   MYSQL、ORACLE和DORIS等。

## 请求参数

**表 8-1545 请求 Header 参数**

               参数             是否必选       参数类型      描述

               X-Auth-Token   是          String    IAM Token，通过调用IAM服务
                                                   获取用户Token接口获取（响应
                                                   消息头中X-Subject-Token的
                                                   值）
                                                   使用Token认证时必选。

               workspace      是          String    工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

               X-Project-Id   否          String    项目ID，获取方法请参见项目ID
                                                   和账号ID。
                                                   多project场景采用AK/SK认证的
                                                   接口请求，则该字段必选。

<!-- PDF page 2705 -->

参数              是否必选              参数类型           描述

               Content-Type    否                 String         默认值：application/
                                                                json;charset=UTF-8
                                                                可选，有Body体的情况下必
                                                                选，没有Body体则无需填写和
                                                                校验。

## 响应参数
              状态码：200

**表 8-1546 响应 Body 参数**

               参数                  参数类型                   描述

               data                data object            data，统一的返回结果的最外层数据结
                                                          构。

**表 8-1547 data**

               参数                  参数类型                   描述

               value               value object           value，统一的返回结果的外层数据结
                                                          构。

**表 8-1548 value**

               参数                  参数类型                   描述

               total               Integer                总量。

               records             Array of               WorkspaceVO信息。
                                   WorkspaceVO
                                   objects

**表 8-1549 WorkspaceVO**

               参数                  参数类型                   描述

               id                  String                 编号，ID字符串。

               name                String                 工作区名字。

               description         String                 描述。

               is_physical         Boolean                是否为物理表。

<!-- PDF page 2706 -->

参数                  参数类型               描述

               frequent            Boolean            是否为常用。

               top                 Boolean            分层治理。

               level               String             数据治理分层。
                                                      枚举值：
                                                      ● SDI: 贴源数据层
                                                      ● DWI: 数据整合层
                                                      ● DWR: 数据报告层
                                                      ● DM: 数据集市层

               dw_type             String             数据连接类型，对应表所在的数仓类
                                                      型，取值可以为DWS、MRS_HIVE、
                                                      POSTGRESQL、MRS_SPARK、
                                                      CLICKHOUSE、MYSQL、ORACLE和
                                                      DORIS等。

               create_time         String             创建时间，只读，格式遵循RFC3339，
                                                      精确到秒，UTC时区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               update_time         String             更新时间，只读，格式遵循RFC3339，
                                                      精确到秒，UTC时区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               create_by           String             创建人。

               update_by           String             更新人。

               type                String             工作区类型枚举。
                                                      枚举值：
                                                      ● THIRD_NF: 关系建模
                                                      ● DIMENSION: 维度建模

               biz_catalog_ids     String             关联的业务分层的ID列表 {"l1Ids":
                                                      [],"l2Ids":[],"l3Ids":[]}。

               databases           Array of strings   数据库名称数组。

               table_model_prefi   String             模型校验前缀，长度不超过100，数字字
               x                                      母下划线组成，字母开头

              状态码：400

<!-- PDF page 2707 -->

**表 8-1550 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

              状态码：401

**表 8-1551 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

              状态码：403

**表 8-1552 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

## 请求示例
              获取当前空间下的全部模型信息。
              GET https://{endpoint}/v2/{project_id}/design/workspaces

## 响应示例
              状态码：200
              Success，返回data数据是WorkspaceVO数组，以及总数。
              {
                  "data" : {
                   "value" : {
                    "records" : [ {
                      "id" : "1014218815216717824",
                      "name" : "test",
                      "description" : "abc",

<!-- PDF page 2708 -->

"is_physical" : true,
                           "frequent" : false,
                           "top" : true,
                           "level" : "SDI",
                           "dw_type" : "DWS",
                           "create_time" : "2022-08-30T17:03:28.822+08:00",
                           "update_time" : "2022-08-30T17:03:28.822+08:00",
                           "create_by" : "abc",
                           "update_by" : "abc",
                           "type" : "THIRD_NF",
                           "biz_catalog_ids" : null,
                           "databases" : null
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
              Forbidden
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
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

              public class ListWorkspacesSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.

<!-- PDF page 2709 -->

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
                      ListWorkspacesRequest request = new ListWorkspacesRequest();
                      try {
                         ListWorkspacesResponse response = client.listWorkspaces(request);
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
                     request = ListWorkspacesRequest()
                     response = client.list_workspaces(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 2710 -->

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

                  request := &model.ListWorkspacesRequest{}
                  response, err := client.ListWorkspaces(request)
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

                  200            Success，返回data数据是WorkspaceVO数组，以及总数。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
