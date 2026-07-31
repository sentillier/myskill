---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "血缘信息"
operation_id: "ShowUnrelatedTable"
method: "POST"
path: "/v3/{project_id}/lineage/search/unrelated/table"
risk_level: "write"
deprecated: false
source_pages: [3132, 3133, 3134, 3135, 3136, 3137, 3138, 3139, 3140, 3141]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.8.1 无血缘关系表查询 - ShowUnrelatedTable

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3132 -->

## 功能介绍
              无血缘关系表查询，请求参数classification、type_names、connection_names、
              query需至少指定一个。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v3/{project_id}/lineage/search/unrelated/table

**表 10-182 路径参数**
               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

## 请求参数

**表 10-183 请求 Header 参数**
               参数              是否必选            参数类型            描述

               X-Auth-Token    是               String          用户Token，使用Token认证时
                                                               必选。通过调用IAM服务的“获
                                                               取用户Token”接口获取响应消
                                                               息头中X-Subject-Token的值。

               workspace       是               String          工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

**表 10-184 请求 Body 参数**
               参数              是否必选            参数类型            描述

               attributes      否               Object          属性。

<!-- PDF page 3133 -->

参数                是否必选       参数类型       描述

               classifications   否          Array of   分类。
                                            strings

               connection_n      否          Array of   数据连接。
               ames                         strings

               exclude_classif 否            Boolean    是否排除分类。
               ications

               exclude_securi    否          Boolean    是否排除密级。
               ty_levels

               exclude_tags      否          Boolean    是否排除标签。

               include_classif   否          Boolean    包含分类属性。
               ication_attrib
               utes

               include_sub_cl    否          Boolean    包含子分类。
               assifications

               limit             否          Integer    分页参数，每页限制数量，默认
                                                       查询所有。

               offset            否          Integer    分页参数，偏移量，默认查询所
                                                       有。

               order             否          String     排序方式。

               query             否          String     查询参数。

               search_name_      否          Boolean    是否按名称和描述搜索。
               and_descripti
               on

               security_levels   否          Array of   安全密级列表。
                                            strings

               term_names        否          Array of   标签列表。
                                            strings

               type_names        否          Array of   类型列表。
                                            strings

## 响应参数
              状态码：200

<!-- PDF page 3134 -->

**表 10-185 响应 Body 参数**
               参数                  参数类型               描述

               attributes          AttributeSearchR   属性信息。
                                   esult object

               classification      String             分类。

               count               Integer            结果总量。

               entities            Array of           资产信息。
                                   AtlasEntityHeade
                                   r objects

               full_text_result    Array of           全文结果。
                                   AtlasFullTextRes
                                   ult objects

               query_text          String             查询内容。

               query_type          String             查询类型，取值范围DSL、FULL_TEXT、
                                                      GREMLIN、BASIC、ATTRIBUTE、
                                                      RELATIONSHIP、ADVANCED。

               referred_entities   Object             Map(String, AtlasEntityHeader)，key：
                                                      guid，value：资产信息
                                                      AtlasEntityHeader。

               scroll_id           String             滚动条id。

               search_parameter    Object             参数。
               s

               type                String             类型。

**表 10-186 AttributeSearchResult**
               参数                  参数类型               描述

               name                Array of strings   名称列表。

               values              Array of objects   值列表。

**表 10-187 AtlasEntityHeader**
               参数                  参数类型               描述

               type_name           String             类型名称。

               guid                String             资产guid。

               name                String             名称。

<!-- PDF page 3135 -->

参数                   参数类型                 描述

               display_text         String               展示。

               status               String               状态。枚举值：
                                                         ● ACTIVE 正常
                                                         ● DELETED 已删除

               classification_nam   Array of strings     分类名称列表。
               es

               classifications      Array of             分类信息。
                                    AtlasClassificatio
                                    nInfo objects

               meaning_names        Array of strings     标签名称列表。

               meanings             Array of             关联任务。
                                    TermAssignment
                                    Header objects

               children             Object               实体map Map(String,
                                                         AtlasEntityHeader)。key：guid，
                                                         value：资产信息。

               attributes           Object               实体map Map(String, Object)。key：
                                                         属性名称，value：属性值。

**表 10-188 AtlasFullTextResult**
               参数                   参数类型                 描述

               entity               AtlasEntityHeade     资产信息。
                                    r object

               score                Number               数值。

**表 10-189 AtlasClassificationInfo**
               参数                   参数类型                 描述

               entity_guid          String               资产guid。

               propagate            Boolean              是否传播。

               validity_periods     Array of             时间信息。
                                    TimeBoundary
                                    objects

               type_name            String               类型名称。

