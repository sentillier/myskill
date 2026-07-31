---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "流程架构接口"
operation_id: "SearchCatalogs"
method: "GET"
path: "/v2/{project_id}/design/biz/catalogs"
risk_level: "read"
deprecated: false
source_pages: [1107, 1108, 1109, 1110, 1111, 1112, 1113, 1114, 1115]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.6.2 查询流程架构列表 - SearchCatalogs

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1107 -->

## 功能介绍
              查询流程架构列表。

<!-- PDF page 1108 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/biz/catalogs

**表 8-260 路径参数**

               参数              是否必选             参数类型     描述

               project_id      是                String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

**表 8-261 Query 参数**

               参数              是否必选             参数类型     描述

               name            否                String   按名称或编码模糊查询。

               parent_id       否                String   父目录ID，根节点没有此ID，空
                                                         值为所有，-1为根节点下节点。
                                                         ID字符串。

               create_by       否                String   按创建者查询。

               owner           否                String   按负责人查询。

               begin_time      否                String   时间过滤左边界，与end_time
                                                         一起使用，只支持时间范围过
                                                         滤，单边过滤无效。格式遵循
                                                         RFC3339，精确到秒，UTC时
                                                         区，即yyyy-mm-
                                                         ddTHH:MM:SSZ，如
                                                         1970-01-01T00:00:00Z。

               end_time        否                String   时间过滤右边界，与begin_time
                                                         一起使用只支持时间范围过滤，
                                                         单边过滤无效。格式遵循
                                                         RFC3339，精确到秒，UTC时
                                                         区，即yyyy-mm-
                                                         ddTHH:MM:SSZ，如
                                                         1970-01-01T00:00:00Z。

<!-- PDF page 1109 -->

参数             是否必选              参数类型           描述

               limit          否                 Integer        每页查询条数，即查询Y条数
                                                               据。默认值50，取值范围
                                                               [1,100]。

               offset         否                 Integer        查询起始坐标，即跳过X条数
                                                               据，仅支持0或limit的整数倍，
                                                               不满足则向下取整，默认值0。

## 请求参数

**表 8-262 请求 Header 参数**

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

**表 8-263 响应 Body 参数**

               参数                 参数类型                    描述

               data               data object             data，统一的返回结果的最外层数据结
                                                          构。

<!-- PDF page 1110 -->

**表 8-264 data**
               参数               参数类型           描述

               value            value object   value，统一的返回结果的外层数据结
                                               构。

**表 8-265 value**
               参数               参数类型           描述

               total            Integer        总量。

               records          Array of       流程架构详情。
                                BizCatalogVO
                                objects

**表 8-266 BizCatalogVO**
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

<!-- PDF page 1111 -->

参数              参数类型           描述

               update_time     String         更新时间，只读，格式遵循RFC3339，
                                              精确到秒，UTC时区，即yyyy-mm-
                                              ddTHH:MM:SSZ，如
                                              1970-01-01T00:00:00Z。

               bizmetric_num   Integer        拥有业务指标数量，前端不传。

               children_num    Integer        拥有子流程的数量，不包括子流程的子
                                              流程。

               children        Array of       下层子目录，只读。
                               BizCatalogVO
                               objects

              状态码：400

**表 8-267 响应 Body 参数**

               参数              参数类型           描述

               error_code      String         错误码，如DS.6000，请求处理失败。

               error_msg       String         错误信息。

               data            Object         返回的数据信息。

              状态码：401

**表 8-268 响应 Body 参数**

               参数              参数类型           描述

               error_code      String         错误码，如DS.6000，请求处理失败。

               error_msg       String         错误信息。

               data            Object         返回的数据信息。

              状态码：403

**表 8-269 响应 Body 参数**

               参数              参数类型           描述

               error_code      String         错误码，如DS.6000，请求处理失败。

               error_msg       String         错误信息。

<!-- PDF page 1112 -->

参数                          参数类型                   描述

                  data                        Object                 返回的数据信息。

              状态码：404

**表 8-270 响应 Body 参数**
                  参数                          参数类型                   描述

                  error_code                  String                 错误码，如DS.6000，请求处理失败。

                  error_msg                   String                 错误信息。

                  data                        Object                 返回的数据信息。

## 请求示例
              查询流程设计中流程列表。
              POST https://{endpoint}/v2/{project_id}/design/biz/catalogs

## 响应示例
              状态码：200
              Success，返回data数据是BizCatalogVO数组，以及总数。
              {
                  "data" : {
                    "value" : {
                      "total" : 1,
                      "records" : [ {
                        "name" : "test_czh_l2_01",
                        "description" : "aaa",
                        "guid" : "a43bf2af-0449-4748-bdc0-f500e1d82921",
                        "owner" : "{\"owners\":[\"test_user\"]}",
                        "parent_id" : "1193123592125169667",
                        "prev_id" : null,
                        "next_id" : null,
                        "id" : "1193132546607693824",
                        "qualified_id" : "1193123592125169667.1193132546607693824",
                        "create_by" : "test_user",
                        "update_by" : "test_user",
                        "create_time" : "2024-01-06T10:02:46+08:00",
                        "update_time" : "2024-01-06T10:02:46+08:00",
                        "bizmetric_num" : null,
                        "children_num" : null,
                        "children" : null
                      }]
                    }
                  }
              }

              状态码：400
              BadRequest
              {
                  "error_code" : "DS.60xx",

<!-- PDF page 1113 -->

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

              public class SearchCatalogsSolution {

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

<!-- PDF page 1114 -->

.build();
                      SearchCatalogsRequest request = new SearchCatalogsRequest();
                      try {
                         SearchCatalogsResponse response = client.searchCatalogs(request);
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
                     request = SearchCatalogsRequest()
                     response = client.search_catalogs(request)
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

<!-- PDF page 1115 -->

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

                  request := &model.SearchCatalogsRequest{}
                  response, err := client.SearchCatalogs(request)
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

                  200            Success，返回data数据是BizCatalogVO数组，以及总数。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden

                  404            Not Found
