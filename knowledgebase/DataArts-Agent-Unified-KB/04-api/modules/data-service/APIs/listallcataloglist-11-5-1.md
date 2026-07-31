---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "服务目录管理接口"
operation_id: "ListAllCatalogList"
method: "GET"
path: "/v1/{project_id}/service/servicecatalogs/{catalog_id}/detail"
risk_level: "read"
deprecated: false
source_pages: [3529, 3530, 3531, 3532, 3533, 3534]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.5.1 获取当前目录下的所有类型列表 - ListAllCatalogList

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3529 -->

## 功能介绍
              获取当前目录下所有类型列表（包括API和目录，均以目录的数据格式形式展示）。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/servicecatalogs/{catalog_id}/detail

**表 11-156 路径参数**
               参数               是否必选            参数类型             描述

               project_id       是               String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               catalog_id       是               String           目录ID编号。

**表 11-157 Query 参数**
               参数               是否必选            参数类型             描述

               offset           否               Integer          查询起始坐标, 即跳过前X条数
                                                                 据。

               limit            否               Integer          查询条数限制。

<!-- PDF page 3530 -->

## 请求参数

**表 11-158 请求 Header 参数**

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

**表 11-159 响应 Body 参数**

               参数                 参数类型               描述

               total              Integer            符合条件的数据总数。

               api_catalogs       Array of           本次返回的APP列表。
                                  RecordForGetAll
                                  Catalog objects

**表 11-160 RecordForGetAllCatalog**

               参数                 参数类型               描述

               catalog_id         String             目录ID编号。

               pid                String             父目录编号。

               name               String             名称。

               description        String             目录描述。

<!-- PDF page 3531 -->

参数                       参数类型                     描述

                  api_catalog_type         String                   目录资源类型。
                                                                    枚举值：
                                                                    ● CATALOG：目录
                                                                    ● API：API

                  create_time              Long                     创建时间。

                  create_user              String                   创建者。

                  update_time              Long                     更新时间。

                  update_user              String                   更新者。

              状态码：400

**表 11-161 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码。

                  error_msg                String                   错误描述。

## 请求示例
              获取目录ID为51159105c7838353d2834181d978af50下的目录列表与API列表。
              /v1/0833a5737480d53b2f250010d01a7b88/service/servicecatalogs/51159105c7838353d2834181d978af50/
              detail

## 响应示例
              状态码：200

              Success。
              {
                  "total" : 1,
                  "api_catalogs" : [ {
                    "catalog_id" : "2847131b4d5a26c5bd4bfd9d8f63f577",
                    "pid" : "8c9850726a1ee050be2b67e43c688870",
                    "name" : "demo",
                    "description" : "this is a demo",
                    "api_catalog_type" : "CATALOG",
                    "create_time" : 1578284788000,
                    "create_user" : "张三",
                    "update_time" : 1578284788000,
                    "update_user" : "张三"
                  }]
              }

<!-- PDF page 3532 -->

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

              public class ListAllCatalogListSolution {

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
                      ListAllCatalogListRequest request = new ListAllCatalogListRequest();
                      request.withCatalogId("{catalog_id}");
                      try {
                         ListAllCatalogListResponse response = client.listAllCatalogList(request);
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

<!-- PDF page 3533 -->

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
                   request = ListAllCatalogListRequest()
                   request.catalog_id = "{catalog_id}"
                   response = client.list_all_catalog_list(request)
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

                request := &model.ListAllCatalogListRequest{}
                request.CatalogId = "{catalog_id}"
                response, err := client.ListAllCatalogList(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)

<!-- PDF page 3534 -->

}
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码          描述

                  200          Success。

                  400          BadRequest。
