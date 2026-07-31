---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "关系建模接口"
operation_id: "DeleteTableModel"
method: "DELETE"
path: "/v2/{project_id}/design/table-model"
risk_level: "write"
deprecated: false
source_pages: [2615, 2616, 2617, 2618, 2619, 2620, 2621]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.22.4 删除表模型 - DeleteTableModel

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2615 -->

## 功能介绍
              在关系建模中删除一个表模型及其属性，包括逻辑实体和物理表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              DELETE /v2/{project_id}/design/table-model

**表 8-1462 路径参数**

                  参数              是否必选        参数类型         描述

                  project_id      是           String       项目ID，获取方法请参见项目ID
                                                           和账号ID。

<!-- PDF page 2616 -->

## 请求参数

**表 8-1463 请求 Header 参数**
               参数             是否必选       参数类型       描述

               X-Auth-Token   是          String     IAM Token，通过调用IAM服务
                                                    获取用户Token接口获取（响应
                                                    消息头中X-Subject-Token的
                                                    值）
                                                    使用Token认证时必选。

               workspace      是          String     工作空间ID，获取方法请参见实
                                                    例ID和工作空间ID。

               X-Project-Id   否          String     项目ID，获取方法请参见项目ID
                                                    和账号ID。
                                                    多project场景采用AK/SK认证的
                                                    接口请求，则该字段必选。

               Content-Type   否          String     默认值：application/
                                                    json;charset=UTF-8
                                                    可选，有Body体的情况下必
                                                    选，没有Body体则无需填写和
                                                    校验。

**表 8-1464 请求 Body 参数**
               参数             是否必选       参数类型       描述

               ids            是          Array of   ID列表，ID字符串。
                                         strings

               del_types      否          String     删除类型。
                                                    枚举值：
                                                    ● PHYSICAL_TABLE: 是否删除
                                                      数据库物理表，只针对能物
                                                      化的表生效（配置此值则表
                                                      示删除）

## 响应参数
              状态码：200

<!-- PDF page 2617 -->

**表 8-1465 响应 Body 参数**

               参数             参数类型          描述

               data           data object   删除的最终返回结果，返回成功删除的
                                            对象个数。

**表 8-1466 data**

               参数             参数类型          描述

               value          Integer       成功删除的对象个数

              状态码：400

**表 8-1467 响应 Body 参数**

               参数             参数类型          描述

               error_code     String        错误码，如DS.6000，请求处理失败。

               error_msg      String        错误信息。

               data           Object        返回的数据信息。

              状态码：401

**表 8-1468 响应 Body 参数**

               参数             参数类型          描述

               error_code     String        错误码，如DS.6000，请求处理失败。

               error_msg      String        错误信息。

               data           Object        返回的数据信息。

              状态码：403

**表 8-1469 响应 Body 参数**

               参数             参数类型          描述

               error_code     String        错误码，如DS.6000，请求处理失败。

               error_msg      String        错误信息。

               data           Object        返回的数据信息。

<!-- PDF page 2618 -->

## 请求示例
              根据请求参数，删除物理表。
              DELETE https://{endpoint}/v2/{project_id}/design/table-model

              {
                  "ids" : [ "1231921671028518912" ],
                  "del_types" : "PHYSICAL_TABLE"
              }

## 响应示例
              状态码：200
              Success，返回data数据是删除个数。
              {
                  "value" : 1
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
              根据请求参数，删除物理表。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;

<!-- PDF page 2619 -->

import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class DeleteTableModelSolution {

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
                      DeleteTableModelRequest request = new DeleteTableModelRequest();
                      IdsParam body = new IdsParam();
                      List<String> listbodyIds = new ArrayList<>();
                      listbodyIds.add("1231921671028518912");
                      body.withDelTypes(IdsParam.DelTypesEnum.fromValue("PHYSICAL_TABLE"));
                      body.withIds(listbodyIds);
                      request.withBody(body);
                      try {
                          DeleteTableModelResponse response = client.deleteTableModel(request);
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
              根据请求参数，删除物理表。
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

<!-- PDF page 2620 -->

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
                   request = DeleteTableModelRequest()
                   listIdsbody = [
                       "1231921671028518912"
                   ]
                   request.body = IdsParam(
                       del_types="PHYSICAL_TABLE",
                       ids=listIdsbody
                   )
                   response = client.delete_table_model(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据请求参数，删除物理表。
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

                request := &model.DeleteTableModelRequest{}
                var listIdsbody = []string{
                   "1231921671028518912",

<!-- PDF page 2621 -->

}
                  delTypesIdsParam:= model.GetIdsParamDelTypesEnum().PHYSICAL_TABLE
                  request.Body = &model.IdsParam{
                      DelTypes: &delTypesIdsParam,
                      Ids: listIdsbody,
                  }
                  response, err := client.DeleteTableModel(request)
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
                  状态码          描述

                  200          Success，返回data数据是删除个数。

                  400          BadRequest

                  401          Unauthorized

                  403          Forbidden
