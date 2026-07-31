---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "识别规则接口"
operation_id: "UpdateSecurityRuleEnableStatus"
method: "PUT"
path: "/v1/{project_id}/security/data-classification/rule/switch-status/{id}"
risk_level: "write"
deprecated: false
source_pages: [3861, 3862, 3863, 3864, 3865]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.2.7 修改识别规则状态接口 - UpdateSecurityRuleEnableStatus

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3861 -->

## 功能介绍
              修改识别规则状态接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 3862 -->

## URI
              PUT /v1/{project_id}/security/data-classification/rule/switch-status/{id}

**表 12-138 路径参数**
               参数               是否必选             参数类型             描述

               project_id       是                String           项目ID，获取方法请参见项目ID
                                                                  和账号ID。

               id               是                String           识别规则id。

## 请求参数

**表 12-139 请求 Header 参数**
               参数               是否必选             参数类型             描述

               workspace        是                String           工作空间ID，获取方法请参见实
                                                                  例ID和工作空间ID。

               X-Auth-Token     是                String           IAM Token，通过调用IAM服务
                                                                  获取用户Token接口获取（响应
                                                                  消息头中X-Subject-Token的
                                                                  值）使用Token认证时必选。

**表 12-140 请求 Body 参数**
               参数               是否必选             参数类型             描述

               enable           否                Boolean          是否开启识别规则。

## 响应参数
              状态码：200

**表 12-141 响应 Body 参数**
               参数                   参数类型                   描述

               rule_id              String                 识别规则id。

               rule_name            String                 识别规则名称。

               enabled              Boolean                识别规则是否开启。

              状态码：400

<!-- PDF page 3863 -->

**表 12-142 响应 Body 参数**
                  参数                        参数类型                      描述

                  error_code                String                    错误码。

                  error_msg                 String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-classification/rule/switch-status/
              8a9480a58b0d64a1018b137553670006

              {
                  "enable" : true
              }

## 响应示例
              状态码：200
              ok
              {
                  "enabled" : true,
                  "rule_id" : "8a9480a58b0d64a1018b137553670006",
                  "rule_name" : "Special_Administrative_Region"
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

              public class UpdateSecurityRuleEnableStatusSolution {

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

<!-- PDF page 3864 -->

DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                          .withCredential(auth)
                          .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                          .build();
                    UpdateSecurityRuleEnableStatusRequest request = new UpdateSecurityRuleEnableStatusRequest();
                    request.withId("{id}");
                    DataClassificationRuleEnableDTO body = new DataClassificationRuleEnableDTO();
                    body.withEnable(true);
                    request.withBody(body);
                    try {
                       UpdateSecurityRuleEnableStatusResponse response =
              client.updateSecurityRuleEnableStatus(request);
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
                   request = UpdateSecurityRuleEnableStatusRequest()
                   request.id = "{id}"
                   request.body = DataClassificationRuleEnableDTO(
                      enable=True
                   )
                   response = client.update_security_rule_enable_status(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

<!-- PDF page 3865 -->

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
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.UpdateSecurityRuleEnableStatusRequest{}
                  request.Id = "{id}"
                  enableDataClassificationRuleEnableDto:= true
                  request.Body = &model.DataClassificationRuleEnableDto{
                      Enable: &enableDataClassificationRuleEnableDto,
                  }
                  response, err := client.UpdateSecurityRuleEnableStatus(request)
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

                  200            ok

                  400            Bad Request
