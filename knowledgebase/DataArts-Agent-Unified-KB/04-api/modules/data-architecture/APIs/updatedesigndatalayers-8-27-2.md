---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "数仓分层接口"
operation_id: "UpdateDesignDataLayers"
method: "PUT"
path: "/v1/{project_id}/design/data-layers"
risk_level: "write"
deprecated: false
source_pages: [2873, 2874, 2875, 2876, 2877, 2878, 2879, 2880, 2881, 2882]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.27.2 修改或删除数仓分层 - UpdateDesignDataLayers

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2873 -->

## 功能介绍
              修改或删除数仓分层

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 2874 -->

●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v1/{project_id}/design/data-layers

**表 8-1742 路径参数**

               参数              是否必选            参数类型          描述

               project_id      是               String        项目ID，获取方法请参见项目ID
                                                             和账号ID。

## 请求参数

**表 8-1743 请求 Header 参数**

               参数              是否必选            参数类型          描述

               X-Auth-Token    是               String        IAM Token，通过调用IAM服务
                                                             获取用户Token接口获取（响应
                                                             消息头中X-Subject-Token的
                                                             值）
                                                             使用Token认证时必选。

               workspace       是               String        工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

               X-Project-Id    否               String        项目ID，获取方法请参见项目ID
                                                             和账号ID。
                                                             多project场景采用AK/SK认证的
                                                             接口请求，则该字段必选。

               Content-Type    否               String        默认值：application/
                                                             json;charset=UTF-8
                                                             可选，有Body体的情况下必
                                                             选，没有Body体则无需填写和
                                                             校验。

**表 8-1744 请求 Body 参数**

               参数              是否必选            参数类型          描述

               levels          否               Array of      数仓规划请求参数。
                                               DataLayerVO
                                               objects

<!-- PDF page 2875 -->

**表 8-1745 DataLayerVO**

               参数               是否必选              参数类型            描述

               id               否                 String          数仓分层的ID，ID字符串。

               level            是                 Integer         层级，从1开始。

               name             是                 String          中文名称。

               type             是                 String          数仓分层的类型，可以是关系建
                                                                  模（ER）、维度建模
                                                                  （DIMENSION）和数据集市
                                                                  （DM）

               description      否                 String          数仓分层描述。

               is_default       否                 Boolean         是否是不可删除的默认分层，包
                                                                  含SDI\DWR\DM。

               disabled_cust    否                 Array of        该分层禁用的自定义项的ID列
               omized_field_i                     strings         表，包括表级自定义项和字段级
               ds                                                 自定义项。

## 响应参数
              状态码：200

**表 8-1746 响应 Body 参数**

               参数                   参数类型                     描述

               data                 data object              接口返回的数据。

**表 8-1747 data**

               参数                   参数类型                     描述

               value                Array of                 数仓分层数组。
                                    DataLayerVO
                                    objects

**表 8-1748 DataLayerVO**

               参数                   参数类型                     描述

               id                   String                   数仓分层的ID，ID字符串。

               level                Integer                  层级，从1开始。

               name                 String                   中文名称。

<!-- PDF page 2876 -->

参数                  参数类型               描述

               type                String             数仓分层的类型，可以是关系建模
                                                      （ER）、维度建模（DIMENSION）和数
                                                      据集市（DM）

               description         String             数仓分层描述。

               is_default          Boolean            是否是不可删除的默认分层，包含SDI
                                                      \DWR\DM。

               disabled_customiz   Array of strings   该分层禁用的自定义项的ID列表，包括
               ed_field_ids                           表级自定义项和字段级自定义项。

              状态码：400

**表 8-1749 响应 Body 参数**
               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：401

**表 8-1750 响应 Body 参数**
               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：403

**表 8-1751 响应 Body 参数**
               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

<!-- PDF page 2877 -->

状态码：404

**表 8-1752 响应 Body 参数**
                  参数                          参数类型                   描述

                  error_code                  String                 错误码，如DS.6000，请求处理失败。

                  error_msg                   String                 错误信息。

                  data                        Object                 返回的数据信息。

## 请求示例
              根据参数修改数仓分层
              PUT https://{endpoint}/v1/{project_id}/design/data-layers

              {
                  "levels" : [ {
                    "id" : 123456,
                    "level" : 1,
                    "name" : "SDI",
                    "type" : "THIRD_NF",
                    "description" : "贴源层",
                    "is_default" : true,
                    "disabled_customized_field_ids" : [ ]
                  }, {
                    "id" : 123457,
                    "level" : 3,
                    "name" : "DWR",
                    "type" : "DIMENSION",
                    "is_default" : true,
                    "description" : "公共层",
                    "disabled_customized_field_ids" : [ ]
                  }, {
                    "id" : 123458,
                    "level" : 3,
                    "name" : "DM",
                    "type" : "DM",
                    "is_default" : true,
                    "description" : "集市层",
                    "disabled_customized_field_ids" : [ ]
                  }]
              }

