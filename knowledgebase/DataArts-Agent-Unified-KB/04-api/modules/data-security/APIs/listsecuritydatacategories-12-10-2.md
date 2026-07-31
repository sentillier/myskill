---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据分类接口"
operation_id: "ListSecurityDataCategories"
method: "GET"
path: "/v1/{project_id}/security/data-category"
risk_level: "read"
deprecated: false
source_pages: [4013, 4014, 4015, 4016, 4017, 4018, 4019]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.10.2 查询数据分类列表 - ListSecurityDataCategories

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4013 -->

## 功能介绍
              查询数据分类列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 4014 -->

●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/data-category

**表 12-293 路径参数**

               参数              是否必选            参数类型           描述

               project_id      是               String         项目ID，获取方法请参见项目ID
                                                              和账号ID。

**表 12-294 Query 参数**

               参数              是否必选            参数类型           描述

               limit           否               Integer        每页显示的条目数量。

               offset          否               Integer        偏移量，表示从此偏移量开始查
                                                              询，该值大于等于0。

## 请求参数

**表 12-295 请求 Header 参数**

               参数              是否必选            参数类型           描述

               workspace       是               String         工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Auth-Token    是               String         IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-296 响应 Body 参数**

               参数                  参数类型                  描述

               total               Integer               数据分类总的数量

<!-- PDF page 4015 -->

参数                参数类型                描述

               category_groups   Array of            数据分类列表
                                 DataCategoryDT
                                 O objects

**表 12-297 DataCategoryDTO**

               参数                参数类型                描述

               category_id       String              分类id

               category_name     String              分类名称

               description       String              分类描述

               category_level    Integer             分类层级

               rule_list         Array of            识别规则
                                 DataClassificatio
                                 nRuleQueryDTO
                                 objects

               root_id           String              分类树根节点

               parent_id         String              父分类节点

               category_path     String              分类树路径

               create_by         String              创建者

               create_time       Integer             创建时间

               update_by         String              更新者

               update_time       Integer             更新时间

               project_id        String              项目id

               instance_id       String              实例id

               synchronize       Boolean             同步（默认都同步资产）

               children          Array of            子分类
                                 DataCategoryDT
                                 O objects

**表 12-298 DataClassificationRuleQueryDTO**

               参数                参数类型                描述

               uuid              String              规则ID。

               rule_type         String              规则类型, CUSTOM, BUILTIN

<!-- PDF page 4016 -->

参数                  参数类型       描述

               secrecy_level       String     密级名称。

               secrecy_level_num   Long       密级层级。

               name                String     规则名称。

               guid                String     guid。

               enable              Boolean    规则是否开启。

               method              String     规则方式, REGULAR, NONE, DEFAULT,
                                              COMBINE

               content_expressio   String     内容表达式。
               n

               column_expressio    String     列表达式。
               n

               commit_expressio    String     备注表达式。
               n

               combine_expressi    String     条件表达式。
               on

               project_id          String     项目ID。

               description         String     规则描述。

               created_by          String     策略创建人。

               created_at          Long       策略创建时间。

               updated_by          String     策略更新人。

               updated_at          Long       策略更新时间。

               builtin_rule_id     String     内置规则ID。

               category_id         String     分类ID。

               instance_id         String     实例ID。

               match_type          String     匹配类型。

              状态码：400

**表 12-299 响应 Body 参数**
               参数                  参数类型       描述

               error_code          String     错误码。

               error_msg           String     错误描述。

<!-- PDF page 4017 -->

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-category

## 响应示例
              状态码：200
              OK
              {
                  "category_groups" : [ {
                    "category_id" : "555fb01bfcf04fed8623f6cfe81ef9b8",
                    "category_level" : 0,
                    "category_name" : "测试分类名",
                    "category_path" : "测试分类名",
                    "children" : [ ],
                    "create_by" : "chenxiaoyu",
                    "create_time" : 1717055180592,
                    "description" : "this is a example catagory",
                    "instance_id" : "dd97167b873d4a79b2aad54d4370a3bc",
                    "parent_id" : "-1,",
                    "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
                    "root_id" : "555fb01bfcf04fed8623f6cfe81ef9b8",
                    "rule_list" : null,
                    "synchronize" : false,
                    "update_by" : null,
                    "update_time" : null
                  } ],
                  "total" : 1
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

              public class ListSecurityDataCategoriesSolution {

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

<!-- PDF page 4018 -->

DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ListSecurityDataCategoriesRequest request = new ListSecurityDataCategoriesRequest();
                      try {
                         ListSecurityDataCategoriesResponse response = client.listSecurityDataCategories(request);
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

                  try:
                     request = ListSecurityDataCategoriesRequest()
                     response = client.list_security_data_categories(request)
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

<!-- PDF page 4019 -->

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

                  request := &model.ListSecurityDataCategoriesRequest{}
                  response, err := client.ListSecurityDataCategories(request)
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
