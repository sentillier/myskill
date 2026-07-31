---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "规则分组接口"
operation_id: "ListSecurityDataClassificationRuleGroups"
method: "GET"
path: "/v1/{project_id}/security/data-classification/rule/group"
risk_level: "read"
deprecated: false
source_pages: [3887, 3888, 3889, 3890, 3891, 3892, 3893]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.3.1 查询规则组列表 - ListSecurityDataClassificationRuleGroups

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3887 -->

## 功能介绍
              查询规则组列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/data-classification/rule/group

**表 12-161 路径参数**

               参数               是否必选            参数类型             描述

               project_id       是               String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

**表 12-162 Query 参数**

               参数               是否必选            参数类型             描述

               limit            否               Integer          每页显示的条目数量。

               offset           否               Integer          偏移量，表示从此偏移量开始查
                                                                 询，该值大于等于0。

               name             否               String           规则组名称。

<!-- PDF page 3888 -->

参数             是否必选           参数类型           描述

               creator        否              String         规则组创建者。

               desc           否              Boolean        排序规则。

               order_by       否              String         排序字段, createdAt,
                                                            createdBy, updatedAt,
                                                            updatedBy, name, description

## 请求参数

**表 12-163 请求 Header 参数**
               参数             是否必选           参数类型           描述

               workspace      是              String         工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               X-Auth-Token   是              String         IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-164 响应 Body 参数**
               参数                 参数类型                 描述

               rule_groups        Array of             规则组列表。
                                  DataClassificatio
                                  nGroupQueryDT
                                  O objects

               total              Long                 规则组总数。

**表 12-165 DataClassificationGroupQueryDTO**
               参数                 参数类型                 描述

               uuid               String               规则组ID。

               name               String               规则组名称。

<!-- PDF page 3889 -->

参数                  参数类型                描述

               rules               Array of            规则实体。
                                   DataClassificatio
                                   nRuleQueryDTO
                                   objects

               description         String              规则组描述。

               created_by          String              规则组创建人。

               created_at          Long                规则组创建时间。

               updated_by          String              规则组更新人。

               updated_at          Long                规则组更新时间。

               project_id          String              项目ID。

**表 12-166 DataClassificationRuleQueryDTO**
               参数                  参数类型                描述

               uuid                String              规则ID。

               rule_type           String              规则类型, CUSTOM, BUILTIN

               secrecy_level       String              密级名称。

               secrecy_level_num   Long                密级层级。

               name                String              规则名称。

               guid                String              guid。

               enable              Boolean             规则是否开启。

               method              String              规则方式, REGULAR, NONE, DEFAULT,
                                                       COMBINE

               content_expressio   String              内容表达式。
               n

               column_expressio    String              列表达式。
               n

               commit_expressio    String              备注表达式。
               n

               combine_expressi    String              条件表达式。
               on

               project_id          String              项目ID。

               description         String              规则描述。

               created_by          String              策略创建人。

<!-- PDF page 3890 -->

参数                       参数类型                     描述

                  created_at               Long                     策略创建时间。

                  updated_by               String                   策略更新人。

                  updated_at               Long                     策略更新时间。

                  builtin_rule_id          String                   内置规则ID。

                  category_id              String                   分类ID。

                  instance_id              String                   实例ID。

                  match_type               String                   匹配类型。

              状态码：400

**表 12-167 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码。

                  error_msg                String                   错误描述。

## 请求示例
              v1/0833a5737480d53b2f25c010dc1a7b88/security/data-classification/rule/group?
              offset=0&limit=10&name=test_rule_groups

## 响应示例
              状态码：200

              OK
              {
                  "rule_groups" : [ {
                    "created_at" : 1697600262611,
                    "created_by" : "ei_dayu_test_01",
                    "description" : "test",
                    "name" : "test_rule_group",
                    "project_id" : "0833a5737480d512fa51w010dc1a7b88",
                    "rules" : null,
                    "updated_at" : 1697600262611,
                    "updated_by" : "ei_dayu_test_01",
                    "uuid" : "8a125fdsesa0b421012saed35c770004"
                  } ],
                  "total" : 1
              }

SDK 代码示例
              SDK代码示例如下。

<!-- PDF page 3891 -->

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

              public class ListSecurityDataClassificationRuleGroupsSolution {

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
                    ListSecurityDataClassificationRuleGroupsRequest request = new
              ListSecurityDataClassificationRuleGroupsRequest();
                    try {
                        ListSecurityDataClassificationRuleGroupsResponse response =
              client.listSecurityDataClassificationRuleGroups(request);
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

<!-- PDF page 3892 -->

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
                     request = ListSecurityDataClassificationRuleGroupsRequest()
                     response = client.list_security_data_classification_rule_groups(request)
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

                  request := &model.ListSecurityDataClassificationRuleGroupsRequest{}
                  response, err := client.ListSecurityDataClassificationRuleGroups(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 3893 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          OK

               400          Bad Request
