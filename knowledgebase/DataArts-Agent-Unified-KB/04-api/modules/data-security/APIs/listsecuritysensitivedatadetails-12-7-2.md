---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "敏感数据分布接口"
operation_id: "ListSecuritySensitiveDataDetails"
method: "GET"
path: "/v1/{project_id}/security/sensitive-data/result/details"
risk_level: "read"
deprecated: false
source_pages: [3968, 3969, 3970, 3971, 3972, 3973, 3974]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.7.2 查询敏感数据发现详情 - ListSecuritySensitiveDataDetails

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3968 -->

## 功能介绍
              查询敏感数据发现详情。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3969 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/security/sensitive-data/result/details

**表 12-247 路径参数**
               参数               是否必选             参数类型             描述

               project_id       是                String           项目ID，获取方法请参见项目ID
                                                                  和账号ID。

**表 12-248 Query 参数**
               参数               是否必选             参数类型             描述

               limit            否                Integer          每页显示的条目数量。

               offset           否                Integer          偏移量，表示从此偏移量开始查
                                                                  询，该值大于等于0。

               marker           否                String           用于游标分页，表示查询ID大于
                                                                  该值的记录（不包含该ID），仅
                                                                  支持向前翻页，且不可与offset
                                                                  参数同时使用。

               database_na      否                String           数据库名称。
               me

               find_start_tim   否                Long             敏感数据发现开始时间。
               e

               find_end_time    否                Long             敏感数据发现结束时间。

               order_by         否                String           排序字段，FIND_TIME（仅使用
                                                                  limit、offset分页时有效）。

               order_by_asc     否                Boolean          是否升序（仅指定排序参数，且
                                                                  使用limit、offset分页时有
                                                                  效）。

<!-- PDF page 3970 -->

## 请求参数

**表 12-249 请求 Header 参数**

               参数                  是否必选           参数类型          描述

               workspace           是              String        工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               X-Auth-Token        是              String        IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值）使用Token认证时必选。

## 响应参数
              状态码：200

**表 12-250 响应 Body 参数**

               参数                      参数类型                描述

               total                   Long                敏感数据发现详情总条数。

               content                 Array of            敏感数据发现列表。
                                       SensitiveDataDT
                                       O objects

               page_info               PageInfo object     使用marker分页返回的信息格式。

**表 12-251 SensitiveDataDTO**

               参数                      参数类型                描述

               id                      Long                唯一标识，自动生成的ID。

               cluster_name            String              集群名称。

               database_name           String              数据库名。

               schema_name             String              模式名。

               table_name              String              表名称。

               column_name             String              字段名称。

               rule_id                 String              规则id。

               active_flag             Integer             是否有效。1:有效 2:无效 3:待确认。

               classification_id       String              数据密级id。

               category_id             String              分类ID。

<!-- PDF page 3971 -->

参数                          参数类型                     描述

               sync_time                   Long                     同步时间。

               find_time                   Long                     最后发现时间。

               task_id                     String                   任务id。

**表 12-252 PageInfo**
               参数                          参数类型                     描述

               next_marker                 String                   返回下一页查询地址。

               previous_marker             String                   返回前一页查询地址。

               current_count               Long                     本页返回条目数量。

              状态码：400

**表 12-253 响应 Body 参数**
               参数                          参数类型                     描述

               error_code                  String                   错误码。

               error_msg                   String                   错误描述。

## 请求示例
              /v1/62099355b894428e8916573ae635f1f9/security/sensitive-data/result/details

## 响应示例
              状态码：200
              ok。

              ●    示例 1
                   {
                       "content" : [ {
                         "active_flag" : 3,
                         "category_id" : "095bb855999f4d2e9750d36eed15c041",
                         "cluster_name" : "jdbc:postgresql://127.0.0.1:8000",
                         "column_name" : "name",
                         "database_name" : "dls1",
                         "find_time" : 1747983301098,
                         "id" : 1,
                         "rule_id" : "8a94800b966bb1df01966be0c4c70007",
                         "schema_name" : "dls",
                         "sync_time" : null,
                         "table_name" : "dws_table",
                         "task_id" : "bb5497e75e65413e950c4d90cb2ff62d"
                       } ],

<!-- PDF page 3972 -->

"page_info" : null,
                          "total" : 1
                      }

              ●       示例 2

              状态码：400
              Bad Request。
              {
                  "error_code" : "DLS.8222",
                  "error_msg" : "Invalid sorting parameter. Allowed parameters are:[find_time]"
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

              public class ListSecuritySensitiveDataDetailsSolution {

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
                      ListSecuritySensitiveDataDetailsRequest request = new ListSecuritySensitiveDataDetailsRequest();
                      try {
                         ListSecuritySensitiveDataDetailsResponse response = client.listSecuritySensitiveDataDetails(request);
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

<!-- PDF page 3973 -->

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
                     request = ListSecuritySensitiveDataDetailsRequest()
                     response = client.list_security_sensitive_data_details(request)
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

<!-- PDF page 3974 -->

client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ListSecuritySensitiveDataDetailsRequest{}
                  response, err := client.ListSecuritySensitiveDataDetails(request)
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

                  200            ok。

                  400            Bad Request。
