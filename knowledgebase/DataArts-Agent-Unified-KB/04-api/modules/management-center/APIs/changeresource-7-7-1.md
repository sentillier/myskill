---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "实例规格变更"
operation_id: "ChangeResource"
method: "POST"
path: "/v1/{project_id}/change-resource"
risk_level: "write"
deprecated: false
source_pages: [795, 796, 797, 798, 799, 800]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.7.1 规格变更接口 - ChangeResource

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 795 -->

## 功能介绍
              规格变更接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，需具备如下身份策略权限。

                        授权项                访问          资源类型         条件键   别名   依赖的授权
                                           级别          （*为必                    项
                                                       须）

                        DataArtsSt         Write       instance     -     -    -
                        udio:instan                    *
                        ce:resize

<!-- PDF page 796 -->

## URI
              POST /v1/{project_id}/change-resource

**表 7-150 路径参数**

               参数              是否必选           参数类型      描述

               project_id      是              String    项目ID，获取方法请参见项目ID
                                                        和账号ID。

## 请求参数

**表 7-151 请求 Header 参数**

               参数              是否必选           参数类型      描述

               X-Auth-Token    是              String    用户Token，使用Token认证时
                                                        必选。通过调用IAM服务的“获
                                                        取用户Token”接口获取响应消
                                                        息头中X-Subject-Token的值。

**表 7-152 请求 Body 参数**

               参数              是否必选           参数类型      描述

               change_mode     是              Integer   规格变更类型：10：升配；
                                                        30：降配；40：续费；60：扩
                                                        容；70：切换操作系统。

               resource_id     是              String    DataArts Studio实例ID，获取
                                                        方法请参见实例ID和工作空间
                                                        ID。

               resource_spec   是              String    产品规格编码（即实例类型编
               _code                                    码），例如dayu.starter，
                                                        dayu.basic，dayu.advanced
                                                        等，通过实例列表信息进行获
                                                        取。

               product_id      否              String    产品id，通过实例列表信息进行
                                                        获取。

               promotion_inf   否              String    促销信息，通过实例列表信息进
               o                                        行获取。

## 响应参数
              状态码：200

<!-- PDF page 797 -->

OK，规格变更请求成功。

              状态码：400

**表 7-153 响应 Body 参数**

                  参数                         参数类型                         描述

                  error_msg                  String                       返回的错误信息。

                  error_code                 String                       返回的错误码。

              状态码：500

**表 7-154 响应 Body 参数**

                  参数                         参数类型                         描述

                  error_msg                  String                       返回的错误信息。

                  error_code                 String                       返回的错误码。

## 请求示例
              {
                  "resource_id" : "2b6c183a606f4983b503b6427ba5db30",
                  "product_id" : "",
                  "resource_spec_code" : "dayu.experience",
                  "change_mode" : 30
              }

## 响应示例
              状态码：200

              OK，规格变更请求成功。
              {
                  "message" : null,
                  "is_success" : true
              }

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

<!-- PDF page 798 -->

"error_msg" : "Internal server error: {0}"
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

              public class ChangeResourceSolution {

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
                       ChangeResourceRequest request = new ChangeResourceRequest();
                       try {
                          ChangeResourceResponse response = client.changeResource(request);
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

<!-- PDF page 799 -->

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
                   request = ChangeResourceRequest()
                   response = client.change_resource(request)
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

<!-- PDF page 800 -->

if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.ChangeResourceRequest{}
                  response, err := client.ChangeResource(request)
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

                  200             OK，规格变更请求成功。

                  400             BadRequest。

                  500             Internal Server Error。
