---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "集群管理"
operation_id: "RestartCluster"
method: "POST"
path: "/v1.1/{project_id}/clusters/{cluster_id}/action"
risk_level: "write"
deprecated: false
source_pages: [138, 139, 140, 141, 142, 143]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.1.11 重启集群 - RestartCluster

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 138 -->

## 功能介绍
              重启集群接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1.1/{project_id}/clusters/{cluster_id}/action

**表 4-59 路径参数**
               参数               是否必选             参数类型                描述

               project_id       是                String              项目ID，获取方法请参见项目ID
                                                                     和账号ID。

               cluster_id       是                String              集群ID，获取方法请参见获取集
                                                                     群列表。

## 请求参数

**表 4-60 请求 Header 参数**
               参数               是否必选             参数类型                描述

               X-Auth-Token     是                String              用户Token，使用Token认证时
                                                                     必选。通过调用IAM服务的“获
                                                                     取用户Token”接口获取响应消
                                                                     息头中X-Subject-Token的值。

**表 4-61 请求 Body 参数**
               参数               是否必选             参数类型                描述

               restart          是                restart object      集群重启操作，定义哪些集群节
                                                                     点需要重启。

<!-- PDF page 139 -->

**表 4-62 restart**
                  参数               是否必选               参数类型                描述

                  restartDelayTi   否                  Integer             重启时延，单位：秒。
                  me

                  restartMode      否                  String              重启类型：
                                                                          ● IMMEDIATELY：立即重启。
                                                                          ● FORCELY：强制重启。
                                                                          ● SOFTLY：一般重启。
                                                                          默认值为“IMMEDIATELY”。
                                                                          强制重启业务进程会中断，并重
                                                                          启集群的虚拟机。

                  restartLevel     否                  String              重启级别：
                                                                          ● SERVICE：重启服务。
                                                                          ● VM：重启虚拟机。
                                                                          默认值为“SERVICE”。

                  type             是                  String              集群节点类型，只支持
                                                                          “cdm”。

                  instance         否                  String              预留字段，“restartLevel” 为
                                                                          “SERVICE”时，“instance”
                                                                          必填，填空字串。

                  group            否                  String              预留字段，“restartLevel” 为
                                                                          “SERVICE”时，“group”必
                                                                          填，填空字串。

## 响应参数
              状态码：200

**表 4-63 响应 Body 参数**
                  参数                   参数类型                     描述

                  jobId                String                   作业ID。

## 请求示例
              重启集群。
              POST /v1.1/1551c7f6c808414d8e9f3c514a170f2e/clusters/bae65496-643e-47ca-84af-948672de7eeb/action

              {

<!-- PDF page 140 -->

"restart" : {
                    "instance" : "",
                    "type" : "cdm",
                    "group" : ""
                  }
              }

## 响应示例
              状态码：200
              OK。
              {
                  "jobId" : "ff8080815e59d92d015e5b27ccb0004d"
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              重启集群。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.cdm.v1.region.CdmRegion;
              import com.huaweicloud.sdk.cdm.v1.*;
              import com.huaweicloud.sdk.cdm.v1.model.*;

              public class RestartClusterSolution {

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

                      CdmClient client = CdmClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(CdmRegion.valueOf("<YOUR REGION>"))
                            .build();
                      RestartClusterRequest request = new RestartClusterRequest();
                      request.withClusterId("{cluster_id}");
                      CdmRestartClusterReq body = new CdmRestartClusterReq();
                      CdmRestartClusterReqRestart restartbody = new CdmRestartClusterReqRestart();
                      restartbody.withType("cdm")
                         .withInstance("")
                         .withGroup("");
                      body.withRestart(restartbody);

<!-- PDF page 141 -->

request.withBody(body);
                      try {
                         RestartClusterResponse response = client.restartCluster(request);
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
              重启集群。
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkcdm.v1.region.cdm_region import CdmRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkcdm.v1 import *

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

                  client = CdmClient.new_builder() \
                     .with_credentials(credentials) \
                     .with_region(CdmRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = RestartClusterRequest()
                     request.cluster_id = "{cluster_id}"
                     restartbody = CdmRestartClusterReqRestart(
                        type="cdm",
                        instance="",
                        group=""
                     )
                     request.body = CdmRestartClusterReq(
                        restart=restartbody
                     )
                     response = client.restart_cluster(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

<!-- PDF page 142 -->

## Go
              重启集群。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                cdm "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/region"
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

                  hcClient, err := cdm.CdmClientBuilder().
                     WithRegion(region.ValueOf("<YOUR REGION>")).
                     WithCredential(auth).
                     SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := cdm.NewCdmClient(hcClient)

                  request := &model.RestartClusterRequest{}
                  request.ClusterId = "{cluster_id}"
                  instanceRestart:= ""
                  groupRestart:= ""
                  restartbody := &model.CdmRestartClusterReqRestart{
                      Type: "cdm",
                      Instance: &instanceRestart,
                      Group: &groupRestart,
                  }
                  request.Body = &model.CdmRestartClusterReq{
                      Restart: restartbody,
                  }
                  response, err := client.RestartCluster(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 143 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码         描述

               200         OK。

               400         请求错误。

               401         鉴权失败。

               403         没有操作权限。

               404         找不到资源。

               500         服务内部错误，具体返回错误码请参考错误码。

               503         服务不可用。

## 错误码
              请参见错误码。
