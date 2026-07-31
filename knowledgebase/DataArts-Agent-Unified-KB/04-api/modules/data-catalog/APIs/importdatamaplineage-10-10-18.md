---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "数据地图接口"
operation_id: "ImportDataMapLineage"
method: "POST"
path: "/v1/{project_id}/datamap/lineage/import"
risk_level: "write"
deprecated: false
source_pages: [3329, 3330, 3331, 3332, 3333, 3334, 3335, 3336, 3337]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.10.18 导入血缘(邀测) - ImportDataMapLineage

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3329 -->

## 功能介绍
              血缘导入接口，一次性获取所有作业算子的血缘。该接口功能处于邀测阶段，后续将
              随功能公测将逐步开放。

<!-- PDF page 3330 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/datamap/lineage/import

**表 10-457 路径参数**
               参数               是否必选          参数类型           描述

               project_id       是             String         项目ID，获取方法请参见项目ID
                                                             和账号ID。

## 请求参数

**表 10-458 请求 Header 参数**
               参数               是否必选          参数类型           描述

               X-Auth-Token     是             String         用户Token，使用Token认证时
                                                             必选。通过调用IAM服务的“获
                                                             取用户Token”接口获取响应消
                                                             息头中X-Subject-Token的值。

               instance         是             String         实例ID，获取方法请参见实例ID
                                                             和工作空间ID。

**表 10-459 请求 Body 参数**
               参数               是否必选          参数类型           描述

               input_source_i   是             String         上游血缘sourceId。
               d

               output_source    是             String         下游血缘sourceId。
               _id

<!-- PDF page 3331 -->

参数              是否必选           参数类型          描述

               lineage_confi   是              Array of      血缘信息。
               gs                             SubNodeLine
                                              ageConfig
                                              objects

**表 10-460 SubNodeLineageConfig**
               参数              是否必选           参数类型          描述

               name            是              String        节点名称。

               sql_statement   否              String        备注血缘sql。

               input_tables    是              Array of      输入表。
                                              TableConfig
                                              objects

               output_table    是              TableConfig   输出表。
                                              object

               column_linea    否              Array of      字段血缘信息。
               ges                            ColumnLinea
                                              geConfig
                                              objects

**表 10-461 TableConfig**
               参数              是否必选           参数类型          描述

               database        否              String        数据库名称。

               schema          否              String        schema名称。

               table           否              String        表名称。

               is_exist        否              Boolean       是否存在。

**表 10-462 ColumnLineageConfig**
               参数              是否必选           参数类型          描述

               name            否              String        字段血缘节点名称。

               input_column    是              Array of      输入字段血缘信息。
               s                              ColumnConfi
                                              g objects

<!-- PDF page 3332 -->

参数                是否必选             参数类型           描述

               output_colum      是                ColumnConfi    输出字段血缘信息。
               n                                  g object

**表 10-463 ColumnConfig**

               参数                是否必选             参数类型           描述

               database          是                String         数据库名称。

               schema            否                String         schema名称。

               table             是                String         表名称。

               column            是                String         字段名称。

               is_exist          否                Boolean        是否存在。

## 响应参数
              状态码：200

**表 10-464 响应 Body 参数**

               参数                    参数类型                   描述

               guids                 Array of               血缘信息资产guids。
                                     NodeLineageGui
                                     ds objects

**表 10-465 NodeLineageGuids**

               参数                    参数类型                   描述

               node                  String                 节点guid。

               column_lineages       Array of strings       schema名称。

              状态码：400

**表 10-466 响应 Body 参数**

               参数                    参数类型                   描述

               error_code            String                 错误码。

<!-- PDF page 3333 -->

参数             参数类型      描述

               error_msg      String    错误描述。

              状态码：401

**表 10-467 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：403

**表 10-468 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：404

**表 10-469 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

              状态码：500

**表 10-470 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码。

               error_msg      String    错误描述。

<!-- PDF page 3334 -->

## 请求示例
              {
                  "input_source_id" : "hive@d66e4a53-0929-4816-b41d-09b30f54d882",
                  "output_source_id" : "hive@d66e4a53-0929-4816-b41d-09b30f54d882",
                  "lineage_configs" : [ {
                    "name" : "表级血缘1",
                    "input_tables" : [ {
                      "database" : "dls",
                      "schema" : null,
                      "table" : "test9999"
                    } ],
                    "output_table" : {
                      "database" : "dls",
                      "schema" : null,
                      "table" : "aaa448"
                    },
                    "column_lineages" : [ {
                      "name" : "字段血缘1",
                      "input_columns" : [ {
                        "database" : "dls",
                        "schema" : null,
                        "table" : "test9999",
                        "column" : "ads"
                      } ],
                      "output_column" : {
                        "database" : "dls",
                        "schema" : null,
                        "table" : "aaa448",
                        "column" : "ft_col1"
                      }
                    }]
                  }]
              }

## 响应示例
              状态码：200
              OK。
              {
                  "guids" : [ {
                   "node" : "285cde264c25d20e030e5f7822097c22",
                   "column_lineages" : [ "dd10a433e2199f8fc5f38285394c3ac4" ]
                  }]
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

              public class ImportDataMapLineageSolution {

<!-- PDF page 3335 -->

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
                      ImportDataMapLineageRequest request = new ImportDataMapLineageRequest();
                      try {
                         ImportDataMapLineageResponse response = client.importDataMapLineage(request);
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
                     request = ImportDataMapLineageRequest()
                     response = client.import_data_map_lineage(request)
                     print(response)

<!-- PDF page 3336 -->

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

                  request := &model.ImportDataMapLineageRequest{}
                  response, err := client.ImportDataMapLineage(request)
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

<!-- PDF page 3337 -->

状态码           描述

               404           Not Found。

               500           InternalServerError。
