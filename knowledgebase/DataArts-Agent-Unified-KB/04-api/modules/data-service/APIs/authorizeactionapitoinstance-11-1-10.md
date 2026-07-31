---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "API管理接口"
operation_id: "AuthorizeActionApiToInstance"
method: "POST"
path: "/v1/{project_id}/service/apis/authorize/action"
risk_level: "write"
deprecated: false
source_pages: [3443, 3444, 3445, 3446, 3447, 3448, 3449]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.1.10 API授权操作(授权/取消授权/申请/续约) - AuthorizeActionApiToInstance

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3443 -->

## 功能介绍
              ●      API主动授权： API审核人可发起，API主动授权成功后，在有效期内，APP即可访
                     问该API。API授权包含授权和续约两部分功能。
                     –    授权：授权会给予APP在有效期内访问API的权利。
                     –    续约：续约会更新授权有效期，仅支持延长有效期，不能减少。
              ●      API解除授权： API审核人可发起，解除API对APP的授权关系。解除授权后，APP
                     将不再能够调用该API。API解除已授权的APP关系，需要为APP预留至少2天的准
                     备时间。
              ●      APP解除授权： APP所有者可发起，解除API对APP的授权关系。解除授权后，
                     APP将不再能够调用该API。APP解除自己的授权关系，无需预留准备时间。
              ●      APP申请授权： APP所有者可发起，APP申请API后，待API的审核人完成审核，
                     APP即可访问该API。授权会给予APP在有效期内访问API的权利，需要API审核。

<!-- PDF page 3444 -->

●   APP申请续约： APP所有者可发起，续约会更新授权有效期，仅支持延长有效
                  期，不能减少，需要API审核。

                   说明

              ● 申请自己的API推荐采用API主动授权/续约，无需审核。
              ● 自己的应用推荐采用APP解除授权，无需预留准备时间。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/service/apis/authorize/action

**表 11-73 路径参数**

               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 11-74 请求 Header 参数**

               参数              是否必选             参数类型            描述

               X-Auth-Token    是                String          用户Token，使用Token认证时
                                                                必选。通过调用IAM服务的“获
                                                                取用户Token”接口获取响应消
                                                                息头中X-Subject-Token的值。

               workspace       是                String          工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               Dlm-Type        否                String          数据服务的版本类型，指定
                                                                SHARED共享版或EXCLUSIVE专
                                                                享版。

<!-- PDF page 3445 -->

参数             是否必选         参数类型          描述

               Content-Type   是            String        消息体的类型（格式），有
                                                         Body体的情况下必选，没有
                                                         Body体无需填写。如果请求消
                                                         息体中含有中文字符，则需要通
                                                         过charset=utf8指定中文字符
                                                         集，例如取值为：application/
                                                         json;charset=utf8。

**表 11-75 请求 Body 参数**

               参数             是否必选         参数类型          描述

               api_id         否            String        API编号。

               instance_id    否            String        集群ID编号。

               app_id         否            String        APP编号。

               apply_type     否            String        申请类型。
                                                         枚举值：
                                                         ● APPLY_TYPE_AUTHORIZE：
                                                           API主动授权
                                                         ● APPLY_TYPE_API_CANCEL_A
                                                           UTHORIZE：API取消授权
                                                         ● APPLY_TYPE_APP_CANCEL_
                                                           AUTHORIZE：APP取消授权
                                                         ● APPLY_TYPE_APPLY：审核
                                                           API
                                                         ● APPLY_TYPE_RENEW：续约
                                                           API

               time           否            String        截止时间。

## 响应参数
              状态码：204

              操作API成功。

              状态码：400

**表 11-76 响应 Body 参数**

               参数                 参数类型              描述

               error_code         String            错误码。

<!-- PDF page 3446 -->

参数                       参数类型                       描述

                  error_msg                String                     错误描述。

## 请求示例
              API主动授权/API解除授权/APP解除授权/APP申请授权/APP申请续约。
              /v1/0833a5737480d53b2f250010d01a7b88/service/apis/authorize/action

              {
                  "api_id" : "47046fe7830c1be77cb0dc23bd86afa5",
                  "instance_id" : "21398ikjdsjd9087122d4e",
                  "app_id" : "908489209a320df61607355c57c82882",
                  "apply_type" : "APPLY_TYPE_AUTHORIZE",
                  "time" : "2021-01-01T10:00:00.000Z"
              }

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

## Java
              API主动授权/API解除授权/APP解除授权/APP申请授权/APP申请续约。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class AuthorizeActionApiToInstanceSolution {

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

<!-- PDF page 3447 -->

.withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                        .build();
                   AuthorizeActionApiToInstanceRequest request = new AuthorizeActionApiToInstanceRequest();
                   ApiParaForAuthToInstance body = new ApiParaForAuthToInstance();
                   body.withTime("2021-01-01T10:00:00.000Z");

              body.withApplyType(ApiParaForAuthToInstance.ApplyTypeEnum.fromValue("APPLY_TYPE_AUTHORIZE"));
                   body.withAppId("908489209a320df61607355c57c82882");
                   body.withInstanceId("21398ikjdsjd9087122d4e");
                   body.withApiId("47046fe7830c1be77cb0dc23bd86afa5");
                   request.withBody(body);
                   try {
                      AuthorizeActionApiToInstanceResponse response = client.authorizeActionApiToInstance(request);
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
              API主动授权/API解除授权/APP解除授权/APP申请授权/APP申请续约。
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
                   request = AuthorizeActionApiToInstanceRequest()
                   request.body = ApiParaForAuthToInstance(
                      time="2021-01-01T10:00:00.000Z",
                      apply_type="APPLY_TYPE_AUTHORIZE",
                      app_id="908489209a320df61607355c57c82882",
                      instance_id="21398ikjdsjd9087122d4e",
                      api_id="47046fe7830c1be77cb0dc23bd86afa5"
                   )
                   response = client.authorize_action_api_to_instance(request)
                   print(response)
                except exceptions.ClientRequestException as e:

<!-- PDF page 3448 -->

print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              API主动授权/API解除授权/APP解除授权/APP申请授权/APP申请续约。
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

                request := &model.AuthorizeActionApiToInstanceRequest{}
                timeApiParaForAuthToInstance:= "2021-01-01T10:00:00.000Z"
                applyTypeApiParaForAuthToInstance:=
              model.GetApiParaForAuthToInstanceApplyTypeEnum().APPLY_TYPE_AUTHORIZE
                appIdApiParaForAuthToInstance:= "908489209a320df61607355c57c82882"
                instanceIdApiParaForAuthToInstance:= "21398ikjdsjd9087122d4e"
                apiIdApiParaForAuthToInstance:= "47046fe7830c1be77cb0dc23bd86afa5"
                request.Body = &model.ApiParaForAuthToInstance{
                    Time: &timeApiParaForAuthToInstance,
                    ApplyType: &applyTypeApiParaForAuthToInstance,
                    AppId: &appIdApiParaForAuthToInstance,
                    InstanceId: &instanceIdApiParaForAuthToInstance,
                    ApiId: &apiIdApiParaForAuthToInstance,
                }
                response, err := client.AuthorizeActionApiToInstance(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)
                }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 3449 -->

## 状态码
               状态码          描述

               204          操作API成功。

               400          BadRequest。
