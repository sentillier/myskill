---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "关系建模接口"
operation_id: "UpdateWorkspace"
method: "PUT"
path: "/v2/{project_id}/design/workspaces"
risk_level: "write"
deprecated: false
source_pages: [2719, 2720, 2721, 2722, 2723, 2724, 2725, 2726, 2727, 2728]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.22.11 更新模型工作区 - UpdateWorkspace

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2719 -->

## 功能介绍
              更新模型工作区。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/design/workspaces

<!-- PDF page 2720 -->

**表 8-1562 路径参数**
               参数             是否必选       参数类型      描述

               project_id     是          String    项目ID，获取方法请参见项目ID
                                                   和账号ID。

## 请求参数

**表 8-1563 请求 Header 参数**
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

               Content-Type   否          String    默认值：application/
                                                   json;charset=UTF-8
                                                   可选，有Body体的情况下必
                                                   选，没有Body体则无需填写和
                                                   校验。

**表 8-1564 请求 Body 参数**
               参数             是否必选       参数类型      描述

               id             否          String    编号，ID字符串。

               name           是          String    工作区名字。

               description    否          String    描述。

               is_physical    否          Boolean   是否为物理表。

               frequent       否          Boolean   是否为常用。

               top            否          Boolean   分层治理。

<!-- PDF page 2721 -->

参数               是否必选              参数类型            描述

               level            否                 String          数据治理分层。
                                                                  枚举值：
                                                                  ● SDI: 贴源数据层
                                                                  ● DWI: 数据整合层
                                                                  ● DWR: 数据报告层
                                                                  ● DM: 数据集市层

               dw_type          否                 String          数据连接类型，对应表所在的数
                                                                  仓类型，取值可以为DWS、
                                                                  MRS_HIVE、POSTGRESQL、
                                                                  MRS_SPARK、CLICKHOUSE、
                                                                  MYSQL、ORACLE和DORIS等。

               create_by        否                 String          创建人。

               update_by        否                 String          更新人。

               type             是                 String          工作区类型枚举。
                                                                  枚举值：
                                                                  ● THIRD_NF: 关系建模
                                                                  ● DIMENSION: 维度建模

               biz_catalog_id   否                 String          关联的业务分层的ID列表
               s                                                  {"l1Ids":[],"l2Ids":[],"l3Ids":
                                                                  []}。

               databases        否                 Array of        数据库名称数组。
                                                  strings

               table_model_     否                 String          模型校验前缀，长度不超过
               prefix                                             100，数字字母下划线组成，字
                                                                  母开头

## 响应参数
              状态码：200

**表 8-1565 响应 Body 参数**
               参数                   参数类型                     描述

               data                 data object              data，统一的返回结果的最外层数据结
                                                             构。

<!-- PDF page 2722 -->

**表 8-1566 data**
               参数              参数类型          描述

               value           WorkspaceVO   value，统一的返回结果的外层数据结
                               object        构。

**表 8-1567 WorkspaceVO**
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

<!-- PDF page 2723 -->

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

**表 8-1568 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：401

**表 8-1569 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：403

**表 8-1570 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

<!-- PDF page 2724 -->

参数                           参数类型                      描述

                  data                         Object                    返回的数据信息。

## 请求示例
              更新模型工作区。
              PUT https://{endpoint}/v2/{project_id}/design/workspaces

              {
                  "id" : "1231989920109842432",
                  "name" : "test_update_model",
                  "table_model_prefix" : "",
                  "description" : "this is a demo.",
                  "type" : "THIRD_NF",
                  "frequent" : false,
                  "is_physical" : "true",
                  "dw_type" : "DWS"
              }

## 响应示例
              状态码：200
              Success，返回data数据是WorkspaceVO。
              {
                  "data" : {
                    "value" : {
                      "id" : "1231989920109842432",
                      "name" : "test_update_model",
                      "description" : "this is a demo.",
                      "is_physical" : true,
                      "frequent" : false,
                      "top" : true,
                      "level" : null,
                      "dw_type" : "DWS",
                      "create_time" : "2024-04-22T15:28:06+08:00",
                      "update_time" : "2024-04-22T15:31:31.913+08:00",
                      "create_by" : "test_user",
                      "update_by" : "test_user",
                      "type" : "THIRD_NF",
                      "biz_catalog_ids" : null,
                      "databases" : null,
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

<!-- PDF page 2725 -->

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
              更新模型工作区。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class UpdateWorkspaceSolution {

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
                      UpdateWorkspaceRequest request = new UpdateWorkspaceRequest();
                      WorkspaceVO body = new WorkspaceVO();
                      body.withTableModelPrefix("");
                      body.withType(WorkspaceVO.TypeEnum.fromValue("THIRD_NF"));
                      body.withDwType("DWS");
                      body.withFrequent(false);
                      body.withIsPhysical(true);
                      body.withDescription("this is a demo.");
                      body.withName("test_update_model");
                      body.withId("1231989920109842432");
                      request.withBody(body);
                      try {
                         UpdateWorkspaceResponse response = client.updateWorkspace(request);
                         System.out.println(response.toString());

<!-- PDF page 2726 -->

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
              更新模型工作区。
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
                     request = UpdateWorkspaceRequest()
                     request.body = WorkspaceVO(
                        table_model_prefix="",
                        type="THIRD_NF",
                        dw_type="DWS",
                        frequent=False,
                        is_physical=True,
                        description="this is a demo.",
                        name="test_update_model",
                        id="1231989920109842432"
                     )
                     response = client.update_workspace(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              更新模型工作区。
              package main

<!-- PDF page 2727 -->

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

                  request := &model.UpdateWorkspaceRequest{}
                  tableModelPrefixWorkspaceVo:= ""
                  dwTypeWorkspaceVo:= "DWS"
                  frequentWorkspaceVo:= false
                  isPhysicalWorkspaceVo:= true
                  descriptionWorkspaceVo:= "this is a demo."
                  idWorkspaceVo:= "1231989920109842432"
                  request.Body = &model.WorkspaceVo{
                      TableModelPrefix: &tableModelPrefixWorkspaceVo,
                      Type: model.GetWorkspaceVoTypeEnum().THIRD_NF,
                      DwType: &dwTypeWorkspaceVo,
                      Frequent: &frequentWorkspaceVo,
                      IsPhysical: &isPhysicalWorkspaceVo,
                      Description: &descriptionWorkspaceVo,
                      Name: "test_update_model",
                      Id: &idWorkspaceVo,
                  }
                  response, err := client.UpdateWorkspace(request)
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

                  200            Success，返回data数据是WorkspaceVO。

<!-- PDF page 2728 -->

状态码          描述

               400          BadRequest

               401          Unauthorized

               403          Forbidden
