---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "原子指标接口"
operation_id: "DeleteDesignAtomicIndex"
method: "DELETE"
path: "/v2/{project_id}/design/atomic-indexs"
risk_level: "write"
deprecated: false
source_pages: [1556, 1557, 1558, 1559, 1560, 1561, 1562]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.12.4 删除原子指标 - DeleteDesignAtomicIndex

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1556 -->

## 功能介绍
              批量删除原子指标。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              DELETE /v2/{project_id}/design/atomic-indexs

**表 8-682 路径参数**

               参数              是否必选            参数类型          描述

               project_id      是               String        项目ID，获取方法请参见项目ID
                                                             和账号ID。

## 请求参数

**表 8-683 请求 Header 参数**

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

<!-- PDF page 1557 -->

参数             是否必选              参数类型            描述

               Content-Type   否                 String          默认值：application/
                                                                json;charset=UTF-8
                                                                可选，有Body体的情况下必
                                                                选，没有Body体则无需填写和
                                                                校验。

**表 8-684 请求 Body 参数**
               参数             是否必选              参数类型            描述

               ids            是                 Array of        ID列表，ID字符串。
                                                strings

               del_types      否                 String          删除类型。
                                                                枚举值：
                                                                ● PHYSICAL_TABLE: 是否删除
                                                                  数据库物理表，只针对能物
                                                                  化的表生效（配置此值则表
                                                                  示删除）

## 响应参数
              状态码：200

**表 8-685 响应 Body 参数**
               参数                 参数类型                     描述

               data               data object              删除的最终返回结果，返回成功删除的
                                                           对象个数。

**表 8-686 data**
               参数                 参数类型                     描述

               value              Integer                  成功删除的对象个数

              状态码：400

<!-- PDF page 1558 -->

**表 8-687 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

              状态码：401

**表 8-688 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

              状态码：403

**表 8-689 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

## 请求示例
              根据传入的参数，删除原子指标，只支持删除状态为草稿、已下线、已驳回的原子指
              标。
              DELETE https://{endpoint}/v2/{project_id}/design/atomic-indexs

              {
                  "ids" : [ "1227990857618227200" ]
              }

## 响应示例
              状态码：200

              Success，返回data数据是删除个数。

<!-- PDF page 1559 -->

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
              根据传入的参数，删除原子指标，只支持删除状态为草稿、已下线、已驳回的原子指
              标。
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

              public class DeleteDesignAtomicIndexSolution {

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

<!-- PDF page 1560 -->

.withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                             .withCredential(auth)
                             .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                             .build();
                      DeleteDesignAtomicIndexRequest request = new DeleteDesignAtomicIndexRequest();
                      IdsParam body = new IdsParam();
                      List<String> listbodyIds = new ArrayList<>();
                      listbodyIds.add("1227990857618227200");
                      body.withIds(listbodyIds);
                      request.withBody(body);
                      try {
                          DeleteDesignAtomicIndexResponse response = client.deleteDesignAtomicIndex(request);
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
              根据传入的参数，删除原子指标，只支持删除状态为草稿、已下线、已驳回的原子指
              标。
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
                     request = DeleteDesignAtomicIndexRequest()
                     listIdsbody = [
                         "1227990857618227200"
                     ]
                     request.body = IdsParam(
                         ids=listIdsbody
                     )

<!-- PDF page 1561 -->

response = client.delete_design_atomic_index(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              根据传入的参数，删除原子指标，只支持删除状态为草稿、已下线、已驳回的原子指
              标。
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

                  request := &model.DeleteDesignAtomicIndexRequest{}
                  var listIdsbody = []string{
                      "1227990857618227200",
                  }
                  request.Body = &model.IdsParam{
                      Ids: listIdsbody,
                  }
                  response, err := client.DeleteDesignAtomicIndex(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 1562 -->

## 状态码
               状态码          描述

               200          Success，返回data数据是删除个数。

               400          BadRequest

               401          Unauthorized

               403          Forbidden
