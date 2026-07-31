---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "动态数据脱敏接口"
operation_id: "ListSecurityDynamicMaskingPolicies"
method: "GET"
path: "/v1/{project_id}/security/masking/dynamic/policies"
risk_level: "read"
deprecated: false
source_pages: [4104, 4105, 4106, 4107, 4108, 4109, 4110]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.14.1 查询动态数据脱敏策略列表 - ListSecurityDynamicMaskingPolicies

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4104 -->

## 功能介绍
              查询动态数据脱敏策略列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/masking/dynamic/policies

**表 12-396 路径参数**

               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

**表 12-397 Query 参数**

               参数              是否必选            参数类型            描述

               limit           否               Integer         每页显示的条目数量。

               offset          否               Integer         偏移量，表示从此偏移量开始查
                                                               询，该值大于等于0。

               name            否               String          动态脱敏策略名称。

<!-- PDF page 4105 -->

参数             是否必选           参数类型           描述

               cluster_name   否              String         集群名称。

               database_na    否              String         数据库名称。
               me

               table_name     否              String         表名称。

               order_by       否              String         排序参数，UPDATE_TIME。

               order_by_asc   否              Boolean        是否升序（仅指定排序参数时有
                                                            效）。

## 请求参数

**表 12-398 请求 Header 参数**
               参数             是否必选           参数类型           描述

               workspace      是              String         工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               X-Auth-Token   是              String         IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-399 响应 Body 参数**
               参数                 参数类型                 描述

               total              Integer              动态脱敏策略总条数。

               policies           Array of             动态数据脱敏策略列表。
                                  DynamicMasking
                                  PolicySet objects

**表 12-400 DynamicMaskingPolicySet**
               参数                 参数类型                 描述

               id                 String               动态脱敏策略id。

<!-- PDF page 4106 -->

参数                参数类型       描述

               name              String     动态脱敏策略名称。英文和汉字开头, 支
                                            持英文、汉字、数字、下划线, 2-64字
                                            符。

               datasource_type   String     数据源类型
                                            ● HIVE数据源
                                            ● DWS数据源
                                            ● DLI数据源

               cluster_id        String     集群id。请于集群管理页面查看集群ID信
                                            息。当数据源类型为DLI时，该参数需要
                                            填写为DLI。

               cluster_name      String     集群名称。请于集群管理页面查看集群
                                            名称信息。当数据源类型为DLI时，该参
                                            数需要填写为DLI。

               database_name     String     数据库名称。获取方法请参见获取数据
                                            源中的表。

               table_name        String     数据表名称, 获取方法请参见获取数据源
                                            中的表。

               user_groups       String     用户组列表，用户组名称逗号分隔（非
                                            必填项，但用户、用户组必须二选其一
                                            进行配置）。例如：
                                            "userGroup1,userGroup2"。

               users             String     用户列表，用户名称逗号分隔（非必填
                                            项，但用户、用户组必须二选其一进行
                                            配置），例如："user1,user2"。

               sync_status       String     同步状态：
                                            ● UNKNOWN 未知状态
                                            ● NOT_SYNC 未同步
                                            ● SYNCING 同步中
                                            ● SYNC_SUCCESS 同步成功
                                            ● SYNC_FAIL 同步失败
                                            ● SYNC_PARTIAL_FAIL 存在失败
                                            ● DELETE_FAIL 删除失败
                                            ● DELETING 删除中
                                            ● UPDATING 更新中
                                            ● DATA_UPDATED 数据存在更新

               sync_time         Long       策略同步时间。

               sync_msg          String     策略同步日志。

               create_time       Long       策略创建时间。

<!-- PDF page 4107 -->

参数                        参数类型                      描述

                  create_user               String                    策略创建者。

                  update_time               Long                      策略更新时间。

                  update_user               String                    策略更新者。

              状态码：400

**表 12-401 响应 Body 参数**

                  参数                        参数类型                      描述

                  error_code                String                    错误码。

                  error_msg                 String                    错误描述。

## 请求示例
              无

## 响应示例
              状态码：200

              OK
              {
                  "policies" : [ {
                    "cluster_id" : "ec26b187-626a-4e89-bd1f-6824fbcfb2b6",
                    "cluster_name" : "mrs_noauth_autotest_do_not_del",
                    "create_time" : 1715671906000,
                    "create_user" : "ei_dayu_xxxx_01",
                    "database_name" : "dls_property",
                    "datasource_type" : "HIVE",
                    "id" : "fa0adf4b660fe1a61abc7f990974537e",
                    "name" : "test100",
                    "sync_msg" : "",
                    "sync_status" : "NOT_SYNC",
                    "sync_time" : 1715756630000,
                    "table_name" : "test100",
                    "update_time" : 1715915649000,
                    "update_user" : "ei_dayu_xxxx_01",
                    "user_groups" : "yrc,fanxianggen_test",
                    "users" : "autotest_tics,cdos_test"
                  } ],
                  "total" : 1
              }

SDK 代码示例
              SDK代码示例如下。

<!-- PDF page 4108 -->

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

              public class ListSecurityDynamicMaskingPoliciesSolution {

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
                    ListSecurityDynamicMaskingPoliciesRequest request = new
              ListSecurityDynamicMaskingPoliciesRequest();
                    try {
                        ListSecurityDynamicMaskingPoliciesResponse response =
              client.listSecurityDynamicMaskingPolicies(request);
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

<!-- PDF page 4109 -->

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
                     request = ListSecurityDynamicMaskingPoliciesRequest()
                     response = client.list_security_dynamic_masking_policies(request)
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

                  request := &model.ListSecurityDynamicMaskingPoliciesRequest{}
                  response, err := client.ListSecurityDynamicMaskingPolicies(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 4110 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          OK

               400          Bad Request
