---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "工作空间管理"
operation_id: "CreateManagerWorkSpace"
method: "POST"
path: "/v1/{project_id}/workspaces/{instance_id}"
risk_level: "write"
deprecated: false
source_pages: [721, 722, 723, 724, 725, 726]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.3.2 创建工作空间 - CreateManagerWorkSpace

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 721 -->

## 功能介绍
              创建工作空间。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，需具备如下身份策略权限。
                     授权项           访问      资源类型       条件键           别名   依赖的授权
                                   级别      （*为必                          项
                                           须）

                     DataArtsSt    Write   workspac   -             -    -
                     udio:works            e*
                     pace:create
                                           instance   -
                                           *

                                           -          ● g:Request
                                                        Tag/<tag-
                                                        key>
                                                      ● g:TagKeys

## URI
              POST /v1/{project_id}/workspaces/{instance_id}

<!-- PDF page 722 -->

**表 7-48 路径参数**
               参数               是否必选       参数类型      描述

               project_id       是          String    项目ID，获取方法请参见项目ID
                                                     和账号ID。

               instance_id      是          String    DataArts Studio实例ID，获取
                                                     方法请参见实例ID和工作空间
                                                     ID。

## 请求参数

**表 7-49 请求 Header 参数**
               参数               是否必选       参数类型      描述

               X-Auth-Token     是          String    用户Token，使用Token认证时
                                                     必选。通过调用IAM服务的“获
                                                     取用户Token”接口获取响应消
                                                     息头中X-Subject-Token的值。

**表 7-50 请求 Body 参数**
               参数               是否必选       参数类型      描述

               bad_record_lo    否          String    脏数据OBS路径。
               cation_name

               description      否          String    工作空间描述。

               eps_id           是          String    企业项目ID，获取方法请参见项
                                                     目ID和账号ID。可通过查询同
                                                     实例下其他工作空间获取，或在
                                                     console界面获取。

               job_log_locati   否          String    作业日志OBS路径。
               on_name

               name             是          String    工作空间名称。

               mode             否          Integer   工作空间模式。

## 响应参数
              状态码：200

<!-- PDF page 723 -->

**表 7-51 响应 Body 参数**
                  参数                        参数类型                    描述

                  is_success                Boolean                 请求是否成功。true表示成功。

                  message                   String                  返回的成功信息。

              状态码：400

**表 7-52 响应 Body 参数**
                  参数                        参数类型                    描述

                  error_msg                 String                  返回的错误信息。

                  error_code                String                  返回的错误码。

              状态码：500

**表 7-53 响应 Body 参数**
                  参数                        参数类型                    描述

                  error_msg                 String                  返回的错误信息。

                  error_code                String                  返回的错误码。

## 请求示例
              {
                  "name" : "tesfasdfasdf",
                  "description" : "",
                  "eps_id" : "0",
                  "job_log_location_name" : "obs://xxx/ccc/",
                  "bad_record_location_name" : "obs://aaaaa111/"
              }

## 响应示例
              状态码：200
              Success，创建工作空间成功。
              {
                  "message" : "41f742ae1464480a9754ee8d7f8c5dd9",
                  "is_success" : true
              }

              状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",

<!-- PDF page 724 -->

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
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class CreateManagerWorkSpaceSolution {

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
                      CreateManagerWorkSpaceRequest request = new CreateManagerWorkSpaceRequest();
                      request.withInstanceId("{instance_id}");
                      try {
                         CreateManagerWorkSpaceResponse response = client.createManagerWorkSpace(request);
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

<!-- PDF page 725 -->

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
                     request = CreateManagerWorkSpaceRequest()
                     request.instance_id = "{instance_id}"
                     response = client.create_manager_work_space(request)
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

<!-- PDF page 726 -->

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

                  request := &model.CreateManagerWorkSpaceRequest{}
                  request.InstanceId = "{instance_id}"
                  response, err := client.CreateManagerWorkSpace(request)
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

                  200             Success，创建工作空间成功。

                  400             BadRequest。

                  500             Internal Server Error。
