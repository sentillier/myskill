---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "目录管理"
operation_id: "UpdateDirectory"
method: "PUT"
path: "/v2/{project_id}/design/directorys"
risk_level: "write"
deprecated: false
source_pages: [1472, 1473, 1474, 1475, 1476, 1477, 1478, 1479]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.11.3 修改目录 - UpdateDirectory

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1472 -->

## 功能介绍
              修改目录（数据标准、码表）。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/design/directorys

**表 8-627 路径参数**
               参数              是否必选             参数类型     描述

               project_id      是                String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

<!-- PDF page 1473 -->

## 请求参数

**表 8-628 请求 Header 参数**

               参数             是否必选       参数类型     描述

               X-Auth-Token   是          String   IAM Token，通过调用IAM服务
                                                  获取用户Token接口获取（响应
                                                  消息头中X-Subject-Token的
                                                  值）
                                                  使用Token认证时必选。

               workspace      是          String   工作空间ID，获取方法请参见实
                                                  例ID和工作空间ID。

               X-Project-Id   否          String   项目ID，获取方法请参见项目ID
                                                  和账号ID。
                                                  多project场景采用AK/SK认证的
                                                  接口请求，则该字段必选。

               Content-Type   否          String   默认值：application/
                                                  json;charset=UTF-8
                                                  可选，有Body体的情况下必
                                                  选，没有Body体则无需填写和
                                                  校验。

**表 8-629 请求 Body 参数**

               参数             是否必选       参数类型     描述

               name           是          String   目录名称。

               name_en        否          String   目录英文名称。

               description    否          String   描述。

               type           是          String   目录类型。
                                                  枚举值：
                                                  ● STANDARD_ELEMENT: 数据
                                                    标准
                                                  ● CODE: 码表

               id             否          String   ID，创建时可不传，更新时必
                                                  填。ID字符串。

               parent_id      是          String   父目录ID，首层传null。ID字符
                                                  串。

               prev_id        是          String   上个节点ID，首节点传null。ID
                                                  字符串。

               ref_id         否          String   关联的主题ID，ID字符串。

<!-- PDF page 1474 -->

参数            是否必选                 参数类型          描述

               children      否                    Array of      子目录。
                                                  DirectoryVO
                                                  objects

## 响应参数
              状态码：200

**表 8-630 响应 Body 参数**

               参数                   参数类型                 描述

               data                 data object          data，统一的返回结果的最外层数据结
                                                         构。

**表 8-631 data**

               参数                   参数类型                 描述

               value                DirectoryVO          value，统一的返回结果的外层数据结
                                    object               构。

**表 8-632 DirectoryVO**

               参数                   参数类型                 描述

               name                 String               目录名称。

               name_en              String               目录英文名称。

               description          String               描述。

               type                 String               目录类型。
                                                         枚举值：
                                                         ● STANDARD_ELEMENT: 数据标准
                                                         ● CODE: 码表

               id                   String               ID，创建时可不传，更新时必填。ID字
                                                         符串。

               parent_id            String               父目录ID，首层传null。ID字符串。

               prev_id              String               上个节点ID，首节点传null。ID字符串。

               root_id              String               根节点ID，根节点此ID为自身ID，只
                                                         读。ID字符串。

<!-- PDF page 1475 -->

参数               参数类型          描述

               qualified_name   String        目录的资产名称，只读。

               from_public      Boolean       是否来自公共层，只读。

               create_time      String        创建时间，只读，格式遵循RFC3339，
                                              精确到秒，UTC时区，即yyyy-mm-
                                              ddTHH:MM:SSZ，如
                                              1970-01-01T00:00:00Z。

               update_time      String        更新时间，只读，格式遵循RFC3339，
                                              精确到秒，UTC时区，即yyyy-mm-
                                              ddTHH:MM:SSZ，如
                                              1970-01-01T00:00:00Z。

               create_by        String        创建人，只读。

               update_by        String        更新人，只读。

               ref_id           String        关联的主题ID，ID字符串。

               children         Array of      子目录。
                                DirectoryVO
                                objects

              状态码：400

**表 8-633 响应 Body 参数**
               参数               参数类型          描述

               error_code       String        错误码，如DS.6000，请求处理失败。

               error_msg        String        错误信息。

               data             Object        返回的数据信息。

              状态码：401

**表 8-634 响应 Body 参数**
               参数               参数类型          描述

               error_code       String        错误码，如DS.6000，请求处理失败。

               error_msg        String        错误信息。

               data             Object        返回的数据信息。

              状态码：403

<!-- PDF page 1476 -->

**表 8-635 响应 Body 参数**
                  参数                          参数类型                  描述

                  error_code                  String                错误码，如DS.6000，请求处理失败。

                  error_msg                   String                错误信息。

                  data                        Object                返回的数据信息。

## 请求示例
              根据请求参数，修改目录。
              PUT https://{endpoint}/v2/{project_id}/design/directorys?type=STANDARD_ELEMENT

              {
                  "name" : "线上支付",
                  "parent_id" : "1169318103583268864",
                  "prev_id" : 1169318103583268864,
                  "type" : "STANDARD_ELEMENT",
                  "id" : "1231215227505364992"
              }

## 响应示例
              状态码：200
              Success，返回数据是DirectoryVO。
              {
                  "data" : {
                    "value" : {
                      "name" : "线上支付",
                      "description" : null,
                      "type" : "STANDARD_ELEMENT",
                      "id" : "1231215227505364992",
                      "parent_id" : "1169318103583268864",
                      "prev_id" : null,
                      "root_id" : "1169318103583268864",
                      "qualified_name" : null,
                      "create_time" : null,
                      "update_time" : null,
                      "from_public" : null,
                      "create_by" : null,
                      "update_by" : "0833a573fe80d5401f6dc010a775569a",
                      "ref_id" : null,
                      "children" : null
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

<!-- PDF page 1477 -->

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
              根据请求参数，修改目录。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class UpdateDirectorySolution {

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
                      UpdateDirectoryRequest request = new UpdateDirectoryRequest();
                      DirectoryVO body = new DirectoryVO();
                      body.withPrevId("1169318103583268864");
                      body.withParentId("1169318103583268864");
                      body.withId("1231215227505364992");
                      body.withType(DirectoryVO.TypeEnum.fromValue("STANDARD_ELEMENT"));
                      body.withName("线上支付");
                      request.withBody(body);
                      try {
                         UpdateDirectoryResponse response = client.updateDirectory(request);
                         System.out.println(response.toString());
                      } catch (ConnectionException e) {

<!-- PDF page 1478 -->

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
              根据请求参数，修改目录。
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
                     request = UpdateDirectoryRequest()
                     request.body = DirectoryVO(
                        prev_id="1169318103583268864",
                        parent_id="1169318103583268864",
                        id="1231215227505364992",
                        type="STANDARD_ELEMENT",
                        name="线上支付"
                     )
                     response = client.update_directory(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              根据请求参数，修改目录。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"

<!-- PDF page 1479 -->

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

                  request := &model.UpdateDirectoryRequest{}
                  idDirectoryVo:= "1231215227505364992"
                  request.Body = &model.DirectoryVo{
                      PrevId: "1169318103583268864",
                      ParentId: "1169318103583268864",
                      Id: &idDirectoryVo,
                      Type: model.GetDirectoryVoTypeEnum().STANDARD_ELEMENT,
                      Name: "线上支付",
                  }
                  response, err := client.UpdateDirectory(request)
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

                  200            Success，返回数据是DirectoryVO。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
