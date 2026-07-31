---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "CreateFactoryPendingItemsPackage"
method: "POST"
path: "/v2/{project_id}/factory/pending-items/package"
risk_level: "write"
deprecated: false
source_pages: [543, 544, 545, 546, 547, 548]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.6 待发布包发布 - CreateFactoryPendingItemsPackage

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 543 -->

## 功能介绍
              待发布包发布

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/factory/pending-items/package

**表 6-32 路径参数**

               参数             是否必选            参数类型            描述

               project_id     是               String          项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 6-33 请求 Header 参数**

               参数             是否必选            参数类型            描述

               workspace      是               String          工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

<!-- PDF page 544 -->

参数              是否必选         参数类型            描述

               X-Auth-Token    否            String          IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值），使用Token认证时必选，
                                                            最小长度：0，最大长度：
                                                            4096。

               X-Project-Id    否            String          project_id，项目编号。获取方
                                                            法请参见项目ID和账号ID，
                                                            多project场景采用AK/SK认证的
                                                            接口请求，则该字段必选。

               Content-Type    是            String          默认值：application/
                                                            json;charset=UTF-8
                                                            可选，有Body体的情况下必
                                                            选，没有Body体则无需填写和
                                                            校验。

**表 6-34 请求 Body 参数**

               参数              是否必选         参数类型            描述

               apply_user_id   是            String          发包人id，可从 查询待发布包
                                                            列表接口 获取。

               package_nam     是            String          发布包名称
               e

               pending_item    是            Array of        待发布包id，可从 查询待发布
               _list                        strings         包列表接口 获取。

               approver_ids    是            Array of        审批人id，可通过管理中心->
                                            strings         查询空间用户信息 接口 获取，
                                                            且具有管理员或者部署者权限。

## 响应参数
              状态码：200

**表 6-35 响应 Body 参数**

               参数                  参数类型                描述

               package_name        String              发布包名称

               release_package_i   String              发布包ID
               d

<!-- PDF page 545 -->

状态码：400

**表 6-36 响应 Body 参数**

                  参数                         参数类型                     描述

                  error_code                 String                   错误码。

                  error_msg                  String                   错误描述。

## 请求示例
              待发布包发布
              POST /v2/62099355b894428e8916573ae635f1f9/factory/pending-items/package

              {
                  "apply_user_id" : "f8ccc2ff3c7748e8a7bfede38ae1cffa",
                  "package_name" : "job_0948_20250513112100444444",
                  "pending_item_list" : [ "26" ],
                  "approver_ids" : [ "7b71e498e75d44048c9a22dd3c54f978" ]
              }

## 响应示例
              状态码：200
              返回待发布包列表信息。
              {
                  "package_name" : "job_0948_20250513112100444444",
                  "release_package_id" : "13"
              }

              状态码：400
              失败，返回信息
              {
                  "error_code" : "DLF.3051",
                  "error_msg" : "The request parameter is invalid."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              待发布包发布
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;

<!-- PDF page 546 -->

import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class CreateFactoryPendingItemsPackageSolution {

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
                    CreateFactoryPendingItemsPackageRequest request = new
              CreateFactoryPendingItemsPackageRequest();
                    CreateFactoryPendingItemsPackageBody body = new CreateFactoryPendingItemsPackageBody();
                    List<String> listbodyApproverIds = new ArrayList<>();
                    listbodyApproverIds.add("7b71e498e75d44048c9a22dd3c54f978");
                    List<String> listbodyPendingItemList = new ArrayList<>();
                    listbodyPendingItemList.add("26");
                    body.withApproverIds(listbodyApproverIds);
                    body.withPendingItemList(listbodyPendingItemList);
                    body.withPackageName("job_0948_20250513112100444444");
                    body.withApplyUserId("f8ccc2ff3c7748e8a7bfede38ae1cffa");
                    request.withBody(body);
                    try {
                        CreateFactoryPendingItemsPackageResponse response =
              client.createFactoryPendingItemsPackage(request);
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
              待发布包发布
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkdataartsstudio.v1 import *

              if __name__ == "__main__":

<!-- PDF page 547 -->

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
                   request = CreateFactoryPendingItemsPackageRequest()
                   listApproverIdsbody = [
                       "7b71e498e75d44048c9a22dd3c54f978"
                   ]
                   listPendingItemListbody = [
                       "26"
                   ]
                   request.body = CreateFactoryPendingItemsPackageBody(
                       approver_ids=listApproverIdsbody,
                       pending_item_list=listPendingItemListbody,
                       package_name="job_0948_20250513112100444444",
                       apply_user_id="f8ccc2ff3c7748e8a7bfede38ae1cffa"
                   )
                   response = client.create_factory_pending_items_package(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              待发布包发布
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

                auth, err := basic.NewCredentialsBuilder().
                  WithAk(ak).
                  WithSk(sk).
                  WithProjectId(projectId).
                  SafeBuild()

                if err != nil {

<!-- PDF page 548 -->

fmt.Println(err)
                      return
                  }

                  hcClient, err := dataartsstudio.DataArtsStudioClientBuilder().
                     WithRegion(region.ValueOf("<YOUR REGION>")).
                     WithCredential(auth).
                     SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.CreateFactoryPendingItemsPackageRequest{}
                  var listApproverIdsbody = []string{
                      "7b71e498e75d44048c9a22dd3c54f978",
                  }
                  var listPendingItemListbody = []string{
                      "26",
                  }
                  request.Body = &model.CreateFactoryPendingItemsPackageBody{
                      ApproverIds: listApproverIdsbody,
                      PendingItemList: listPendingItemListbody,
                      PackageName: "job_0948_20250513112100444444",
                      ApplyUserId: "f8ccc2ff3c7748e8a7bfede38ae1cffa",
                  }
                  response, err := client.CreateFactoryPendingItemsPackage(request)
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
                  状态码             描述

                  200             返回待发布包列表信息。

                  400             失败，返回信息
