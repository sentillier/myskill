---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限应用接口"
operation_id: "BatchUpdateSecurityDlfDataWareHouses"
method: "PUT"
path: "/v1/{project_id}/security/fgac/dlf/datawarehouses"
risk_level: "write"
deprecated: false
source_pages: [3953, 3954, 3955, 3956, 3957, 3958]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.6.2 批量更新数据开发连接细粒度认证状态 - BatchUpdateSecurityDlfDataWareHouses

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3953 -->

## 功能介绍
              批量更新数据开发连接细粒度认证状态。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v1/{project_id}/security/fgac/dlf/datawarehouses

<!-- PDF page 3954 -->

**表 12-230 路径参数**
               参数             是否必选           参数类型           描述

               project_id     是              String         项目ID，获取方法请参见项目ID
                                                            和账号ID。

## 请求参数

**表 12-231 请求 Header 参数**
               参数             是否必选           参数类型           描述

               workspace      是              String         工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               X-Auth-Token   是              String         IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值）使用Token认证时必选。

**表 12-232 请求 Body 参数**
               参数             是否必选           参数类型           描述

               fgac_ids       否              Array of       细粒度认证数据开发连接列表。
                                             FgacSingleUp
                                             dateReq
                                             objects

**表 12-233 FgacSingleUpdateReq**
               参数             是否必选           参数类型           描述

               dw_id          否              String         数据连接id，获取方法请参见查
                                                            询细粒度认证数据源连接列表。

               fgac_flag      否              Boolean        是否开启细粒度认证,true表示开
                                                            启细粒度认证,false表示关闭细
                                                            粒度认证。

               fgac_type      否              String         细粒度认证类型，开启细粒度认
                                                            证时才生效。"0"表示开发态细
                                                            粒度认证，支持数据开发细粒度
                                                            脚本运行、作业测试运行，"1"
                                                            表示调度态细粒度认证，支持数
                                                            据开发细粒度脚本运行、作业测
                                                            试运行、作业执行调度。

<!-- PDF page 3955 -->

## 响应参数
              状态码：200

**表 12-234 响应 Body 参数**
                  参数                      参数类型                      描述

                  results                 Array of                  细粒度认证更新结果。
                                          FgacUpdateResul
                                          t objects

**表 12-235 FgacUpdateResult**
                  参数                      参数类型                      描述

                  id                      String                    数据连接id。

                  status                  Boolean                   是否更新成功,true表示更新成功,false表
                                                                    示更新失败。

                  error_msg               String                    细粒度认证更新错误信息。

              状态码：400

**表 12-236 响应 Body 参数**
                  参数                      参数类型                      描述

                  error_code              String                    错误码。

                  error_msg               String                    错误描述。

## 请求示例
              v1/0833a5737480d53b2f25c010dc1a7b88/security/fgac/dlf/datawarehouses

              {
                  "fgac_ids" : [ {
                    "dw_id" : "7c8a2d85d917492bb3195377cd9c36be",
                    "fgac_flag" : true,
                    "fgac_type" : "1"
                  }]
              }

## 响应示例
              状态码：200
              OK
              {
                  "results" : [ {

<!-- PDF page 3956 -->

"id" : "7c8a2d85d917492bb3195377cd9c36be",
                   "status" : true,
                   "error_msg" : ""
                  }]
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

              import java.util.List;
              import java.util.ArrayList;

              public class BatchUpdateSecurityDlfDataWareHousesSolution {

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
                    BatchUpdateSecurityDlfDataWareHousesRequest request = new
              BatchUpdateSecurityDlfDataWareHousesRequest();
                    FgacUpdateReq body = new FgacUpdateReq();
                    List<FgacSingleUpdateReq> listbodyFgacIds = new ArrayList<>();
                    listbodyFgacIds.add(
                        new FgacSingleUpdateReq()
                           .withDwId("7c8a2d85d917492bb3195377cd9c36be")
                           .withFgacFlag(true)
                           .withFgacType("1")
                    );
                    body.withFgacIds(listbodyFgacIds);
                    request.withBody(body);
                    try {
                        BatchUpdateSecurityDlfDataWareHousesResponse response =
              client.batchUpdateSecurityDlfDataWareHouses(request);
                        System.out.println(response.toString());
                    } catch (ConnectionException e) {
                        e.printStackTrace();
                    } catch (RequestTimeoutException e) {
                        e.printStackTrace();
                    } catch (ServiceResponseException e) {

<!-- PDF page 3957 -->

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
                     request = BatchUpdateSecurityDlfDataWareHousesRequest()
                     listFgacIdsbody = [
                         FgacSingleUpdateReq(
                            dw_id="7c8a2d85d917492bb3195377cd9c36be",
                            fgac_flag=True,
                            fgac_type="1"
                         )
                     ]
                     request.body = FgacUpdateReq(
                         fgac_ids=listFgacIdsbody
                     )
                     response = client.batch_update_security_dlf_data_ware_houses(request)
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

<!-- PDF page 3958 -->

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

                  request := &model.BatchUpdateSecurityDlfDataWareHousesRequest{}
                  dwIdFgacIds:= "7c8a2d85d917492bb3195377cd9c36be"
                  fgacFlagFgacIds:= true
                  fgacTypeFgacIds:= "1"
                  var listFgacIdsbody = []model.FgacSingleUpdateReq{
                      {
                         DwId: &dwIdFgacIds,
                         FgacFlag: &fgacFlagFgacIds,
                         FgacType: &fgacTypeFgacIds,
                      },
                  }
                  request.Body = &model.FgacUpdateReq{
                      FgacIds: &listFgacIdsbody,
                  }
                  response, err := client.BatchUpdateSecurityDlfDataWareHouses(request)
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

                  200            OK

                  400            Bad Request
