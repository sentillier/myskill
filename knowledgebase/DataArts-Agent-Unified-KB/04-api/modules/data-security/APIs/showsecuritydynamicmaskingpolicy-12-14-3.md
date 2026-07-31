---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "动态数据脱敏接口"
operation_id: "ShowSecurityDynamicMaskingPolicy"
method: "GET"
path: "/v1/{project_id}/security/masking/dynamic/policies/{id}"
risk_level: "read"
deprecated: false
source_pages: [4129, 4130, 4131, 4132, 4133, 4134, 4135, 4136, 4137]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.14.3 查询某个脱敏策略的详细信息 - ShowSecurityDynamicMaskingPolicy

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4129 -->

## 功能介绍
              查询某个脱敏策略的详细信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/masking/dynamic/policies/{id}

**表 12-411 路径参数**

               参数                     是否必选                 参数类型     描述

               project_id             是                    String   项目ID，获取方法请参见项目ID
                                                                    和账号ID。

               id                     是                    String   动态脱敏策略id。

<!-- PDF page 4130 -->

## 请求参数

**表 12-412 请求 Header 参数**
               参数                是否必选         参数类型          描述

               workspace         是            String        工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               X-Auth-Token      是            String        IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-413 响应 Body 参数**
               参数                    参数类型              描述

               id                    String            策略id。

               name                  String            策略名称。英文和汉字开头, 支持英文、
                                                       汉字、数字、下划线, 2-64字符。

               datasource_type       String            数据源类型
                                                       ● HIVE数据源
                                                       ● DWS数据源
                                                       ● DLI数据源

               cluster_id            String            集群id。请于集群管理页面查看集群ID信
                                                       息。当数据源类型为DLI时，该参数需要
                                                       填写为DLI。

               cluster_name          String            集群名称。请于集群管理页面查看集群
                                                       名称信息。当数据源类型为DLI时，该参
                                                       数需要填写为DLI。

               database_name         String            数据库名称。获取方法请参见获取数据
                                                       源中的表。

               table_id              String            数据表id，获取方法请参见获取数据源中
                                                       的表。

               table_name            String            数据表名称, 获取方法请参见获取数据源
                                                       中的表。

<!-- PDF page 4131 -->

参数            参数类型             描述

               user_groups   String           用户组列表，用户组名称逗号分隔（非
                                              必填项，但用户、用户组必须二选其一
                                              进行配置）。例如：
                                              "userGroup1,userGroup2"。

               users         String           用户列表，用户名称逗号分隔（非必填
                                              项，但用户、用户组必须二选其一进行
                                              配置），例如："user1,user2"。

               conn_name     String           数据连接名称，获取方法请参见查询数
                                              据连接列表。

               conn_id       String           数据连接id，获取方法请参见查询数据连
                                              接列表。

               sync_status   String           同步状态：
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

               sync_msg      String           策略同步信息。

               sync_log      String           同步运行日志, 格式为 字段同步信息+换
                                              行符。

               create_time   Long             策略创建时间。

               create_user   String           策略创建者。

               update_time   Long             策略更新时间。

               update_user   String           策略更新者。

               schema_name   String           DWS数据源的模式名称。

               policy_list   Array of         动态数据脱敏策略列表。
                             DynamicMasking
                             Policy objects

<!-- PDF page 4132 -->

**表 12-414 DynamicMaskingPolicy**
               参数               参数类型          描述

               id               String        字段脱敏策略id。

               policy_set_id    String        动态脱敏策略id。

               column_name      String        数据表中的字段名称。

               column_type      String        数据表中字段的数据类型。

               algorithm_type   String        动态脱敏规则参数介绍，具体请参考用
                                              户指南手册中的“动态脱敏规则介绍”
                                              章节。
                                              HIVE数据源动态脱敏算法
                                              ● MASK 掩盖英文字符和数字
                                              ● MASK_SHOW_LAST_4 保留后四位
                                              ● MASK_SHOW_FIRST_4 保留前四位
                                              ● MASK_HASH 哈希掩盖
                                              ● MASK_DATE_SHOW_YEAR 掩盖月份
                                                和日期
                                              ● MASK_NULL NULL掩盖
                                              DWS数据源动态脱敏算法
                                              ● DWS_ALL_MASK 全掩码
                                              ● DWS_BACK_KEEP 保留后4位，其余
                                                脱敏为*
                                              ● DWS_FRONT_KEEP 保留前2位，其
                                                余脱敏为*
                                              ● DWS_SELF_CONFIG 需要输入开始位
                                                置、结束位置、脱敏字符传入detail
                                                结构体中，例如{"start": 1, "end": 2,
                                                "string_target": "*"}
                                              DLI数据源动态脱敏算法
                                              ● MASK 掩盖英文字符和数字
                                              ● MASK_SHOW_LAST_4 保留后四位
                                              ● MASK_SHOW_FIRST_4 保留前四位
                                              ● MASK_HASH 哈希掩盖
                                              ● MASK_DATE_SHOW_YEAR 掩盖月份
                                                和日期
                                              ● MASK_NULL NULL掩盖

