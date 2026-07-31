---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "集群管理"
operation_id: "ModifyCluster"
method: "POST"
path: "/v1.1/{project_id}/cluster/modify/{cluster_id}"
risk_level: "write"
deprecated: false
source_pages: [132, 133, 134, 135, 136, 137]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.1.10 修改集群 - ModifyCluster

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 132 -->

## 功能介绍
              修改CDM集群配置。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 133 -->

## URI
              POST /v1.1/{project_id}/cluster/modify/{cluster_id}

**表 4-56 路径参数**

               参数              是否必选             参数类型                描述

               project_id      是                String              项目ID，获取方法请参见项目ID
                                                                    和账号ID。

               cluster_id      是                String              CDM集群ID，获取方法请参见
                                                                    查询集群列表。

## 请求参数

**表 4-57 请求 Header 参数**

               参数              是否必选             参数类型                描述

               Content-Type    是                String              消息体的类型（格式），有
                                                                    Body体的情况下必选，没有
                                                                    Body体无需填写。如果请求消
                                                                    息体中含有中文字符，则需要通
                                                                    过charset=utf8指定中文字符
                                                                    集，例如取值为：application/
                                                                    json;charset=utf8。

               X-Auth-Token    是                String              用户Token，使用Token认证时
                                                                    必选。通过调用IAM服务的“获
                                                                    取用户Token”接口获取响应消
                                                                    息头中X-Subject-Token的值。

               X-Language      是                String              请求语言。

**表 4-58 请求 Body 参数**

               参数              是否必选             参数类型                描述

               autoOff         否                Boolean             自动关机。

               scheduleBoot    否                Boolean             定时关机。
               Off

               scheduleBoot    否                String              定时开机时间。如
               Time                                                 “00:00:00”，表示每天0点开
                                                                    机。

               scheduleOffTi   否                String              定时关机时间。如
               me                                                   “10:00:00”，表示每天10点关
                                                                    机。

<!-- PDF page 134 -->

参数                   是否必选             参数类型                 描述

                  autoRemind           否                Boolean              消息通知。

                  phoneNum             否                String               手机号码，最多填写20个，以
                                                                             英文逗号分隔。

                  email                否                String               邮箱地址，最多填写20个，以
                                                                             英文逗号分隔。

## 响应参数
              状态码：202
              请求成功。
              无

## 请求示例
              修改集群配置。
              POST /v1.1/1551c7f6c808414d8e9f3c514a170f2e/cluster/modify/bae65496-643e-47ca-84af-948672de7eeb

              {
                  "autoOff" : false,
                  "scheduleBootOff" : true,
                  "scheduleBootTime" : "00:00:00",
                  "scheduleOffTime" : "10:00:00",
                  "autoRemind" : true,
                  "phoneNum" : "xxx",
                  "email" : "xxx@xxx.com"
              }

## 响应示例
              无

SDK 代码示例
              SDK代码示例如下。

## Java
              修改集群配置。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.cdm.v1.region.CdmRegion;
              import com.huaweicloud.sdk.cdm.v1.*;
              import com.huaweicloud.sdk.cdm.v1.model.*;

              public class ModifyClusterSolution {

<!-- PDF page 135 -->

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
                      ModifyClusterRequest request = new ModifyClusterRequest();
                      request.withClusterId("{cluster_id}");
                      CdmModifyClusterReq body = new CdmModifyClusterReq();
                      body.withEmail("xxx@xxx.com");
                      body.withPhoneNum("xxx");
                      body.withAutoRemind(true);
                      body.withScheduleOffTime("10:00:00");
                      body.withScheduleBootTime("00:00:00");
                      body.withScheduleBootOff(true);
                      body.withAutoOff(false);
                      request.withBody(body);
                      try {
                         ModifyClusterResponse response = client.modifyCluster(request);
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
              修改集群配置。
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

<!-- PDF page 136 -->

credentials = BasicCredentials(ak, sk, projectId)

                client = CdmClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(CdmRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = ModifyClusterRequest()
                   request.cluster_id = "{cluster_id}"
                   request.body = CdmModifyClusterReq(
                      email="xxx@xxx.com",
                      phone_num="xxx",
                      auto_remind=True,
                      schedule_off_time="10:00:00",
                      schedule_boot_time="00:00:00",
                      schedule_boot_off=True,
                      auto_off=False
                   )
                   response = client.modify_cluster(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              修改集群配置。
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

<!-- PDF page 137 -->

if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := cdm.NewCdmClient(hcClient)

                  request := &model.ModifyClusterRequest{}
                  request.ClusterId = "{cluster_id}"
                  emailCdmModifyClusterReq:= "xxx@xxx.com"
                  phoneNumCdmModifyClusterReq:= "xxx"
                  autoRemindCdmModifyClusterReq:= true
                  scheduleOffTimeCdmModifyClusterReq:= "10:00:00"
                  scheduleBootTimeCdmModifyClusterReq:= "00:00:00"
                  scheduleBootOffCdmModifyClusterReq:= true
                  autoOffCdmModifyClusterReq:= false
                  request.Body = &model.CdmModifyClusterReq{
                      Email: &emailCdmModifyClusterReq,
                      PhoneNum: &phoneNumCdmModifyClusterReq,
                      AutoRemind: &autoRemindCdmModifyClusterReq,
                      ScheduleOffTime: &scheduleOffTimeCdmModifyClusterReq,
                      ScheduleBootTime: &scheduleBootTimeCdmModifyClusterReq,
                      ScheduleBootOff: &scheduleBootOffCdmModifyClusterReq,
                      AutoOff: &autoOffCdmModifyClusterReq,
                  }
                  response, err := client.ModifyCluster(request)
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

                  202             请求成功。

                  400             请求错误。

                  401             鉴权失败。

                  403             没有操作权限。

                  404             找不到资源。

                  500             服务内部接口异常。

                  503             服务不可用。

## 错误码
              请参见错误码。
