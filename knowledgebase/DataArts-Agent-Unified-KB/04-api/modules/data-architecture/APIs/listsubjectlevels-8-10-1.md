---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "主题层级接口"
operation_id: "ListSubjectLevels"
method: "GET"
path: "/v2/{project_id}/design/subject-levels"
risk_level: "read"
deprecated: false
source_pages: [1440, 1441, 1442, 1443, 1444, 1445, 1446, 1447]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.10.1 获取主题层级 - ListSubjectLevels

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1440 -->

## 功能介绍
              获取主题层级。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 1441 -->

●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/subject-levels

**表 8-587 路径参数**
               参数              是否必选             参数类型       描述

               project_id      是                String     项目ID，获取方法请参见项目ID
                                                           和账号ID。

**表 8-588 Query 参数**
               参数              是否必选             参数类型       描述

               limit           否                Integer    每页查询条数，即查询Y条数
                                                           据。默认值50，取值范围
                                                           [1,100]。

               offset          否                Integer    查询起始坐标，即跳过X条数
                                                           据，仅支持0或limit的整数倍，
                                                           不满足则向下取整，默认值0。

## 请求参数

**表 8-589 请求 Header 参数**
               参数              是否必选             参数类型       描述

               X-Auth-Token    是                String     IAM Token，通过调用IAM服务
                                                           获取用户Token接口获取（响应
                                                           消息头中X-Subject-Token的
                                                           值）
                                                           使用Token认证时必选。

               workspace       是                String     工作空间ID，获取方法请参见实
                                                           例ID和工作空间ID。

               X-Project-Id    否                String     项目ID，获取方法请参见项目ID
                                                           和账号ID。
                                                           多project场景采用AK/SK认证的
                                                           接口请求，则该字段必选。

<!-- PDF page 1442 -->

参数             是否必选              参数类型          描述

               Content-Type   否                 String        默认值：application/
                                                              json;charset=UTF-8
                                                              可选，有Body体的情况下必
                                                              选，没有Body体则无需填写和
                                                              校验。

## 响应参数
              状态码：200

**表 8-590 响应 Body 参数**

               参数                 参数类型                   描述

               data               data object            data，统一的返回结果的最外层数据结
                                                         构。

**表 8-591 data**

               参数                 参数类型                   描述

               value              Array of               value，统一的返回结果的外层数据结
                                  CatalogLevelVO         构。
                                  objects

**表 8-592 CatalogLevelVO**

               参数                 参数类型                   描述

               id                 String                 编号，ID字符串。

               level              Integer                层级。取值范围为1-7。

               name_ch            String                 中文名称。

               name_en            String                 英文名称。

              状态码：400

**表 8-593 响应 Body 参数**

               参数                 参数类型                   描述

               error_code         String                 错误码，如DS.6000，请求处理失败。

<!-- PDF page 1443 -->

参数                         参数类型                        描述

               error_msg                  String                      错误信息。

               data                       Object                      返回的数据信息。

              状态码：401

**表 8-594 响应 Body 参数**

               参数                         参数类型                        描述

               error_code                 String                      错误码，如DS.6000，请求处理失败。

               error_msg                  String                      错误信息。

               data                       Object                      返回的数据信息。

              状态码：403

**表 8-595 响应 Body 参数**

               参数                         参数类型                        描述

               error_code                 String                      错误码，如DS.6000，请求处理失败。

               error_msg                  String                      错误信息。

               data                       Object                      返回的数据信息。

              状态码：404

**表 8-596 响应 Body 参数**

               参数                         参数类型                        描述

               error_code                 String                      错误码，如DS.6000，请求处理失败。

               error_msg                  String                      错误信息。

               data                       Object                      返回的数据信息。

## 请求示例
              获取当前工作空间下，主题的层级信息。
              GET https://{endpoint}/v2/{project_id}/design/subject-levels

<!-- PDF page 1444 -->

## 响应示例
              状态码：200

              Success，返回层级列表。
              {
                  "data" : {
                    "value" : [ {
                      "id" : "1141755876370214912",
                      "level" : 7,
                      "name_ch" : "业务对象",
                      "name_en" : "Business Object"
                    }, {
                      "id" : "1141755876366020608",
                      "level" : 2,
                      "name_ch" : "主题域",
                      "name_en" : "Business Domain"
                    }, {
                      "id" : "1184953097022242816",
                      "level" : 3,
                      "name_ch" : "主题域L3",
                      "name_en" : "Business Domain L3"
                    }, {
                      "id" : "1184953097022242817",
                      "level" : 4,
                      "name_ch" : "主题域L4",
                      "name_en" : "Business Domain L4"
                    }, {
                      "id" : "1184953097022242818",
                      "level" : 5,
                      "name_ch" : "主题域L5",
                      "name_en" : "Business Domain L5"
                    }, {
                      "id" : "1184953097022242819",
                      "level" : 6,
                      "name_ch" : "主题域L6",
                      "name_en" : "Business Domain L6"
                    }, {
                      "id" : "1141755876357632000",
                      "level" : 1,
                      "name_ch" : "主题域分组",
                      "name_en" : "Business Domain Group"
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

<!-- PDF page 1445 -->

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
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ListSubjectLevelsSolution {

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
                      ListSubjectLevelsRequest request = new ListSubjectLevelsRequest();
                      try {
                         ListSubjectLevelsResponse response = client.listSubjectLevels(request);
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

<!-- PDF page 1446 -->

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
                     request = ListSubjectLevelsRequest()
                     response = client.list_subject_levels(request)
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

<!-- PDF page 1447 -->

dataartsstudio.DataArtsStudioClientBuilder().
                      WithRegion(region.ValueOf("<YOUR REGION>")).
                      WithCredential(auth).
                      Build())

                  request := &model.ListSubjectLevelsRequest{}
                  response, err := client.ListSubjectLevels(request)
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

                  200            Success，返回层级列表。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden

                  404            Not Found