<!-- PDF page 4133 -->

参数                  参数类型              描述

               sync_status         String            同步状态：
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

               algorithm_detail    String            动态脱敏策略算法详情（序列化字符
                                                     串，仅展示使用）。

               algorithm_detail_   AlgorithmDetail   动态脱敏策略算法详情。
               dto                 DTO object

**表 12-415 AlgorithmDetailDTO**
               参数                  参数类型              描述

               start               Integer           开始位数，该值需要大于0且小于end
                                                     值。

               end                 Integer           结束位数，该值需要大于或等于start
                                                     值。

               int_target          Integer           数值类型。

               string_target       String            字符串类型。可输入参数为"*"或者"#"。

              状态码：400

**表 12-416 响应 Body 参数**
               参数                  参数类型              描述

               error_code          String            错误码。

               error_msg           String            错误描述。

<!-- PDF page 4134 -->

## 请求示例
              无

## 响应示例
              状态码：200
              动态数据脱敏策略
              {
                  "cluster_id" : "dc425074-26b3-479c-9e2f-b103c0cdd90f",
                  "cluster_name" : "mrs_3x_xxxx_do_not_del",
                  "conn_id" : "ae55cb5c44be4119b8958a3ba5d9a71f",
                  "conn_name" : "hive_xxxx_0520",
                  "create_time" : 1716195990000,
                  "create_user" : "ei_dayu_xxxx_01",
                  "database_name" : "bigdatatest",
                  "datasource_type" : "HIVE",
                  "id" : "7ea6b287dfd34b81c5eb627de2fd3401",
                  "name" : "xxxx",
                  "policy_list" : [ {
                    "algorithm_detail" : null,
                    "algorithm_detail_dto" : null,
                    "algorithm_type" : "MASK_HASH",
                    "associated_id" : null,
                    "associated_policy_name" : null,
                    "column_name" : "rr",
                    "column_type" : "string",
                    "id" : "3ced68b49ce558507af65207d880e51f",
                    "policy_set_id" : "7ea6b287dfd34b81c5eb627de2fd3401",
                    "sync_msg" : null,
                    "sync_status" : "NOT_SYNC",
                    "sync_time" : null
                  } ],
                  "schema_id" : null,
                  "schema_name" : null,
                  "sync_log" : "",
                  "sync_msg" : null,
                  "sync_status" : "NOT_SYNC",
                  "table_id" : "NativeTable-ae55cb5c44be4119b8958a3ba5d9a71f-bigdatatest-chuan",
                  "table_name" : "xxxx",
                  "update_time" : 1716195990000,
                  "update_user" : "ei_dayu_xxxx_01",
                  "user_groups" : "xxxx",
                  "users" : ""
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

<!-- PDF page 4135 -->

public class ShowSecurityDynamicMaskingPolicySolution {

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
                    ShowSecurityDynamicMaskingPolicyRequest request = new
              ShowSecurityDynamicMaskingPolicyRequest();
                    request.withId("{id}");
                    try {
                       ShowSecurityDynamicMaskingPolicyResponse response =
              client.showSecurityDynamicMaskingPolicy(request);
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

<!-- PDF page 4136 -->

try:
                     request = ShowSecurityDynamicMaskingPolicyRequest()
                     request.id = "{id}"
                     response = client.show_security_dynamic_masking_policy(request)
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

                  request := &model.ShowSecurityDynamicMaskingPolicyRequest{}
                  request.Id = "{id}"
                  response, err := client.ShowSecurityDynamicMaskingPolicy(request)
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

                  200            动态数据脱敏策略

<!-- PDF page 4137 -->

状态码          描述

               400          Bad Request
