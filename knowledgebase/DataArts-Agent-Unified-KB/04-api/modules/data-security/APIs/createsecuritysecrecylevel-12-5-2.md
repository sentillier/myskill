---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据密级接口"
operation_id: "CreateSecuritySecrecyLevel"
method: "POST"
path: "/v1/{project_id}/security/data-classification/secrecy-level"
risk_level: "write"
deprecated: false
source_pages: [3926, 3927, 3928, 3929, 3930, 3931]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.5.2 创建数据密级 - CreateSecuritySecrecyLevel

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3926 -->

## 功能介绍
              创建数据密级。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/data-classification/secrecy-level

**表 12-202 路径参数**

                  参数                     是否必选       参数类型          描述

                  project_id             是          String        项目ID，获取方法请参见项目ID
                                                                  和账号ID。

<!-- PDF page 3927 -->

## 请求参数

**表 12-203 请求 Header 参数**

               参数                 是否必选          参数类型           描述

               workspace          是             String         工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

               X-Auth-Token       是             String         IAM Token，通过调用IAM服务
                                                               获取用户Token接口获取（响应
                                                               消息头中X-Subject-Token的
                                                               值）使用Token认证时必选。

**表 12-204 请求 Body 参数**

               参数                 是否必选          参数类型           描述

               name               否             String         数据密级名称。名称应该唯一，
                                                               只能由英文字母、数字、下划
                                                               线、汉字构成。

               description        否             String         数据密级描述。

## 响应参数
              状态码：200

**表 12-205 响应 Body 参数**

               参数                     参数类型               描述

               secrecy_level_id       String             数据密级id。

               secrecy_level_nam      String             数据密级名称。
               e

               secrecy_level_num      Integer            数据密级等级。
               ber

               description            String             数据密级描述。

               created_by             String             创建者。

               created_at             Long               创建时间。

               updated_by             String             更新者。

               updated_at             Long               更新时间。

               instance_id            String             DataArts实例ID。

<!-- PDF page 3928 -->

状态码：400

**表 12-206 响应 Body 参数**
                  参数                           参数类型                   描述

                  error_code                   String                 错误码。

                  error_msg                    String                 错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-classification/secrecy-level

              {
                  "name" : "test_secrecy_level",
                  "description" : "test secrecy level"
              }

## 响应示例
              状态码：200
              OK
              {
                  "created_at" : 1668998595733,
                  "created_by" : "ei_dayu_xxxxxx_01",
                  "description" : "test secrecy level",
                  "instance_id" : "ff1b509366614b23a51866233c696501",
                  "secrecy_level_id" : "8a948095841c87e90184980d01a20000",
                  "secrecy_level_name" : "test_secrecy_level",
                  "secrecy_level_number" : 1,
                  "updated_at" : 1709558070704,
                  "updated_by" : "ei_dayu_xxxxxx_01"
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

              public class CreateSecuritySecrecyLevelSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running

<!-- PDF page 3929 -->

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
                      CreateSecuritySecrecyLevelRequest request = new CreateSecuritySecrecyLevelRequest();
                      CreateSecrecyLevelDTO body = new CreateSecrecyLevelDTO();
                      body.withDescription("test secrecy level");
                      body.withName("test_secrecy_level");
                      request.withBody(body);
                      try {
                         CreateSecuritySecrecyLevelResponse response = client.createSecuritySecrecyLevel(request);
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
                     request = CreateSecuritySecrecyLevelRequest()
                     request.body = CreateSecrecyLevelDTO(
                        description="test secrecy level",
                        name="test_secrecy_level"
                     )

<!-- PDF page 3930 -->

response = client.create_security_secrecy_level(request)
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
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.CreateSecuritySecrecyLevelRequest{}
                  descriptionCreateSecrecyLevelDto:= "test secrecy level"
                  nameCreateSecrecyLevelDto:= "test_secrecy_level"
                  request.Body = &model.CreateSecrecyLevelDto{
                      Description: &descriptionCreateSecrecyLevelDto,
                      Name: &nameCreateSecrecyLevelDto,
                  }
                  response, err := client.CreateSecuritySecrecyLevel(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 3931 -->

## 状态码
               状态码          描述

               200          OK

               400          Bad Request
