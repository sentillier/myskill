---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "服务目录管理接口"
operation_id: "ListApiCatalogList"
method: "GET"
path: "/v1/{project_id}/service/servicecatalogs/{catalog_id}/apis"
risk_level: "read"
deprecated: false
source_pages: [3534, 3535, 3536, 3537, 3538, 3539, 3540, 3541]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.5.2 获取当前目录下的API列表 - ListApiCatalogList

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3534 -->

## 功能介绍
              获取当前目录下的API列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/servicecatalogs/{catalog_id}/apis

**表 11-162 路径参数**

                  参数              是否必选          参数类型             描述

                  project_id      是             String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

                  catalog_id      是             String           目录ID编号。

<!-- PDF page 3535 -->

**表 11-163 Query 参数**

               参数             是否必选          参数类型           描述

               offset         否             Integer        查询起始坐标, 即跳过前X条数
                                                           据。

               limit          否             Integer        查询条数限制。

## 请求参数

**表 11-164 请求 Header 参数**

               参数             是否必选          参数类型           描述

               X-Auth-Token   是             String         用户Token，使用Token认证时
                                                           必选。通过调用IAM服务的“获
                                                           取用户Token”接口获取响应消
                                                           息头中X-Subject-Token的值。

               workspace      是             String         工作空间ID，获取方法请参见实
                                                           例ID和工作空间ID。

               Dlm-Type       否             String         数据服务的版本类型，指定
                                                           SHARED共享版或EXCLUSIVE专
                                                           享版。

               Content-Type   是             String         消息体的类型（格式），有
                                                           Body体的情况下必选，没有
                                                           Body体无需填写。如果请求消
                                                           息体中含有中文字符，则需要通
                                                           过charset=utf8指定中文字符
                                                           集，例如取值为：application/
                                                           json;charset=utf8。

## 响应参数
              状态码：200

**表 11-165 响应 Body 参数**

               参数                 参数类型                描述

               total              Integer             API总数量。

               apis               Array of            API列表。
                                  ApiOverview
                                  objects

<!-- PDF page 3536 -->

**表 11-166 ApiOverview**
               参数                 参数类型            描述

               id                 String          API ID。

               name               String          API名称。

               group_id           String          API分组ID（共享版）。

               description        String          API描述。

               status             String          API的状态（共享版）。
                                                  枚举值：
                                                  ● API_STATUS_CREATED：API创建状
                                                    态
                                                  ● API_STATUS_PUBLISH_WAIT_REVIE
                                                    W：发布审核状态
                                                  ● API_STATUS_PUBLISH_REJECT：驳
                                                    回状态
                                                  ● API_STATUS_PUBLISHED：已发布状
                                                    态
                                                  ● API_STATUS_WAITING_STOP：停用
                                                    审核状态
                                                  ● API_STATUS_STOPPED：已停用状态
                                                  ● API_STATUS_RECOVER_WAIT_REVIE
                                                    W：恢复审核状态
                                                  ● API_STATUS_WAITING_OFFLINE：
                                                    下线审核状态
                                                  ● API_STATUS_OFFLINE：已下线
                                                  ● API_STATUS_OFFLINE_WAIT_REVIE
                                                    W：下线待审核状态

               debug_status       String          API调试状态（共享版）。
                                                  枚举值：
                                                  ● API_DEBUG_WAITING：等待调试
                                                  ● API_DEBUG_FAILED：调试失败
                                                  ● API_DEBUG_SUCCESS：调试成功

               publish_messages   Array of        发布信息列表（专享版）。
                                  ApiPublishDTO
                                  objects

<!-- PDF page 3537 -->

参数                   参数类型       描述

               type                 String     API类型。
                                               枚举值：
                                               ● API_SPECIFIC_TYPE_CONFIGURATIO
                                                 N: 配置类API
                                               ● API_SPECIFIC_TYPE_SCRIPT: 脚本类
                                                 API
                                               ● API_SPECIFIC_TYPE_REGISTER：注册
                                                 类API

               manager              String     API审核人。

               create_user          String     API创建者。

               create_time          Long       API创建时间。

               authorization_stat   String     授权状态。
               us                              枚举值：
                                               ● NO_AUTHORIZATION_REQUIRED:
                                                 无需授权
                                               ● UNAUTHORIZED: 未授权
                                               ● AUTHORIZED: 已授权

**表 11-167 ApiPublishDTO**
               参数                   参数类型       描述

               id                   String     发布编号。

               api_id               String     API编号。

               instance_id          String     集群ID编号。

               instance_name        String     集群名称。

<!-- PDF page 3538 -->

参数                      参数类型                    描述

               api_status              String                  API的状态。
                                                               枚举值：
                                                               ● API_STATUS_CREATED：API创建状
                                                                 态
                                                               ● API_STATUS_PUBLISH_WAIT_REVIE
                                                                 W：发布审核状态
                                                               ● API_STATUS_PUBLISH_REJECT：驳
                                                                 回状态
                                                               ● API_STATUS_PUBLISHED：已发布状
                                                                 态
                                                               ● API_STATUS_WAITING_STOP：停用
                                                                 审核状态
                                                               ● API_STATUS_STOPPED：已停用状态
                                                               ● API_STATUS_RECOVER_WAIT_REVIE
                                                                 W：恢复审核状态
                                                               ● API_STATUS_WAITING_OFFLINE：
                                                                 下线审核状态
                                                               ● API_STATUS_OFFLINE：已下线

               api_debug               String                  API调试状态。
                                                               枚举值：
                                                               ● API_DEBUG_WAITING：等待调试
                                                               ● API_DEBUG_FAILED：调试失败
                                                               ● API_DEBUG_SUCCESS：调试成功

              状态码：400

**表 11-168 响应 Body 参数**
               参数                      参数类型                    描述

               error_code              String                  错误码。

               error_msg               String                  错误描述。

## 请求示例
              获取目录ID为51159105c7838353d2834181d978af50下的API列表。
              /v1/0833a5737480d53b2f250010d01a7b88/service/servicecatalogs/51159105c7838353d2834181d978af50/
              apis

<!-- PDF page 3539 -->

## 响应示例
              状态码：200
              Success。
              {
                  "total" : 1,
                  "apis" : [ {
                    "id" : "fd0beac79418d65e3b3ed24a6e33b24b",
                    "name" : "testApi",
                    "create_time" : 1579162215000,
                    "status" : "API_STATUS_CREATED",
                    "manager" : "admin",
                    "type" : null,
                    "debug_status" : "API_DEBUG_WAITING"
                  }]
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

              public class ListApiCatalogListSolution {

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
                     ListApiCatalogListRequest request = new ListApiCatalogListRequest();
                     request.withCatalogId("{catalog_id}");
                     try {
                        ListApiCatalogListResponse response = client.listApiCatalogList(request);
                        System.out.println(response.toString());
                     } catch (ConnectionException e) {
                        e.printStackTrace();
                     } catch (RequestTimeoutException e) {
                        e.printStackTrace();

<!-- PDF page 3540 -->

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
                     request = ListApiCatalogListRequest()
                     request.catalog_id = "{catalog_id}"
                     response = client.list_api_catalog_list(request)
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

<!-- PDF page 3541 -->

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

                  request := &model.ListApiCatalogListRequest{}
                  request.CatalogId = "{catalog_id}"
                  response, err := client.ListApiCatalogList(request)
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

                  200            Success。

                  400            BadRequest。
