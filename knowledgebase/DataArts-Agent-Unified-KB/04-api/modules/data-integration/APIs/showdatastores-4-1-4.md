---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "集群管理"
operation_id: "ShowDatastores"
method: "GET"
path: "/v1.1/{project_id}/datastores"
risk_level: "read"
deprecated: false
source_pages: [102, 103, 104, 105, 106, 107]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.1.4 查询支持的版本 - ShowDatastores

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 102 -->

## 功能介绍
              查询CDM集群支持的版本。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1.1/{project_id}/datastores

<!-- PDF page 103 -->

**表 4-25 路径参数**
               参数                 是否必选          参数类型          描述

               project_id         是             String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 4-26 请求 Header 参数**
               参数                 是否必选          参数类型          描述

               X-Auth-Token       是             String        用户Token，使用Token认证时
                                                              必选。通过调用IAM服务的“获
                                                              取用户Token”接口获取响应消
                                                              息头中X-Subject-Token的值。

## 响应参数
              状态码：200

**表 4-27 响应 Body 参数**
               参数                     参数类型               描述

               datastores             Array of           数据库列表。
                                      CdmClusterDatas
                                      tore objects

**表 4-28 CdmClusterDatastore**
               参数                     参数类型               描述

               id                     String             服务ID，用于区分不同服务。

               name                   String             服务名称。

               bigclusterEnable       Boolean            是否支持大规格集群。

               defaultVersion         String             默认版本。

               versions               Array of           版本信息。
                                      CdmClusterVersi
                                      on objects

<!-- PDF page 104 -->

**表 4-29 CdmClusterVersion**

               参数                        参数类型                       描述

               active                    String                     版本状态。

               id                        String                     版本ID。

               image                     String                     版本镜像。

               name                      String                     版本名称。

               packages                  String                     版本的包。

               datastore                 String                     服务ID，用于区分不同服务。

               links                     Array of                   链接信息。
                                         ClusterLinks
                                         objects

**表 4-30 ClusterLinks**

               参数                        参数类型                       描述

               rel                       String                     关系。

               href                      String                     链接地址。

## 请求示例
              GET /v1.1/1551c7f6c808414d8e9f3c514a170f2e/datastores

## 响应示例
              状态码：200

              请求成功。
              [{
               "id" : "736270b9-27c7-4f03-823b-447d8245e1c2",
               "name" : "cdm",
               "bigclusterEnable" : false,
               "defaultVersion" : "2.9.3.300",
               "links" : null,
               "versions" : [ {
                 "active" : "1",
                 "id" : "e8a8b8cc-63f8-4fb5-8d4a-24c502317b11",
                 "image" : null,
                 "links" : [ {
                   "rel" : "self",
                   "href" : "https://10.63.25.93:443/rds/v1.0/datastores/736270b9-27c7-4f03-823b-447d8245e1c2"
                 }, {
                   "rel" : "bookmark",
                   "href" : "https://10.63.25.93:443/datastores/736270b9-27c7-4f03-823b-447d8245e1c2"
                 } ],
                 "name" : "2.9.3.300",
                 "packages" : "cdm",
                 "datastore" : "736270b9-27c7-4f03-823b-447d8245e1c2"

<!-- PDF page 105 -->

}]
              }]

SDK 代码示例
              SDK代码示例如下。

## Java
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.cdm.v1.region.CdmRegion;
              import com.huaweicloud.sdk.cdm.v1.*;
              import com.huaweicloud.sdk.cdm.v1.model.*;

              public class ShowDatastoresSolution {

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

                      CdmClient client = CdmClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(CdmRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ShowDatastoresRequest request = new ShowDatastoresRequest();
                      try {
                         ShowDatastoresResponse response = client.showDatastores(request);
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
              from huaweicloudsdkcdm.v1.region.cdm_region import CdmRegion

<!-- PDF page 106 -->

from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkcdm.v1 import *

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

                client = CdmClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(CdmRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = ShowDatastoresRequest()
                   response = client.show_datastores(request)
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
                cdm "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/region"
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

                hcClient, err := cdm.CdmClientBuilder().
                   WithRegion(region.ValueOf("<YOUR REGION>")).
                   WithCredential(auth).
                   SafeBuild()

<!-- PDF page 107 -->

if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := cdm.NewCdmClient(hcClient)

                  request := &model.ShowDatastoresRequest{}
                  response, err := client.ShowDatastores(request)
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
                  状态码             描述

                  200             请求成功。

                  400             请求错误。

                  401             鉴权失败。

                  403             没有操作权限。

                  404             找不到资源。

                  500             服务内部错误，具体返回错误码请参考错误码。

                  503             服务不可用。

## 错误码
              请参见错误码。