<!-- PDF page 3136 -->

参数               参数类型          描述

               attributes       Object        实体map Map(String, Object)，key：
                                              属性名称，value：属性值。

**表 10-190 TimeBoundary**

               参数               参数类型          描述

               start_time       String        开始时间。

               end_time         String        结束时间。

               time_zone        String        时区。

**表 10-191 TermAssignmentHeader**

               参数               参数类型          描述

               confidence       Integer       信任id。

               steward          String        管理员。

               source           String        来源。

               status           String        状态 枚举值：DISCOVERED、
                                              PROPOSED、IMPORTED、
                                              VALIDATED、DEPRECATED、
                                              OBSOLETE、OTHER。

               create_user      String        创建人。

               expression       String        表达式。

               display_text     String        展示信息。

               term_guid        String        标签guid。

               relation_guid    String        关联guid。

              状态码：400

**表 10-192 响应 Body 参数**

               参数               参数类型          描述

               error_code       String        错误码。

               error_msg        String        错误描述。

<!-- PDF page 3137 -->

状态码：401

**表 10-193 响应 Body 参数**

                  参数                            参数类型               描述

                  error_code                    String             错误码。

                  error_msg                     String             错误描述。

              状态码：403

**表 10-194 响应 Body 参数**

                  参数                            参数类型               描述

                  error_code                    String             错误码。

                  error_msg                     String             错误描述。

              状态码：404

**表 10-195 响应 Body 参数**

                  参数                            参数类型               描述

                  error_code                    String             错误码。

                  error_msg                     String             错误描述。

## 请求示例
              {
                  "attributes" : {
                    "database" : [ "database" ],
                    "classifications" : [ ],
                    "connection_names" : [ ],
                    "exclude_classifications" : false,
                    "exclude_security_levels" : false,
                    "exclude_tags" : false,
                    "include_classification_attributes" : false,
                    "include_sub_classifications" : false,
                    "limit" : 10,
                    "offset" : 0,
                    "order" : "incr",
                    "query" : "wk_02",
                    "search_name_and_description" : true,
                    "security_levels" : [ ],
                    "term_names" : [ ],
                    "type_names" : [ ]
                  }
              }

<!-- PDF page 3138 -->

## 响应示例
              状态码：200
              OK。
              {
                "attributes" : null,
                "classification" : null,
                "count" : 78,
                "entities" : [ {
                  "attributes" : {
                    "securityLevel" : null,
                    "owner" : "DA_test",
                    "comments" : null,
                    "createTime" : 1674961143000,
                    "qualifiedName" : "wk.hive_02@hive.192.168.0.96-
              mrs_3x_autotest_do_not_del.0833a5737480d53b2f25c010dc1a7b88-workspace -
              b88c445407b24283aa949f9833a38fd8",
                    "connectionQName" : "hive@192.168.0.96-
              mrs_3x_autotest_do_not_del.0833a5737480d53b2f25c010dc1a7b88-workspace -
              b88c445407b24283aa949f9833a38fd8",
                    "name" : "hive_02",
                    "description" : null,
                    "connectionType" : "hive"
                  },
                  "children" : null,
                  "classification_names" : [ ],
                  "classifications" : null,
                  "display_text" : null,
                  "guid" : "9915ee1e-3803-4f4d-86b2-ee5dfadc0d46",
                  "meaning_names" : [ ],
                  "meanings" : [ ],
                  "name" : null,
                  "status" : "ACTIVE",
                  "type_name" : "hive_table"
                } ],
                "full_text_result" : null,
                "query_text" : "",
                "query_type" : "ADVANCED",
                "referred_entities" : null,
                "scroll_id" : null,
                "search_parameters" : null,
                "type" : null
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

              public class ShowUnrelatedTableSolution {

                  public static void main(String[] args) {

<!-- PDF page 3139 -->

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
                      ShowUnrelatedTableRequest request = new ShowUnrelatedTableRequest();
                      try {
                         ShowUnrelatedTableResponse response = client.showUnrelatedTable(request);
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
                     request = ShowUnrelatedTableRequest()
                     response = client.show_unrelated_table(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)

<!-- PDF page 3140 -->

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

                  request := &model.ShowUnrelatedTableRequest{}
                  response, err := client.ShowUnrelatedTable(request)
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

                  200            OK。

                  400            BadRequest。

                  401            Unauthorized。

                  403            Forbidden。

<!-- PDF page 3141 -->

状态码          描述

               404          Not Found。
