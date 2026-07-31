---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "申请管理接口"
operation_id: "BatchApproveApply"
method: "POST"
path: "/v1/{project_id}/service/applys"
risk_level: "write"
deprecated: false
source_pages: [3492, 3493, 3494, 3495, 3496]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.2.2 审核申请 - BatchApproveApply

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3492 -->

## 功能介绍
              审核申请。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/service/applys

**表 11-120 路径参数**

               参数              是否必选             参数类型     描述

               project_id      是                String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

## 请求参数

**表 11-121 请求 Header 参数**

               参数              是否必选             参数类型     描述

               X-Auth-Token    是                String   用户Token，使用Token认证时
                                                         必选。通过调用IAM服务的“获
                                                         取用户Token”接口获取响应消
                                                         息头中X-Subject-Token的值。

<!-- PDF page 3493 -->

参数                  是否必选                 参数类型            描述

                  workspace           是                    String          工作空间ID，获取方法请参见实
                                                                           例ID和工作空间ID。

                  Dlm-Type            否                    String          数据服务的版本类型，指定
                                                                           SHARED共享版或EXCLUSIVE专
                                                                           享版。

                  Content-Type        是                    String          消息体的类型（格式），有
                                                                           Body体的情况下必选，没有
                                                                           Body体无需填写。如果请求消
                                                                           息体中含有中文字符，则需要通
                                                                           过charset=utf8指定中文字符
                                                                           集，例如取值为：application/
                                                                           json;charset=utf8。

**表 11-122 请求 Body 参数**
                  参数                  是否必选                 参数类型            描述

                  apply_result        否                    Boolean         申请结果。

                  apply_ids           否                    Array of        申请编号列表。
                                                           strings

## 响应参数
              状态码：204
              审核申请成功。
              状态码：400

**表 11-123 响应 Body 参数**
                  参数                       参数类型                       描述

                  error_code               String                     错误码。

                  error_msg                String                     错误描述。

## 请求示例
              对发起的申请进行审核通过或驳回。
              /v1/0833a5737480d53b2f250010d01a7b88/service/applys

              {
                  "apply_result" : false,
                  "apply_ids" : [ "05b90cb05eb6bd7fcfd834dfc290c3ce" ]
              }

<!-- PDF page 3494 -->

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

## Java
              对发起的申请进行审核通过或驳回。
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

              public class BatchApproveApplySolution {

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
                   BatchApproveApplyRequest request = new BatchApproveApplyRequest();
                   OpenApplyIdsForApproveApply body = new OpenApplyIdsForApproveApply();
                   List<String> listbodyApplyIds = new ArrayList<>();
                   listbodyApplyIds.add("05b90cb05eb6bd7fcfd834dfc290c3ce");
                   body.withApplyIds(listbodyApplyIds);
                   body.withApplyResult(false);
                   request.withBody(body);
                   try {
                       BatchApproveApplyResponse response = client.batchApproveApply(request);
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

<!-- PDF page 3495 -->

}
                  }
              }

## Python
              对发起的申请进行审核通过或驳回。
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
                     request = BatchApproveApplyRequest()
                     listApplyIdsbody = [
                         "05b90cb05eb6bd7fcfd834dfc290c3ce"
                     ]
                     request.body = OpenApplyIdsForApproveApply(
                         apply_ids=listApplyIdsbody,
                         apply_result=False
                     )
                     response = client.batch_approve_apply(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              对发起的申请进行审核通过或驳回。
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

<!-- PDF page 3496 -->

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

                  request := &model.BatchApproveApplyRequest{}
                  var listApplyIdsbody = []string{
                      "05b90cb05eb6bd7fcfd834dfc290c3ce",
                  }
                  applyResultOpenApplyIdsForApproveApply:= false
                  request.Body = &model.OpenApplyIdsForApproveApply{
                      ApplyIds: &listApplyIdsbody,
                      ApplyResult: &applyResultOpenApplyIdsForApproveApply,
                  }
                  response, err := client.BatchApproveApply(request)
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

                  204            审核申请成功。

                  400            BadRequest。
