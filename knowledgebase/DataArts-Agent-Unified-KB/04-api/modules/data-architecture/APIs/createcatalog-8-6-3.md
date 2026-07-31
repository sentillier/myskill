---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "流程架构接口"
operation_id: "CreateCatalog"
method: "POST"
path: "/v2/{project_id}/design/biz/catalogs"
risk_level: "write"
deprecated: false
source_pages: [1115, 1116, 1117, 1118, 1119, 1120, 1121, 1122, 1123]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.6.3 创建流程架构 - CreateCatalog

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1115 -->

## 功能介绍
              创建流程架构。

## 调用方法
              请参见如何调用API。

<!-- PDF page 1116 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/biz/catalogs

**表 8-271 路径参数**
               参数              是否必选            参数类型       描述

               project_id      是               String     项目ID，获取方法请参见项目ID
                                                          和账号ID。

## 请求参数

**表 8-272 请求 Header 参数**
               参数              是否必选            参数类型       描述

               X-Auth-Token    是               String     IAM Token，通过调用IAM服务
                                                          获取用户Token接口获取（响应
                                                          消息头中X-Subject-Token的
                                                          值）
                                                          使用Token认证时必选。

               workspace       是               String     工作空间ID，获取方法请参见实
                                                          例ID和工作空间ID。

               X-Project-Id    否               String     项目ID，获取方法请参见项目ID
                                                          和账号ID。
                                                          多project场景采用AK/SK认证的
                                                          接口请求，则该字段必选。

               Content-Type    否               String     默认值：application/
                                                          json;charset=UTF-8
                                                          可选，有Body体的情况下必
                                                          选，没有Body体则无需填写和
                                                          校验。

<!-- PDF page 1117 -->

**表 8-273 请求 Body 参数**
               参数             是否必选              参数类型           描述

               name           是                 String         流程名称。

               name_en        否                 String         流程英文名称。

               description    否                 String         描述。

               guid           否                 String         对应资产中ID。

               owner          是                 String         责任人。

               parent_id      否                 String         父目录ID，没有则为根目录。ID
                                                               字符串。

               prev_id        否                 String         上个节点ID，没有则为首节点。
                                                               ID字符串。

               next_id        否                 String         下个节点ID，没有则为尾节点。
                                                               ID字符串。

               id             是                 String         创建时传空，更新时必填。ID字
                                                               符串。

               qualified_id   否                 String         认证ID，自动生成。

               create_by      否                 String         创建人。

               update_by      否                 String         更新人。

               bizmetric_nu   否                 Integer        拥有业务指标数量，前端不传。
               m

               children_num   否                 Integer        拥有子流程的数量，不包括子流
                                                               程的子流程。

## 响应参数
              状态码：200

**表 8-274 响应 Body 参数**
               参数                 参数类型                    描述

               data               data object             data，统一的返回结果的最外层数据结
                                                          构。

<!-- PDF page 1118 -->

**表 8-275 data**
               参数               参数类型           描述

               value            BizCatalogVO   流程架构目录。
                                object

**表 8-276 BizCatalogVO**
               参数               参数类型           描述

               name             String         流程名称。

               name_en          String         流程英文名称。

               description      String         描述。

               guid             String         对应资产中ID。

               owner            String         责任人。

               parent_id        String         父目录ID，没有则为根目录。ID字符
                                               串。

               prev_id          String         上个节点ID，没有则为首节点。ID字符
                                               串。

               next_id          String         下个节点ID，没有则为尾节点。ID字符
                                               串。

               id               String         创建时传空，更新时必填。ID字符串。

               qualified_id     String         认证ID，自动生成。

               create_by        String         创建人。

               update_by        String         更新人。

               create_time      String         创建时间，只读，格式遵循RFC3339，
                                               精确到秒，UTC时区，即yyyy-mm-
                                               ddTHH:MM:SSZ，如
                                               1970-01-01T00:00:00Z。

               update_time      String         更新时间，只读，格式遵循RFC3339，
                                               精确到秒，UTC时区，即yyyy-mm-
                                               ddTHH:MM:SSZ，如
                                               1970-01-01T00:00:00Z。

               bizmetric_num    Integer        拥有业务指标数量，前端不传。

               children_num     Integer        拥有子流程的数量，不包括子流程的子
                                               流程。

               children         Array of       下层子目录，只读。
                                BizCatalogVO
                                objects

<!-- PDF page 1119 -->

状态码：400

**表 8-277 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：401

**表 8-278 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：403

**表 8-279 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：404

**表 8-280 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

<!-- PDF page 1120 -->

## 请求示例
              根据传入参数，创建流程架构。
              POST https://{endpoint}/v2/{project_id}/design/biz/catalogs

              {
                  "id" : "0",
                  "name" : "test_create_biz_catalog",
                  "parent_id" : null,
                  "prev_id" : "1200475693864079360",
                  "owner" : "{\"owners\":[\"test_user\"]}",
                  "description" : "this is a demo."
              }

## 响应示例
              状态码：200
              Success，返回数据是BizCatalogVO。
              {
                  "data" : {
                    "value" : {
                      "name" : "test_create_biz_catalog",
                      "description" : "this is a demo.",
                      "guid" : null,
                      "owner" : "{\"owners\":[\"test_user\"]}",
                      "parent_id" : null,
                      "prev_id" : "1200475693864079360",
                      "next_id" : null,
                      "id" : "1230473571248308224",
                      "qualified_id" : "1230473571248308224",
                      "create_by" : "test_user",
                      "update_by" : "test_user",
                      "create_time" : "2024-04-18T11:02:40.577+08:00",
                      "update_time" : "2024-04-18T11:02:40.577+08:00",
                      "bizmetric_num" : null,
                      "children_num" : null,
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
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "User authentication failed."
              }

              状态码：403
              Forbidden
              {
                  "error_code" : "DS.60xx",

<!-- PDF page 1121 -->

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
              根据传入参数，创建流程架构。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class CreateCatalogSolution {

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
                      CreateCatalogRequest request = new CreateCatalogRequest();
                      BizCatalogVO body = new BizCatalogVO();
                      body.withId("0");
                      body.withPrevId("1200475693864079360");
                      body.withOwner("{"owners":["test_user"]}");
                      body.withDescription("this is a demo.");
                      body.withName("test_create_biz_catalog");
                      request.withBody(body);
                      try {
                         CreateCatalogResponse response = client.createCatalog(request);
                         System.out.println(response.toString());
                      } catch (ConnectionException e) {
                         e.printStackTrace();
                      } catch (RequestTimeoutException e) {

<!-- PDF page 1122 -->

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
              根据传入参数，创建流程架构。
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
                     request = CreateCatalogRequest()
                     request.body = BizCatalogVO(
                        id="0",
                        prev_id="1200475693864079360",
                        owner="{"owners":["test_user"]}",
                        description="this is a demo.",
                        name="test_create_biz_catalog"
                     )
                     response = client.create_catalog(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              根据传入参数，创建流程架构。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"

<!-- PDF page 1123 -->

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

                  request := &model.CreateCatalogRequest{}
                  prevIdBizCatalogVo:= "1200475693864079360"
                  descriptionBizCatalogVo:= "this is a demo."
                  request.Body = &model.BizCatalogVo{
                      Id: "0",
                      PrevId: &prevIdBizCatalogVo,
                      Owner: "{"owners":["test_user"]}",
                      Description: &descriptionBizCatalogVo,
                      Name: "test_create_biz_catalog",
                  }
                  response, err := client.CreateCatalog(request)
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

                  200            Success，返回数据是BizCatalogVO。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden

                  404            Not Found
