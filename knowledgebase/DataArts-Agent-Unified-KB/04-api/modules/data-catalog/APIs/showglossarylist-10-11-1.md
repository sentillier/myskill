---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "标签接口"
operation_id: "ShowGlossaryList"
method: "GET"
path: "/v3/{project_id}/tags"
risk_level: "read"
deprecated: false
source_pages: [3337, 3338, 3339, 3340, 3341, 3342]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.11.1 查询标签列表 - ShowGlossaryList

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3337 -->

## 功能介绍
              查询标签列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v3/{project_id}/tags

**表 10-471 路径参数**

               参数               是否必选            参数类型     描述

               project_id       是               String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

**表 10-472 Query 参数**

               参数               是否必选            参数类型     描述

               type             否               String   标签类型,枚举值：tag、term、
                                                         all。缺省值：all。

               name             否               String   标签名。

               create_user      否               String   标签创建用户。

<!-- PDF page 3338 -->

参数             是否必选           参数类型           描述

               start          否              String         开始时间。

               end            否              String         结束时间。

               limit          否              String         分页参数:每页限定数量，缺省
                                                            值：10。

               offset         否              String         分页参数：页数，缺省值：0。

               sort_by        否              String         排序字段 默认为createTime，
                                                            缺省值：createTime。

               sort_order     否              String         排序方式，枚举值：desc、
                                                            asc，缺省值：desc。

## 请求参数

**表 10-473 请求 Header 参数**

               参数             是否必选           参数类型           描述

               X-Auth-Token   是              String         用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

               workspace      是              String         工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

## 响应参数
              状态码：200

**表 10-474 响应 Body 参数**

               参数                 参数类型                描述

               count              Integer             总数。

               limit              Integer             分页参数limit。

               offset             Integer             分页参数offset。

               quota              Integer             指标配额。

               tags               Array of            标签信息列表。
                                  GlossaryInfo
                                  objects

<!-- PDF page 3339 -->

**表 10-475 GlossaryInfo**
               参数                 参数类型     描述

               name               String   标签名称。

               description        String   描述。

               guid               String   标签的guid。

               create_user        String   创建用户。

               create_time        Number   创建时间。

              状态码：400

**表 10-476 响应 Body 参数**
               参数                 参数类型     描述

               error_code         String   错误码。

               error_msg          String   错误描述。

              状态码：401

**表 10-477 响应 Body 参数**
               参数                 参数类型     描述

               error_code         String   错误码。

               error_msg          String   错误描述。

              状态码：403

**表 10-478 响应 Body 参数**
               参数                 参数类型     描述

               error_code         String   错误码。

               error_msg          String   错误描述。

              状态码：404

<!-- PDF page 3340 -->

**表 10-479 响应 Body 参数**
                  参数                       参数类型                        描述

                  error_code               String                      错误码。

                  error_msg                String                      错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              OK。
              {
                  "count" : 20,
                  "limit" : 1,
                  "offset" : 1,
                  "quota" : 100,
                  "tags" : [ {
                    "create_time" : 1663826213551,
                    "create_user" : "user_demo",
                    "description" : null,
                    "guid" : "b4412463-7253-4b60-8184-c938fe46d0aa",
                    "name" : "123"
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

              public class ShowGlossaryListSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");
                    String projectId = "{project_id}";

<!-- PDF page 3341 -->

ICredential auth = new BasicCredentials()
                           .withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowGlossaryListRequest request = new ShowGlossaryListRequest();
                      try {
                         ShowGlossaryListResponse response = client.showGlossaryList(request);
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
                     request = ShowGlossaryListRequest()
                     response = client.show_glossary_list(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              package main

              import (

<!-- PDF page 3342 -->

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

                  request := &model.ShowGlossaryListRequest{}
                  response, err := client.ShowGlossaryList(request)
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

                  200            OK。

                  400            BadRequest。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found。
