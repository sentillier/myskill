---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "导入导出接口"
operation_id: "ImportModels"
method: "POST"
path: "/v2/{project_id}/design/models/action"
risk_level: "write"
deprecated: false
source_pages: [2768, 2769, 2770, 2771, 2772, 2773, 2774]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.23.1 导入模型，关系建模，维度建模，码表，业务指标以及流程架构 - ImportModels

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2768 -->

## 功能介绍
              导入模型，关系建模，维度建模，码表，业务指标以及流程架构。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/models/action

**表 8-1620 路径参数**
               参数              是否必选           参数类型         描述

               project_id      是              String       项目ID，获取方法请参见项目ID
                                                           和账号ID。

<!-- PDF page 2769 -->

**表 8-1621 Query 参数**
               参数             是否必选       参数类型      描述

               action-id      是          String    需要执行的动作，根据导入的对
                                                   象不同而选择不同的导入动作。
                                                   枚举值：
                                                   ● import_relation: 导入关系模
                                                     型：逻辑实体/物理表
                                                   ● import_dimension: 导入维度
                                                     表、事实表
                                                   ● import_codetable: 导入码表
                                                   ● import_datastandard: 导入
                                                     数据标准
                                                   ● import_bizmetric: 导入业务
                                                     指标
                                                   ● import_bizcatalog: 导入流程
                                                     架构
                                                   ● import_atomic: 导入原子指
                                                     标
                                                   ● import_derivative: 导入衍生
                                                     指标
                                                   ● import_compound: 导入复
                                                     合指标
                                                   ● import_aggregation: 导入汇
                                                     总表

               model_id       否          String    关系建模的模型ID，在导入模型
                                                   （import_relation）时必填。

               directory_id   否          String    导入的目录id，在导入码表
                                                   （import_codetable）和数据标
                                                   准（import_datastandard）时
                                                   生效，选填。

               skip_exist     否          Boolean   是否需要覆盖更新已有的实体。

## 请求参数

**表 8-1622 请求 Header 参数**
               参数             是否必选       参数类型      描述

               X-Auth-Token   是          String    IAM Token，通过调用IAM服务
                                                   获取用户Token接口获取（响应
                                                   消息头中X-Subject-Token的
                                                   值）
                                                   使用Token认证时必选。

<!-- PDF page 2770 -->

参数             是否必选              参数类型          描述

               workspace      是                 String        工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Project-Id   否                 String        项目ID，获取方法请参见项目ID
                                                              和账号ID。
                                                              多project场景采用AK/SK认证的
                                                              接口请求，则该字段必选。

               Content-Type   否                 String        默认值：application/
                                                              json;charset=UTF-8
                                                              可选，有Body体的情况下必
                                                              选，没有Body体则无需填写和
                                                              校验。

               X-Language     否                 String        默认值：en-us
                                                              可选，导入导出接口必填，可选
                                                              值有：zh-cn、en-us，分别表示
                                                              中文、英文。

**表 8-1623 FormData 参数**
               参数             是否必选              参数类型          描述

               file           是                 File          导入用的excel文件，大小必须
                                                              小于4MB，且行数小于3000
                                                              行。

## 响应参数
              状态码：200

**表 8-1624 响应 Body 参数**
               参数                 参数类型                   描述

               data               data object            返回的数据信息。

**表 8-1625 data**
               参数                 参数类型                   描述

               uuid               String                 导入接口返回的唯一标识。

              状态码：400

<!-- PDF page 2771 -->

**表 8-1626 响应 Body 参数**

                  参数                       参数类型                       描述

                  data                     Object                     返回的数据信息。

              状态码：401

**表 8-1627 响应 Body 参数**

                  参数                       参数类型                       描述

                  data                     Object                     返回的数据信息。

              状态码：403

**表 8-1628 响应 Body 参数**

                  参数                       参数类型                       描述

                  data                     Object                     返回的数据信息。

## 请求示例
              上传模型excel，通过form表单提交，file为具体文件。
              POST https://{endpoint}/v2/{project_id}/design/models/action?action-
              id=import_relation&skip_exist=false&model_id=1208730797675311104

## 响应示例
              状态码：200
              Success，返回data数据是导入任务的uuid，可根据该uuid去查询导入结果。
              {
                  "data" : {
                    "uuid" : "82f70d35-f61a-46dc-a245-0b86905e82d1"
                  }
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;

<!-- PDF page 2772 -->

import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ImportModelsSolution {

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
                      ImportModelsRequest request = new ImportModelsRequest();
                      try {
                         ImportModelsResponse response = client.importModels(request);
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

<!-- PDF page 2773 -->

.with_credentials(credentials) \
                    .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                    .build()

                  try:
                     request = ImportModelsRequest()
                     response = client.import_models(request)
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

                  request := &model.ImportModelsRequest{}
                  response, err := client.ImportModels(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 2774 -->

## 状态码
               状态码          描述

               200          Success，返回data数据是导入任务的uuid，可根据该uuid去查询导入
                            结果。

               400          BadRequest

               401          Unauthorized

               403          Forbidden
