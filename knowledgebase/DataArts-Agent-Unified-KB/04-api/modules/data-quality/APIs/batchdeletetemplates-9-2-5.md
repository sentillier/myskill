---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "规则模板接口"
operation_id: "BatchDeleteTemplates"
method: "POST"
path: "/v2/{project_id}/quality/rule-templates/batch-delete"
risk_level: "write"
deprecated: false
source_pages: [2916, 2917, 2918, 2919, 2920, 2921]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.2.5 批量删除规则模板 - BatchDeleteTemplates

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2916 -->

## 功能介绍
              批量删除规则模板。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 2917 -->

## URI
              POST /v2/{project_id}/quality/rule-templates/batch-delete

**表 9-33 路径参数**
               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 9-34 请求 Header 参数**
               参数              是否必选            参数类型             描述

               workspace       是               String           DataArts Studio工作空间ID，
                                                                获取方法请参见实例ID和工作空
                                                                间ID。

               X-Auth-Token    是               String           IAM Token，Token获取请参见
                                                                认证鉴权。

**表 9-35 请求 Body 参数**
               参数              是否必选            参数类型             描述

               ids             否               Array of longs   模板ID列表。

## 响应参数
              状态码：200
              Success
              状态码：400

**表 9-36 响应 Body 参数**
               参数                  参数类型                 描述

               error_code          String               错误码，如DQC.0000表示请求处理成
                                                        功。

               error_msg           String               错误信息。

              状态码：500

<!-- PDF page 2918 -->

**表 9-37 响应 Body 参数**
                  参数                        参数类型                      描述

                  error_code                String                    错误码，如DQC.0000表示请求处理成
                                                                      功。

                  error_msg                 String                    错误信息。

## 请求示例
              批量删除规则模板，模板id列表为[1045431715138617345,
              1035847774756868096]。
              POST /v2/0833a5737480d53b2f25c010dc1a7b88/quality/rule-templates/batch-delete

              {
                  "ids" : [ 1045431715138617345, 1035847774756868096 ]
              }

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

## Java
              批量删除规则模板，模板id列表为[1045431715138617345,
              1035847774756868096]。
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

              public class BatchDeleteTemplatesSolution {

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

<!-- PDF page 2919 -->

.withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                             .withCredential(auth)
                             .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                             .build();
                      BatchDeleteTemplatesRequest request = new BatchDeleteTemplatesRequest();
                      TemplateListRO body = new TemplateListRO();
                      List<Long> listbodyIds = new ArrayList<>();
                      listbodyIds.add(1045431715138617345L);
                      listbodyIds.add(1035847774756868096L);
                      body.withIds(listbodyIds);
                      request.withBody(body);
                      try {
                          BatchDeleteTemplatesResponse response = client.batchDeleteTemplates(request);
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
              批量删除规则模板，模板id列表为[1045431715138617345,
              1035847774756868096]。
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
                     request = BatchDeleteTemplatesRequest()
                     listIdsbody = [
                         1045431715138617345,
                         1035847774756868096
                     ]
                     request.body = TemplateListRO(
                         ids=listIdsbody

<!-- PDF page 2920 -->

)
                     response = client.batch_delete_templates(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              批量删除规则模板，模板id列表为[1045431715138617345,
              1035847774756868096]。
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

                  request := &model.BatchDeleteTemplatesRequest{}
                  var listIdsbody = []int64{
                      int64(1045431715138617345),
                      int64(1035847774756868096),
                  }
                  request.Body = &model.TemplateListRo{
                      Ids: &listIdsbody,
                  }
                  response, err := client.BatchDeleteTemplates(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 2921 -->

## 状态码
               状态码          描述

               200          Success

               400          BadRequest

               500          INTERNAL SERVER ERROR
