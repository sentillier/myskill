---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "API管理接口"
operation_id: "PublishApiToInstance"
method: "POST"
path: "/v1/{project_id}/service/apis/{api_id}/instances/{instance_id}/publish"
risk_level: "write"
deprecated: false
source_pages: [3422, 3423, 3424, 3425, 3426, 3427]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.1.6 发布API - PublishApiToInstance

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3422 -->

## 功能介绍
              发布API。API只有发布后，才能够被调用。API发布时，可以将API发送至指定网关。

              ●   共享版，必须发送至API网关共享版。
              ●   专享版，可以依据自身需要，选择将API发送至API网关专享版、ROMA-APIC、或
                  不发布网关。
                     说明
              发布请求的发起者若非审核人，需要API的审核人完成申请的审核。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/service/apis/{api_id}/instances/{instance_id}/publish

**表 11-53 路径参数**

               参数              是否必选             参数类型             描述

               project_id      是                String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               api_id          是                String           API编号。

<!-- PDF page 3423 -->

参数              是否必选       参数类型     描述

               instance_id     是          String   集群ID编号。

## 请求参数

**表 11-54 请求 Header 参数**

               参数              是否必选       参数类型     描述

               X-Auth-Token    是          String   用户Token，使用Token认证时
                                                   必选。通过调用IAM服务的“获
                                                   取用户Token”接口获取响应消
                                                   息头中X-Subject-Token的值。

               workspace       是          String   工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

               Dlm-Type        否          String   数据服务的版本类型，指定
                                                   SHARED共享版或EXCLUSIVE专
                                                   享版。

               Content-Type    是          String   消息体的类型（格式），有
                                                   Body体的情况下必选，没有
                                                   Body体无需填写。如果请求消
                                                   息体中含有中文字符，则需要通
                                                   过charset=utf8指定中文字符
                                                   集，例如取值为：application/
                                                   json;charset=utf8。

**表 11-55 请求 Body 参数**

               参数              是否必选       参数类型     描述

               apig_type       否          String   网关类型。
                                                   枚举值：
                                                   ● APIG：APIG类型网关
                                                   ● APIGW：APIGW类型网关
                                                   ● ROMA_APIC：ROMA类型网
                                                     关

               apig_instance   否          String   网关实例id。
               _id

               group_id_in_a   否          String   网关分组id。
               pig

               roma_app_id     否          String   roma网关集成应用id。

<!-- PDF page 3424 -->

## 响应参数
              状态码：204
              操作API成功。
              状态码：400

**表 11-56 响应 Body 参数**
                  参数                      参数类型                        描述

                  error_code              String                      错误码。

                  error_msg               String                      错误描述。

## 请求示例
              发布ID为760715eb1bfce0c575abab3be3bd41e6的API到集群。
              /v1/0833a5737480d53b2f250010d01a7b88/service/apis/760715eb1bfce0c575abab3be3bd41e6/instances/
              21398ikjdsjd9087122d4e/publish

              {
                  "apig_type" : "APIG",
                  "apig_instance_id" : "APIG",
                  "group_id_in_apig" : "c4ba07ad2ae14015921c36aa4136e14c"
              }

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

## Java
              发布ID为760715eb1bfce0c575abab3be3bd41e6的API到集群。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class PublishApiToInstanceSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running

<!-- PDF page 3425 -->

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
                      PublishApiToInstanceRequest request = new PublishApiToInstanceRequest();
                      request.withApiId("{api_id}");
                      request.withInstanceId("{instance_id}");
                      GatewayDTO body = new GatewayDTO();
                      body.withGroupIdInApig("c4ba07ad2ae14015921c36aa4136e14c");
                      body.withApigInstanceId("APIG");
                      body.withApigType(GatewayDTO.ApigTypeEnum.fromValue("APIG"));
                      request.withBody(body);
                      try {
                         PublishApiToInstanceResponse response = client.publishApiToInstance(request);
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
              发布ID为760715eb1bfce0c575abab3be3bd41e6的API到集群。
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

<!-- PDF page 3426 -->

request = PublishApiToInstanceRequest()
                   request.api_id = "{api_id}"
                   request.instance_id = "{instance_id}"
                   request.body = GatewayDTO(
                      group_id_in_apig="c4ba07ad2ae14015921c36aa4136e14c",
                      apig_instance_id="APIG",
                      apig_type="APIG"
                   )
                   response = client.publish_api_to_instance(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              发布ID为760715eb1bfce0c575abab3be3bd41e6的API到集群。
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

                request := &model.PublishApiToInstanceRequest{}
                request.ApiId = "{api_id}"
                request.InstanceId = "{instance_id}"
                groupIdInApigGatewayDto:= "c4ba07ad2ae14015921c36aa4136e14c"
                apigInstanceIdGatewayDto:= "APIG"
                apigTypeGatewayDto:= model.GetGatewayDtoApigTypeEnum().APIG
                request.Body = &model.GatewayDto{
                    GroupIdInApig: &groupIdInApigGatewayDto,
                    ApigInstanceId: &apigInstanceIdGatewayDto,
                    ApigType: &apigTypeGatewayDto,
                }
                response, err := client.PublishApiToInstance(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)

<!-- PDF page 3427 -->

}
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码        描述

                  204        操作API成功。

                  400        BadRequest。
