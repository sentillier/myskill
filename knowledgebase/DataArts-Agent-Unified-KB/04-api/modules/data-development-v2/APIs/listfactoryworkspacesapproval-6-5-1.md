---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "审批管理"
operation_id: "ListFactoryWorkspacesApproval"
method: "GET"
path: "/v2/{project_id}/factory/workspaces/approval"
risk_level: "read"
deprecated: false
source_pages: [659, 660, 661, 662, 663, 664, 665]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.5.1 查询审批中心列表 - ListFactoryWorkspacesApproval

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 659 -->

## 功能介绍
              查询审批中心列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/factory/workspaces/approval

**表 6-160 路径参数**

               参数              是否必选            参数类型              描述

               project_id      是               String            项目ID，获取方法请参见项目ID
                                                                 和账号ID。

**表 6-161 Query 参数**

               参数              是否必选            参数类型              描述

               begin_time      否               Long              申请开始时间，13位时间戳。

               end_time        否               Long              申请结束时间，13位时间戳。
                                                                 当开始时间和结束时间都不传
                                                                 时，默认查询前7天到当天的数
                                                                 据。

               status          否               String            审批状态：
                                                                 ● DEVELOPING: 待审批
                                                                 ● APPROVED: 已通过
                                                                 ● REJECT: 已驳回
                                                                 默认查询全部的状态

<!-- PDF page 660 -->

参数             是否必选       参数类型      描述

               type           否          String    审批类型:
                                                   ● DEVELOPING: 查询待审批信
                                                     息
                                                   ● FINISHED: 查询已审批信息
                                                   ● APPLY: 查询我的申请页面
                                                   默认值：APPLY

               apply_id       否          String    申请单号。

               approver_nam   否          String    审批人。
               e

               create_user    否          String    申请人，该参数只支持在待审批
                                                   和已审批页面使用。

               object_name    否          String    对象名。

               object_type    否          String    审批对象：
                                                   ● JOB: 作业
                                                   ● SCRIPT: 脚本
                                                   默认审批全部对象。

               offset         否          Integer   分页的起始页，取值范围大于等
                                                   于0。样例: offset=0
                                                   默认值: 0。

               limit          否          Integer   分页返回结果，指定每页最大记
                                                   录数，范围[1,100]。样例:
                                                   limit=10
                                                   默认值: 10。

## 请求参数

**表 6-162 请求 Header 参数**
               参数             是否必选       参数类型      描述

               workspace      是          String    工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

               X-Auth-Token   否          String    IAM Token，通过调用IAM服务
                                                   获取用户Token接口获取（响应
                                                   消息头中X-Subject-Token的
                                                   值），使用Token认证时必选，
                                                   最小长度：0，最大长度：
                                                   4096。

<!-- PDF page 661 -->

参数                是否必选           参数类型          描述

               X-Project-Id      否              String        project_id，项目编号。获取方
                                                              法请参见项目ID和账号ID，
                                                              多project场景采用AK/SK认证的
                                                              接口请求，则该字段必选。

               Content-Type      是              String        默认值：application/
                                                              json;charset=UTF-8
                                                              可选，有Body体的情况下必
                                                              选，没有Body体则无需填写和
                                                              校验。

## 响应参数
              状态码：200

**表 6-163 响应 Body 参数**

               参数                    参数类型                描述

               job_apply_search_l    Array of            审批详细信息。
               ist                   job_apply_search
                                     _list objects

               total                 Integer             审批总数量。

**表 6-164 job_apply_search_list**

               参数                    参数类型                描述

               actual_approver       String              当前审批人。

               apply_id              String              审批单ID。

               approval_msg          String              审核信息。

               approval_time         Integer             审批时间。

               approver_name         String              审批人。

               change_type           String              作业或脚本变更类型：修改或者删除。

               create_user           String              申请人。

               object_id             String              审批对象ID。

               object_name           String              作业或者脚本名称。

               object_type           String              审批对象类型：作业或者脚本。

               status                String              审批状态。

<!-- PDF page 662 -->

参数                         参数类型                 描述

                  submit_time                Long                 审批提交时间。

              状态码：400

**表 6-165 响应 Body 参数**
                  参数                         参数类型                 描述

                  error_code                 String               错误码。

                  error_msg                  String               错误描述。

## 请求示例
              GET /v2/62099355b894428e8916573ae635f1f9/factory/workspaces/approval

## 响应示例
              状态码：200
              响应成功的消息体。
              {
                  "job_apply_search_list" : [ {
                    "actual_approver" : "ei_dlf_l00341563",
                    "apply_id" : "1453353598867083264",
                    "approval_msg" : "ok",
                    "approval_time" : 1766548111000,
                    "approver_name" : "ei_dlf_l00341563",
                    "change_type" : "MODIFY",
                    "create_user" : "ei_dlf_l00341563",
                    "object_id" : "935353",
                    "object_name" : "job_6204",
                    "object_type" : "JOB",
                    "status" : "APPROVED",
                    "submit_time" : 1766548100000
                  } ],
                  "total" : 1
              }

              状态码：400
              失败，返回的错误信息。
              {
                  "error_code" : "DLF.5013",
                  "error_msg" : "The request param is invalid."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              package com.huaweicloud.sdk.test;

<!-- PDF page 663 -->

import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ListFactoryWorkspacesApprovalSolution {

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
                      ListFactoryWorkspacesApprovalRequest request = new ListFactoryWorkspacesApprovalRequest();
                      try {
                         ListFactoryWorkspacesApprovalResponse response = client.listFactoryWorkspacesApproval(request);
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

<!-- PDF page 664 -->

credentials = BasicCredentials(ak, sk, projectId)

                client = DataArtsStudioClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = ListFactoryWorkspacesApprovalRequest()
                   response = client.list_factory_workspaces_approval(request)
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

                request := &model.ListFactoryWorkspacesApprovalRequest{}
                response, err := client.ListFactoryWorkspacesApproval(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)

<!-- PDF page 665 -->

}
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码   描述

                  200   响应成功的消息体。

                  400   失败，返回的错误信息。
