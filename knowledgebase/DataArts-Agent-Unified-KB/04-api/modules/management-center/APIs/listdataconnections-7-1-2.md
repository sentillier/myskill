---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "数据连接管理"
operation_id: "ListDataconnections"
method: "GET"
path: "/v1/{project_id}/data-connections"
risk_level: "read"
deprecated: false
source_pages: [670, 671, 672, 673, 674, 675, 676]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.1.2 查询数据连接列表 - ListDataconnections

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 670 -->

## 功能介绍
              查询数据连接列表。

<!-- PDF page 671 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/data-connections

**表 7-5 路径参数**

               参数              是否必选            参数类型     描述

               project_id      是               String   项目ID，获取方法请参见项目ID
                                                        和账号ID。

**表 7-6 Query 参数**

               参数              是否必选            参数类型     描述

               name            否               String   数据连接名称，可通过本接口的
                                                        全量数据连接列表返回结果获
                                                        取。

               type            否               String   数据连接类型，可通过本接口的
                                                        全量数据连接列表返回结果获
                                                        取。

               service         否               String   数据连接勾选的组件，二进制
                                                        数，数据集成：CDM，数据架
                                                        构：DS，数据开发：DLF，数据
                                                        质量：DQC，数据目录：
                                                        CATALOG，数据安全：DLS，
                                                        数据服务：DLM。

               ip              否               String   数据连接中数据库的ip，支持模
                                                        糊搜索，可通过本接口的全量数
                                                        据连接列表返回结果获取。

               limit           否               String   每次查询的数据连接条数的限制
                                                        量。

               offset          否               String   每次查询的数据连接条数的分页
                                                        偏移量。

<!-- PDF page 672 -->

## 请求参数

**表 7-7 请求 Header 参数**

               参数             是否必选           参数类型          描述

               X-Auth-Token   是              String        用户Token，使用Token认证时
                                                           必选。通过调用IAM服务的“获
                                                           取用户Token”接口获取响应消
                                                           息头中X-Subject-Token的值。

               workspace      是              String        工作空间ID ，获取方法请参见
                                                           实例ID和工作空间ID。

## 响应参数
              状态码：200

**表 7-8 响应 Body 参数**

               参数                  参数类型               描述

               count               Integer            当前分页返回数据连接记录数。

               max_records         Integer            返回记录总数，一个工作空间最多只能
                                                      创建的数据连接条数(废弃)。

               total_size          Integer            返回记录总数，一个工作空间最多只能
                                                      创建的数据连接条数。

               data_connection_l   Array of           返回数据连接列表。
               ists                ApigDataSourceV
                                   iew objects

**表 7-9 ApigDataSourceView**

               参数                  参数类型               描述

               dw_name             String             数据连接名称。

               dw_type             String             数据连接类型。

               create_user         String             数据连接创建者。

               create_time         Number             数据连接创建时间，时间戳。

               agent_id            String             CDM集群ID，获取方法请参见查询集群
                                                      列表。

               agent_name          String             代理集群名称，获取方法请参见查询集
                                                      群列表。

<!-- PDF page 673 -->

参数                          参数类型                        描述

                  dw_id                       String                      数据连接id。

                  qualified_name              String                      数据连接限定名称。

                  description                 String                      数据连接描述。

              状态码：400

**表 7-10 响应 Body 参数**

                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

              状态码：500

**表 7-11 响应 Body 参数**

                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：400

              BadRequest。
              {
                  "error_code" : "DAYU.4402",
                  "error_msg" : "The operation failed， detail msg {0}."
              }

              状态码：500

              Internal Server Error。
              {
                  "error_code" : "DAYU.3531",
                  "error_msg" : "Internal server error: {0}"
              }

<!-- PDF page 674 -->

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

              public class ListDataconnectionsSolution {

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
                      ListDataconnectionsRequest request = new ListDataconnectionsRequest();
                      try {
                         ListDataconnectionsResponse response = client.listDataconnections(request);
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

<!-- PDF page 675 -->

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
                   request = ListDataconnectionsRequest()
                   response = client.list_dataconnections(request)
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

                auth, err := basic.NewCredentialsBuilder().
                  WithAk(ak).
                  WithSk(sk).
                  WithProjectId(projectId).
                  SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

                hcClient, err := dataartsstudio.DataArtsStudioClientBuilder().
                   WithRegion(region.ValueOf("<YOUR REGION>")).
                   WithCredential(auth).
                   SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

<!-- PDF page 676 -->

client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.ListDataconnectionsRequest{}
                  response, err := client.ListDataconnections(request)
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

                  200            Success，返回数据连接列表。

                  400            BadRequest。

                  500            Internal Server Error。
