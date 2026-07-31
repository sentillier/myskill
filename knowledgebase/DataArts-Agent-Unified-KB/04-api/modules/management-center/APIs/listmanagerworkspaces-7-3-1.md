---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "工作空间管理"
operation_id: "ListManagerWorkSpaces"
method: "GET"
path: "/v1/{project_id}/workspaces/{instance_id}"
risk_level: "read"
deprecated: false
source_pages: [715, 716, 717, 718, 719, 720, 721]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.3.1 获取工作空间列表 - ListManagerWorkSpaces

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 715 -->

## 功能介绍
              获取工作空间列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，需具备如下身份策略权限。
                        授权项              访问           资源类型       条件键   别名           依赖的授权
                                         级别           （*为必                          项
                                                      须）

                        DataArtsSt       List         workspac   -     dgc:worksp   -
                        udio:works                    e*               ace:list
                        pace:list
                                                      instance   -
                                                      *

<!-- PDF page 716 -->

## URI
              GET /v1/{project_id}/workspaces/{instance_id}

**表 7-41 路径参数**

               参数              是否必选            参数类型           描述

               project_id      是               String         项目ID，获取方法请参见项目ID
                                                              和账号ID。

               instance_id     是               String         DataArts Studio实例ID，获取
                                                              方法请参见实例ID和工作空间
                                                              ID。

**表 7-42 Query 参数**

               参数              是否必选            参数类型           描述

               limit           否               Integer        每次查询的数据连接条数的限制
                                                              量，默认20。

               offset          否               Integer        数据偏移量，默认0。

## 请求参数

**表 7-43 请求 Header 参数**

               参数              是否必选            参数类型           描述

               X-Auth-Token    是               String         用户Token，使用Token认证时
                                                              必选。通过调用IAM服务的“获
                                                              取用户Token”接口获取响应消
                                                              息头中X-Subject-Token的值。

## 响应参数
              状态码：200

**表 7-44 响应 Body 参数**

               参数                  参数类型                  描述

               count               Integer               当前工作空间用户记录数。

               total_page          Integer               查询结果总页数。

<!-- PDF page 717 -->

参数                  参数类型            描述

               data                Array of        工作空间列表。
                                   Workspacebody
                                   objects

**表 7-45 Workspacebody**
               参数                  参数类型            描述

               bad_record_locati   String          脏数据OBS路径。
               on_name

               description         String          工作空间描述。

               eps_id              String          企业项目ID，获取方法请参见项目ID和
                                                   账号ID。

               job_log_location_   String          作业日志OBS路径。
               name

               name                String          工作空间名称。

               id                  String          工作空间ID ，获取方法请参见实例ID和
                                                   工作空间ID。

               is_default          Integer         是否为默认空间，0为私有空间，1为默
                                                   认空间，2为公共空间。

               owner_name          String          创建者名称。

               project_id          String          项目ID，获取方法请参见项目ID和账号
                                                   ID。

               domain_id           String          租户id，可在IAM侧用户信息中查询账号
                                                   ID。

               instance_id         String          DataArts Studio实例ID，获取方法请参
                                                   见实例ID和工作空间ID。

               create_time         Number          创建时间。

               create_user         String          创建用户名称。

               member_num          Integer         当前工作空间成员数量。

               update_time         Number          更新时间。

               update_user         String          更新用户名称。

              状态码：400

<!-- PDF page 718 -->

**表 7-46 响应 Body 参数**
                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

              状态码：500

**表 7-47 响应 Body 参数**
                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",
                  "error_msg" : "The operation failed， detail msg {0}."
              }

              状态码：500
              Internal Server Error。
              {
                  "error_code" : "DAYU.3531",
                  "error_msg" : "Internal server error: {0}"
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

<!-- PDF page 719 -->

import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ListManagerWorkSpacesSolution {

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
                      ListManagerWorkSpacesRequest request = new ListManagerWorkSpacesRequest();
                      request.withInstanceId("{instance_id}");
                      try {
                         ListManagerWorkSpacesResponse response = client.listManagerWorkSpaces(request);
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

<!-- PDF page 720 -->

try:
                     request = ListManagerWorkSpacesRequest()
                     request.instance_id = "{instance_id}"
                     response = client.list_manager_work_spaces(request)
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

                  auth, err := basic.NewCredentialsBuilder().
                    WithAk(ak).
                    WithSk(sk).
                    WithProjectId(projectId).
                    SafeBuild()

                  if err != nil {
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

                  request := &model.ListManagerWorkSpacesRequest{}
                  request.InstanceId = "{instance_id}"
                  response, err := client.ListManagerWorkSpaces(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 721 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          Success，返回工作空间信息列表。

               400          BadRequest。

               500          Internal Server Error。
