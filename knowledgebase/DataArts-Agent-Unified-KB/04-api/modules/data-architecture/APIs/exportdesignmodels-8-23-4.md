---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "导入导出接口"
operation_id: "ExportDesignModels"
method: "POST"
path: "/v2/{project_id}/design/export-model"
risk_level: "write"
deprecated: false
source_pages: [2786, 2787, 2788, 2789, 2790, 2791, 2792]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.23.4 导出业务数据 - ExportDesignModels

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2786 -->

## 功能介绍
              根据请求参数，导出业务数据，可以导出：码表、数据标准、原子指标、衍生指标、
              复合指标、汇总表、业务指标、主题、流程、逻辑模型、物理模型、维度、事实表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/export-model

**表 8-1647 路径参数**

               参数             是否必选            参数类型        描述

               project_id     是               String      项目ID，获取方法请参见项目ID
                                                          和账号ID。

## 请求参数

**表 8-1648 请求 Header 参数**

               参数             是否必选            参数类型        描述

               X-Auth-Token   是               String      IAM Token，通过调用IAM服务
                                                          获取用户Token接口获取（响应
                                                          消息头中X-Subject-Token的
                                                          值）
                                                          使用Token认证时必选。

               workspace      是               String      工作空间ID，获取方法请参见实
                                                          例ID和工作空间ID。

<!-- PDF page 2787 -->

参数               是否必选       参数类型       描述

               X-Project-Id     否          String     项目ID，获取方法请参见项目ID
                                                      和账号ID。
                                                      多project场景采用AK/SK认证的
                                                      接口请求，则该字段必选。

               Content-Type     否          String     默认值：application/
                                                      json;charset=UTF-8
                                                      可选，有Body体的情况下必
                                                      选，没有Body体则无需填写和
                                                      校验。

**表 8-1649 请求 Body 参数**
               参数               是否必选       参数类型       描述

               ids              否          Array of   导出对象ID的列表，如：某几个
                                           strings    逻辑模型的ID，ID字符串。

               asyn             否          Boolean    是否是异步操作导出，true:异
                                                      步，false:同步。

               type             否          String     导出的业务类型：ER(关系建
                                                      模)，Directory_CodeTable(码
                                                      表目录)，
                                                      Directory_Standard(标准目
                                                      录)，DIM(维度建模)，
                                                      codeTable(码表);dataStandard
                                                      数据标准;directory_id导出指定
                                                      目录下的码表/数据标
                                                      准;model_id，biz_catalog_id导
                                                      出指定模型，目录下的业务表，
                                                      import_bizcatalog导出流程架
                                                      构，import_bizmetric导出业务
                                                      指标。

               directory_id     否          String     所属目录ID，ID字符串。

               biz_catalog_id   否          String     所属业务分层的ID，ID字符串。

               biz_catalog_id   否          Array of   所属的业务分层的ID列表。
               _list                       strings

               model_id         否          String     所属关系建模的模型ID，导出关
                                                      系模型需要此参数，ID字符串。

## 响应参数
              状态码：200

<!-- PDF page 2788 -->

**表 8-1650 响应 Body 参数**
               参数             参数类型          描述

               data           data object   返回的数据信息。

**表 8-1651 data**
               参数             参数类型          描述

               uuid           String        导入接口返回的唯一标识。

              状态码：400

**表 8-1652 响应 Body 参数**
               参数             参数类型          描述

               error_code     String        错误码，如DS.6000，请求处理失败。

               error_msg      String        错误信息。

               data           Object        返回的数据信息。

              状态码：401

**表 8-1653 响应 Body 参数**
               参数             参数类型          描述

               error_code     String        错误码，如DS.6000，请求处理失败。

               error_msg      String        错误信息。

               data           Object        返回的数据信息。

              状态码：403

**表 8-1654 响应 Body 参数**
               参数             参数类型          描述

               error_code     String        错误码，如DS.6000，请求处理失败。

               error_msg      String        错误信息。

               data           Object        返回的数据信息。

<!-- PDF page 2789 -->

## 请求示例
              导出关系建模中，模型ID为1213499006739791872，表ID为
              1226583503525818368、1217121407599800322的业务数据。
              POST https://{endpoint}/v2/{project_id}/design/export-model

              {
                  "asyn" : "true",
                  "type" : "ER",
                  "model_id" : "1213499006739791872",
                  "ids" : [ "1226583503525818368", "1217121407599800322" ]
              }

## 响应示例
              状态码：200
              Success
              {
                  "data" : {
                    "uuid" : "fd653968-864b-45f6-9842-2b125d2dbfb7"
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
                  "error_msg" : "The user does not have permission to call this API."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              导出关系建模中，模型ID为1213499006739791872，表ID为
              1226583503525818368、1217121407599800322的业务数据。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;

<!-- PDF page 2790 -->

import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class ExportDesignModelsSolution {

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
                      ExportDesignModelsRequest request = new ExportDesignModelsRequest();
                      ExportParam body = new ExportParam();
                      List<String> listbodyIds = new ArrayList<>();
                      listbodyIds.add("1226583503525818368");
                      listbodyIds.add("1217121407599800322");
                      body.withModelId("1213499006739791872");
                      body.withType("ER");
                      body.withAsyn(true);
                      body.withIds(listbodyIds);
                      request.withBody(body);
                      try {
                          ExportDesignModelsResponse response = client.exportDesignModels(request);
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
              导出关系建模中，模型ID为1213499006739791872，表ID为
              1226583503525818368、1217121407599800322的业务数据。
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion

<!-- PDF page 2791 -->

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
                   request = ExportDesignModelsRequest()
                   listIdsbody = [
                       "1226583503525818368",
                       "1217121407599800322"
                   ]
                   request.body = ExportParam(
                       model_id="1213499006739791872",
                       type="ER",
                       asyn=True,
                       ids=listIdsbody
                   )
                   response = client.export_design_models(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              导出关系建模中，模型ID为1213499006739791872，表ID为
              1226583503525818368、1217121407599800322的业务数据。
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

<!-- PDF page 2792 -->

Build()

                  client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ExportDesignModelsRequest{}
                  var listIdsbody = []string{
                      "1226583503525818368",
                      "1217121407599800322",
                  }
                  modelIdExportParam:= "1213499006739791872"
                  typeExportParam:= "ER"
                  asynExportParam:= true
                  request.Body = &model.ExportParam{
                      ModelId: &modelIdExportParam,
                      Type: &typeExportParam,
                      Asyn: &asynExportParam,
                      Ids: &listIdsbody,
                  }
                  response, err := client.ExportDesignModels(request)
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
                  状态码           描述

                  200           Success

                  400           BadRequest

                  401           Unauthorized

                  403           Forbidden
