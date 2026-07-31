---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "数据标准接口"
operation_id: "ResetLinkAttributeAndStandard"
method: "PUT"
path: "/v2/{project_id}/design/standards/attribute"
risk_level: "write"
deprecated: false
source_pages: [967, 968, 969, 970, 971, 972, 973, 974, 975]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.3.6 关联属性与数据标准 - ResetLinkAttributeAndStandard

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 967 -->

## 功能介绍
              关联属性与数据标准。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 968 -->

●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/design/standards/attribute

**表 8-122 路径参数**

               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 8-123 请求 Header 参数**

               参数              是否必选            参数类型             描述

               X-Auth-Token    是               String           IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值）
                                                                使用Token认证时必选。

               workspace       是               String           工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               X-Project-Id    否               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。
                                                                多project场景采用AK/SK认证的
                                                                接口请求，则该字段必选。

               Content-Type    否               String           默认值：application/
                                                                json;charset=UTF-8
                                                                可选，有Body体的情况下必
                                                                选，没有Body体则无需填写和
                                                                校验。

**表 8-124 请求 Body 参数**

               参数              是否必选            参数类型             描述

               ids             是               Array of         属性ID列表，ID字符串。
                                               strings

               stand_row_id    是               String           关联的数据标准的ID，ID字符
                                                                串。

<!-- PDF page 969 -->

参数             是否必选              参数类型          描述

               table_id       是                 String        表ID，ID字符串。

               biz_type       是                 String        表类型，默认是
                                                              TABLE_MODEL。
                                                              枚举值：
                                                              ● TABLE_MODEL: 关系模型
                                                                （逻辑模型/物理模型）
                                                              ● AGGREGATION_LOGIC_TAB
                                                                LE: 汇总表
                                                              ● FACT_LOGIC_TABLE: 事实表
                                                              ● DIMENSION: 维度
                                                              ● DIMENSION_LOGIC_TABLE:
                                                                维度表

## 响应参数
              状态码：200

**表 8-125 响应 Body 参数**
               参数                 参数类型                   描述

               data               data object            data，统一的返回结果的最外层数据结
                                                         构。

**表 8-126 data**
               参数                 参数类型                   描述

               value              LinkAttributeAnd       属性ID列表。
                                  ElementVO
                                  object

**表 8-127 LinkAttributeAndElementVO**
               参数                 参数类型                   描述

               ids                Array of strings       属性ID列表，ID字符串。

               stand_row_id       String                 关联的数据标准的ID，ID字符串。

               table_id           String                 表ID，ID字符串。

<!-- PDF page 970 -->

参数             参数类型      描述

               biz_type       String    表类型，默认是TABLE_MODEL。
                                        枚举值：
                                        ● TABLE_MODEL: 关系模型（逻辑模
                                          型/物理模型）
                                        ● AGGREGATION_LOGIC_TABLE: 汇总
                                          表
                                        ● FACT_LOGIC_TABLE: 事实表
                                        ● DIMENSION: 维度
                                        ● DIMENSION_LOGIC_TABLE: 维度表

              状态码：400

**表 8-128 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：401

**表 8-129 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：403

**表 8-130 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

<!-- PDF page 971 -->

参数                          参数类型                   描述

                  data                        Object                 返回的数据信息。

              状态码：404

**表 8-131 响应 Body 参数**
                  参数                          参数类型                   描述

                  error_code                  String                 错误码，如DS.6000，请求处理失败。

                  error_msg                   String                 错误信息。

                  data                        Object                 返回的数据信息。

## 请求示例
              根据请求参数，将表的属性与数据标准关联。
              PUT https://{endpoint}/v2/{project_id}/design/standards/attribute

              {
                  "ids" : [ "1229920251374923780" ],
                  "stand_row_id" : "1169318364674498561",
                  "table_id" : "1229920251379118081",
                  "biz_type" : "TABLE_MODEL"
              }

## 响应示例
              状态码：200
              Success
              {
                  "data" : {
                    "value" : {
                      "ids" : [ "1229920251374923780" ],
                      "stand_row_id" : "1169318364674498561",
                      "table_id" : "1229920251379118081",
                      "biz_type" : "TABLE_MODEL"
                    }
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

<!-- PDF page 972 -->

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
              根据请求参数，将表的属性与数据标准关联。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class ResetLinkAttributeAndStandardSolution {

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
                      ResetLinkAttributeAndStandardRequest request = new ResetLinkAttributeAndStandardRequest();

<!-- PDF page 973 -->

LinkAttributeAndElementVO body = new LinkAttributeAndElementVO();
                      List<String> listbodyIds = new ArrayList<>();
                      listbodyIds.add("1229920251374923780");
                      body.withBizType(LinkAttributeAndElementVO.BizTypeEnum.fromValue("TABLE_MODEL"));
                      body.withTableId("1229920251379118081");
                      body.withStandRowId("1169318364674498561");
                      body.withIds(listbodyIds);
                      request.withBody(body);
                      try {
                          ResetLinkAttributeAndStandardResponse response = client.resetLinkAttributeAndStandard(request);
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
              根据请求参数，将表的属性与数据标准关联。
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
                     request = ResetLinkAttributeAndStandardRequest()
                     listIdsbody = [
                         "1229920251374923780"
                     ]
                     request.body = LinkAttributeAndElementVO(
                         biz_type="TABLE_MODEL",
                         table_id="1229920251379118081",
                         stand_row_id="1169318364674498561",
                         ids=listIdsbody
                     )
                     response = client.reset_link_attribute_and_standard(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)

<!-- PDF page 974 -->

print(e.request_id)
                    print(e.error_code)
                    print(e.error_msg)

## Go
              根据请求参数，将表的属性与数据标准关联。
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

                  request := &model.ResetLinkAttributeAndStandardRequest{}
                  var listIdsbody = []string{
                      "1229920251374923780",
                  }
                  request.Body = &model.LinkAttributeAndElementVo{
                      BizType: model.GetLinkAttributeAndElementVoBizTypeEnum().TABLE_MODEL,
                      TableId: "1229920251379118081",
                      StandRowId: "1169318364674498561",
                      Ids: listIdsbody,
                  }
                  response, err := client.ResetLinkAttributeAndStandard(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 975 -->

## 状态码
               状态码          描述

               200          Success

               400          BadRequest

               401          Unauthorized

               403          Forbidden

               404          Not Found
