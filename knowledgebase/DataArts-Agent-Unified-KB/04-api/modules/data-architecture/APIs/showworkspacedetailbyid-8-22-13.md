---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "关系建模接口"
operation_id: "ShowWorkspaceDetailById"
method: "GET"
path: "/v2/{project_id}/design/workspaces/{model_id}"
risk_level: "read"
deprecated: false
source_pages: [2733, 2734, 2735, 2736, 2737, 2738, 2739, 2740]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.22.13 查询模型详情 - ShowWorkspaceDetailById

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2733 -->

## 功能介绍
              查询物理模型或逻辑模型的工作区空间详情。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/workspaces/{model_id}

<!-- PDF page 2734 -->

**表 8-1579 路径参数**

               参数             是否必选              参数类型          描述

               project_id     是                 String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

               model_id       是                 String        所属关系建模的模型ID，ID字符
                                                              串。model_id可从接口获取模
                                                              型中获取。

## 请求参数

**表 8-1580 请求 Header 参数**

               参数             是否必选              参数类型          描述

               X-Auth-Token   是                 String        IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）
                                                              使用Token认证时必选。

               workspace      是                 String        工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Project-Id   否                 String        项目ID，获取方法请参见项目ID
                                                              和账号ID。
                                                              多project场景采用AK/SK认证的
                                                              接口请求，则该字段必选。

               Content-Type   否                 String        默认值：application/
                                                              json;charset=UTF-8
                                                              可选，有Body体的情况下必
                                                              选，没有Body体则无需填写和
                                                              校验。

## 响应参数
              状态码：200

**表 8-1581 响应 Body 参数**

               参数                 参数类型                   描述

               data               data object            data，统一的返回结果的最外层数据结
                                                         构。

<!-- PDF page 2735 -->

**表 8-1582 data**
               参数              参数类型          描述

               value           WorkspaceVO   value，统一的返回结果的外层数据结
                               object        构。

**表 8-1583 WorkspaceVO**
               参数              参数类型          描述

               id              String        编号，ID字符串。

               name            String        工作区名字。

               description     String        描述。

               is_physical     Boolean       是否为物理表。

               frequent        Boolean       是否为常用。

               top             Boolean       分层治理。

               level           String        数据治理分层。
                                             枚举值：
                                             ● SDI: 贴源数据层
                                             ● DWI: 数据整合层
                                             ● DWR: 数据报告层
                                             ● DM: 数据集市层

               dw_type         String        数据连接类型，对应表所在的数仓类
                                             型，取值可以为DWS、MRS_HIVE、
                                             POSTGRESQL、MRS_SPARK、
                                             CLICKHOUSE、MYSQL、ORACLE和
                                             DORIS等。

               create_time     String        创建时间，只读，格式遵循RFC3339，
                                             精确到秒，UTC时区，即yyyy-mm-
                                             ddTHH:MM:SSZ，如
                                             1970-01-01T00:00:00Z。

               update_time     String        更新时间，只读，格式遵循RFC3339，
                                             精确到秒，UTC时区，即yyyy-mm-
                                             ddTHH:MM:SSZ，如
                                             1970-01-01T00:00:00Z。

               create_by       String        创建人。

               update_by       String        更新人。

<!-- PDF page 2736 -->

参数                  参数类型               描述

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

**表 8-1584 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：401

**表 8-1585 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：403

**表 8-1586 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

<!-- PDF page 2737 -->

参数                          参数类型                   描述

                  data                        Object                 返回的数据信息。

## 请求示例
              查询物理模型或逻辑模型的工作区空间详情。
              GET https://{endpoint}/v2/{project_id}/design/workspaces/1208730797675311104

## 响应示例
              状态码：200
              Success，返回data数据是WorkspaceVO详情。
              {
                  "data" : {
                    "value" : {
                      "id" : "1208730797675311104",
                      "name" : "xingneng2",
                      "description" : "",
                      "is_physical" : true,
                      "frequent" : false,
                      "top" : false,
                      "level" : null,
                      "dw_type" : "MRS_HIVE",
                      "create_time" : "2024-02-18T11:04:39+08:00",
                      "update_time" : "2024-02-18T11:04:39+08:00",
                      "create_by" : "test_user",
                      "update_by" : "test_user",
                      "type" : "THIRD_NF",
                      "biz_catalog_ids" : null,
                      "databases" : [ "bigdatatest" ],
                      "table_model_prefix" : ""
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

<!-- PDF page 2738 -->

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

              public class ShowWorkspaceDetailByIdSolution {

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
                       ShowWorkspaceDetailByIdRequest request = new ShowWorkspaceDetailByIdRequest();
                       request.withModelId("{model_id}");
                       try {
                          ShowWorkspaceDetailByIdResponse response = client.showWorkspaceDetailById(request);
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

<!-- PDF page 2739 -->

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
                   request = ShowWorkspaceDetailByIdRequest()
                   request.model_id = "{model_id}"
                   response = client.show_workspace_detail_by_id(request)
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

                request := &model.ShowWorkspaceDetailByIdRequest{}
                request.ModelId = "{model_id}"
                response, err := client.ShowWorkspaceDetailById(request)

<!-- PDF page 2740 -->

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

                  200            Success，返回data数据是WorkspaceVO详情。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
