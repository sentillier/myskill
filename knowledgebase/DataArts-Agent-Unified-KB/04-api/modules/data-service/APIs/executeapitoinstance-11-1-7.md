---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "API管理接口"
operation_id: "ExecuteApiToInstance"
method: "POST"
path: "/v1/{project_id}/service/apis/{api_id}/instances/{instance_id}/action"
risk_level: "write"
deprecated: false
source_pages: [3427, 3428, 3429, 3430, 3431, 3432]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.1.7 API操作(下线/停用/恢复) - ExecuteApiToInstance

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3427 -->

## 功能介绍
              ●       下线API。将已发布的API下线。下线后，所有授权关系都会被解除，API将无法再
                      被调用。
              ●       停用API。将已发布的API临时下线。下线后，授权关系会保留，停用期间API将无
                      法再被调用。
              ●       恢复API。将已停用的API恢复使用。恢复后， API重新提供调用。
                        说明

              ● 恢复请求的发起者若非审核人，需要API的审核人完成申请的审核。
              ● 下线/停用请求的发起者，必须为API的审核人。
              ● 下线/停用功能需要为已授权的应用预留充分的准备时间，需至少提前2天发起请求。若需要立即
                执行下线/停用，需要发起请求后，无有效的授权应用或是有效的授权应用均处理完消息（立即执
                行，或定期后完成执行）。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/service/apis/{api_id}/instances/{instance_id}/action

<!-- PDF page 3428 -->

**表 11-57 路径参数**

               参数             是否必选       参数类型     描述

               project_id     是          String   项目ID，获取方法请参见项目ID
                                                  和账号ID。

               api_id         是          String   API编号。

               instance_id    是          String   集群ID编号。

## 请求参数

**表 11-58 请求 Header 参数**

               参数             是否必选       参数类型     描述

               X-Auth-Token   是          String   用户Token，使用Token认证时
                                                  必选。通过调用IAM服务的“获
                                                  取用户Token”接口获取响应消
                                                  息头中X-Subject-Token的值。

               workspace      是          String   工作空间ID，获取方法请参见实
                                                  例ID和工作空间ID。

               Dlm-Type       否          String   数据服务的版本类型，指定
                                                  SHARED共享版或EXCLUSIVE专
                                                  享版。

               Content-Type   是          String   消息体的类型（格式），有
                                                  Body体的情况下必选，没有
                                                  Body体无需填写。如果请求消
                                                  息体中含有中文字符，则需要通
                                                  过charset=utf8指定中文字符
                                                  集，例如取值为：application/
                                                  json;charset=utf8。

**表 11-59 请求 Body 参数**

               参数             是否必选       参数类型     描述

               time           否          String   截止时间。

               action         否          String   操作类型。
                                                  枚举值：
                                                  ● UNPUBLISH：取消发布
                                                  ● STOP：停用
                                                  ● RECOVER：恢复

<!-- PDF page 3429 -->

## 响应参数
              状态码：204
              操作API成功。
              状态码：400

**表 11-60 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

## 请求示例
              下线/停用/恢复ID为51159105c7838353d2834181d978af50指定的集群上ID为
              760715eb1bfce0c575abab3be3bd41e6的API。
              /v1/0833a5737480d53b2f250010d01a7b88/service/apis/760715eb1bfce0c575abab3be3bd41e6/instances/
              51159105c7838353d2834181d978af50/action

              {
                  "action" : "UNPUBLISH",
                  "time" : "2022-03-25T10:00:00.000Z"
              }

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

## Java
              下线/停用/恢复ID为51159105c7838353d2834181d978af50指定的集群上ID为
              760715eb1bfce0c575abab3be3bd41e6的API。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ExecuteApiToInstanceSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or

<!-- PDF page 3430 -->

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
                      ExecuteApiToInstanceRequest request = new ExecuteApiToInstanceRequest();
                      request.withApiId("{api_id}");
                      request.withInstanceId("{instance_id}");
                      ApiActionDTO body = new ApiActionDTO();
                      body.withAction(ApiActionDTO.ActionEnum.fromValue("UNPUBLISH"));
                      body.withTime("2022-03-25T10:00:00.000Z");
                      request.withBody(body);
                      try {
                         ExecuteApiToInstanceResponse response = client.executeApiToInstance(request);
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
              下线/停用/恢复ID为51159105c7838353d2834181d978af50指定的集群上ID为
              760715eb1bfce0c575abab3be3bd41e6的API。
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

<!-- PDF page 3431 -->

try:
                   request = ExecuteApiToInstanceRequest()
                   request.api_id = "{api_id}"
                   request.instance_id = "{instance_id}"
                   request.body = ApiActionDTO(
                      action="UNPUBLISH",
                      time="2022-03-25T10:00:00.000Z"
                   )
                   response = client.execute_api_to_instance(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              下线/停用/恢复ID为51159105c7838353d2834181d978af50指定的集群上ID为
              760715eb1bfce0c575abab3be3bd41e6的API。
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

                request := &model.ExecuteApiToInstanceRequest{}
                request.ApiId = "{api_id}"
                request.InstanceId = "{instance_id}"
                actionApiActionDto:= model.GetApiActionDtoActionEnum().UNPUBLISH
                timeApiActionDto:= "2022-03-25T10:00:00.000Z"
                request.Body = &model.ApiActionDto{
                    Action: &actionApiActionDto,
                    Time: &timeApiActionDto,
                }
                response, err := client.ExecuteApiToInstance(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)

<!-- PDF page 3432 -->

}
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码          描述

                  204          操作API成功。

                  400          BadRequest。