## 响应示例
              状态码：200
              Success，返回数据是DataLayerVO数组
              {
                  "data" : {
                   "value" : [ {
                     "id" : 123456,
                     "level" : 1,
                     "name" : "SDI",
                     "type" : "THIRD_NF",
                     "description" : "贴源层",
                     "is_default" : true,
                     "disabled_customized_field_ids" : [ ]
                   }, {

<!-- PDF page 2878 -->

"id" : 123457,
                        "level" : 3,
                        "name" : "DWR",
                        "type" : "DIMENSION",
                        "is_default" : true,
                        "description" : "公共层",
                        "disabled_customized_field_ids" : [ ]
                      }, {
                        "id" : 123458,
                        "level" : 3,
                        "name" : "DM",
                        "type" : "DM",
                        "is_default" : true,
                        "description" : "集市层",
                        "disabled_customized_field_ids" : [ ]
                      }]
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

              状态码：404
              Not Found
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The User Request API does not exist."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              根据参数修改数仓分层
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;

<!-- PDF page 2879 -->

import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class UpdateDesignDataLayersSolution {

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
                   UpdateDesignDataLayersRequest request = new UpdateDesignDataLayersRequest();
                   DataLayerVOList body = new DataLayerVOList();
                   List<DataLayerVO> listbodyLevels = new ArrayList<>();
                   listbodyLevels.add(
                       new DataLayerVO()
                          .withId("123456")
                          .withLevel(1)
                          .withName("SDI")
                          .withType(DataLayerVO.TypeEnum.fromValue("THIRD_NF"))
                          .withDescription("贴源层")
                          .withIsDefault(true)
                          .withDisabledCustomizedFieldIds()
                   );
                   listbodyLevels.add(
                       new DataLayerVO()
                          .withId("123457")
                          .withLevel(3)
                          .withName("DWR")
                          .withType(DataLayerVO.TypeEnum.fromValue("DIMENSION"))
                          .withDescription("公共层")
                          .withIsDefault(true)
                          .withDisabledCustomizedFieldIds()
                   );
                   listbodyLevels.add(
                       new DataLayerVO()
                          .withId("123458")
                          .withLevel(3)
                          .withName("DM")
                          .withType(DataLayerVO.TypeEnum.fromValue("DM"))
                          .withDescription("集市层")
                          .withIsDefault(true)
                          .withDisabledCustomizedFieldIds()
                   );
                   body.withLevels(listbodyLevels);
                   request.withBody(body);
                   try {
                       UpdateDesignDataLayersResponse response = client.updateDesignDataLayers(request);
                       System.out.println(response.toString());

<!-- PDF page 2880 -->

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
              根据参数修改数仓分层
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
                     request = UpdateDesignDataLayersRequest()
                     listLevelsbody = [
                         DataLayerVO(
                            id="123456",
                            level=1,
                            name="SDI",
                            type="THIRD_NF",
                            description="贴源层",
                            is_default=True,
                         ),
                         DataLayerVO(
                            id="123457",
                            level=3,
                            name="DWR",
                            type="DIMENSION",
                            description="公共层",
                            is_default=True,
                         ),
                         DataLayerVO(
                            id="123458",
                            level=3,
                            name="DM",
                            type="DM",
                            description="集市层",
                            is_default=True,

<!-- PDF page 2881 -->

)
                   ]
                   request.body = DataLayerVOList(
                      levels=listLevelsbody
                   )
                   response = client.update_design_data_layers(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据参数修改数仓分层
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

                request := &model.UpdateDesignDataLayersRequest{}
                idLevels:= "123456"
                typeLevels:= model.GetDataLayerVoTypeEnum().THIRD_NF
                descriptionLevels:= "贴源层"
                isDefaultLevels:= true
                idLevels1:= "123457"
                typeLevels1:= model.GetDataLayerVoTypeEnum().DIMENSION
                descriptionLevels1:= "公共层"
                isDefaultLevels1:= true
                idLevels2:= "123458"
                typeLevels2:= model.GetDataLayerVoTypeEnum().DM
                descriptionLevels2:= "集市层"
                isDefaultLevels2:= true
                var listLevelsbody = []model.DataLayerVo{
                   {
                       Id: &idLevels,
                       Level: int32(1),
                       Name: "SDI",
                       Type: &typeLevels,
                       Description: &descriptionLevels,

<!-- PDF page 2882 -->

IsDefault: &isDefaultLevels,
                    },
                    {
                         Id: &idLevels1,
                         Level: int32(3),
                         Name: "DWR",
                         Type: &typeLevels1,
                         Description: &descriptionLevels1,
                         IsDefault: &isDefaultLevels1,
                    },
                    {
                         Id: &idLevels2,
                         Level: int32(3),
                         Name: "DM",
                         Type: &typeLevels2,
                         Description: &descriptionLevels2,
                         IsDefault: &isDefaultLevels2,
                      },
                  }
                  request.Body = &model.DataLayerVoList{
                      Levels: &listLevelsbody,
                  }
                  response, err := client.UpdateDesignDataLayers(request)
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

                  200             Success，返回数据是DataLayerVO数组

                  400             BadRequest

                  401             Unauthorized

                  403             Forbidden

                  404             Not Found
