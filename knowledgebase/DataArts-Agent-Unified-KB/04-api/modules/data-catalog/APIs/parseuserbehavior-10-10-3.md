---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "ParseUserBehavior"
method: "POST"
path: "/v3/{project_id}/datamap/uba"
risk_level: "write"
deprecated: false
source_pages: [3216, 3217, 3218, 3219, 3220, 3221, 3222, 3223]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.3 用户行为分析(邀测) - ParseUserBehavior

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3216 -->

## 功能介绍
              用户行为分析，该接口功能处于邀测阶段，后续将随功能公测将逐步开放。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 3217 -->

●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v3/{project_id}/datamap/uba

**表 10-310 路径参数**

               参数             是否必选           参数类型         描述

               project_id     是              String       项目ID，获取方法请参见项目ID
                                                          和账号ID。

## 请求参数

**表 10-311 请求 Header 参数**

               参数             是否必选           参数类型         描述

               X-Auth-Token   是              String       用户Token，使用Token认证时
                                                          必选。通过调用IAM服务的“获
                                                          取用户Token”接口获取响应消
                                                          息头中X-Subject-Token的值。

               instance       是              String       实例ID，获取方法请参见实例ID
                                                          和工作空间ID。

**表 10-312 请求 Body 参数**

               参数             是否必选           参数类型         描述

               event          是              String       事件名称。枚举值：
                                                          ● catalog_search_click_entity
                                                            查看详情
                                                          ● search_catalog 搜索资产

               params         是              Array of     事件参数。
                                             EventParam
                                             objects

**表 10-313 EventParam**

               参数             是否必选           参数类型         描述

               guid           否              String       资产guid。

<!-- PDF page 3218 -->

参数               是否必选           参数类型          描述

               type_name        否              String        资产类型。

               model_id         否              String        模块id。

               property_nam     否              String        参数名称。
               e

               property_valu    否              String        参数值。
               e

               query            否              String        搜索框输入。

               filter           否              DataMapFilt   查询过滤条件。
                                               erCriteria
                                               object

               guid_list        否              Array of      guid列表。
                                               strings

               trace_id         否              String        跟踪id。

               source_trace_i   否              String        源跟踪id。
               d

               metadata_typ     否              String        资产类型。
               e_name

               super_type_na    否              String        资产父类类型。
               mes

               workspace_ids    否              Array of      空间列表。
                                               strings

**表 10-314 DataMapFilterCriteria**
               参数               是否必选           参数类型          描述

               attribute        否              String        过滤属性维度。枚举值：
                                                             ● base.DataAsset.sourceType
                                                               数据源类型
                                                             ● typeName 数据类型
                                                             ● classifications.name 分类
                                                             ● tags.name 标签
                                                             ● securityLevel.name 密级
                                                             ● workspaceId 空间

<!-- PDF page 3219 -->

参数           是否必选         参数类型            描述

               operator     否            String          操作标识符。枚举值：
                                                         ● LT 小于
                                                         ● GT 大于
                                                         ● LTE 小于等于
                                                         ● GTE 大于等于
                                                         ● EQ 相等
                                                         ● NEQ 不相等
                                                         ● IN 在列表中
                                                         ● LIKE 任意模糊匹配
                                                         ● STARTS_WITH 起始相同匹配
                                                         ● ENDS_WITH 结束相同匹配
                                                         ● CONTAINS 包含
                                                         ● CONTAINS_ANY 包含任意
                                                         ● CONTAINS_ALL 包含所有
                                                         ● IS_NULL 为空
                                                         ● NOT_NULL 不为空

               value        否            Array of        属性过滤值，根据attribute变
                                         strings         化。如attribute为数据源：
                                                         base.DataAsset.sourceType，
                                                         则值可为["dws", "hive"]。

               condition    否            String          条件拼接准则。枚举值：
                                                         ● OR 或者
                                                         ● AND 并且

               criterion    否            Array of        条件准则。
                                         DataMapFilt
                                         erCriteria
                                         objects

## 响应参数
              状态码：200

              OK。

              状态码：400

**表 10-315 响应 Body 参数**

               参数               参数类型                描述

               error_code       String              错误码。

<!-- PDF page 3220 -->

参数             参数类型      描述

               error_msg      String    错误描述。

              状态码：401

**表 10-316 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：403

**表 10-317 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：404

**表 10-318 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：500

**表 10-319 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

<!-- PDF page 3221 -->

## 请求示例
              {
                  "event" : "catalog_search_click_entity",
                  "params" : [ {
                   "query" : "",
                   "guid" : "8050ccb6-14bc-48ea-8984-7dc661e9a2a9"
                  }]
              }

## 响应示例
              无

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

              public class ParseUserBehaviorSolution {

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
                     ParseUserBehaviorRequest request = new ParseUserBehaviorRequest();
                     try {
                        ParseUserBehaviorResponse response = client.parseUserBehavior(request);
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

<!-- PDF page 3222 -->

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
                     .with_credentials(credentials) \
                     .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = ParseUserBehaviorRequest()
                     response = client.parse_user_behavior(request)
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

<!-- PDF page 3223 -->

client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ParseUserBehaviorRequest{}
                  response, err := client.ParseUserBehavior(request)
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

                  200            OK。

                  400            BadRequest。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found。

                  500            InternalServerError。
