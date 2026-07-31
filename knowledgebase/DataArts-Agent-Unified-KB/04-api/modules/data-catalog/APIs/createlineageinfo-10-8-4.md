---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "血缘信息"
operation_id: "CreateLineageInfo"
method: "POST"
path: "/v1/{project_id}/lineage/lineage-info"
risk_level: "write"
deprecated: false
source_pages: [3154, 3155, 3156, 3157, 3158, 3159, 3160, 3161]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.8.4 创建血缘信息 - CreateLineageInfo

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3154 -->

## 功能介绍
              创建血缘信息

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/lineage/lineage-info

**表 10-218 路径参数**
               参数              是否必选             参数类型       描述

               project_id      是                String     项目ID，获取方法请参见项目ID
                                                           和账号ID。

<!-- PDF page 3155 -->

## 请求参数

**表 10-219 请求 Header 参数**
               参数              是否必选       参数类型           描述

               X-Auth-Token    是          String         用户Token，使用Token认证时
                                                         必选。通过调用IAM服务的“获
                                                         取用户Token”接口获取响应消
                                                         息头中X-Subject-Token的值。

               workspace       是          String         工作空间ID，获取方法请参见实
                                                         例ID和工作空间ID

**表 10-220 请求 Body 参数**
               参数              是否必选       参数类型           描述

               cluster_id      否          String         集群id

               data_source_t   否          String         数据连接类型
               ype

               connection_id   否          String         数据连接id

               connection_n    否          String         数据连接名称
               ame

               workspace_id    否          String         工作空间id

               job_id          否          String         作业id

               node_name       否          String         算子名称

               table_lineage   否          TableLineage   血缘对象
                                          V2 object

**表 10-221 TableLineageV2**
               参数              是否必选       参数类型           描述

               input_tables    是          Array of       上游血缘表列表，列表大小：1
                                          TableInfoV2    至100
                                          objects

               output_tables   是          Array of       下游血缘表列表，列表大小：1
                                          TableInfoV2    至100
                                          objects

               column_linea    否          Array of       字段血缘列表，列表大小：0至
               ges                        ColumnLinea    100
                                          geV2 objects

<!-- PDF page 3156 -->

**表 10-222 TableInfoV2**
               参数             是否必选           参数类型          描述

               catalog        否              String        目录名称

               database       否              String        数据库名称

               schema         否              String        逻辑库名称

               table          否              String        表名称

**表 10-223 ColumnLineageV2**
               参数             是否必选           参数类型          描述

               input_column   是              Array of      上游血缘字段列表，列表大小：
               s                             ColumnDetai   1至100
                                             ls objects

               output_colum   是              Array of      下游血缘字段列表，列表大小：
               ns                            ColumnDetai   1至100
                                             ls objects

**表 10-224 ColumnDetails**
               参数             是否必选           参数类型          描述

               database       否              String        数据库名称。

               schema         否              String        逻辑库名称。

               table          否              String        表名称。

               column         否              String        字段名称。

## 响应参数
              状态码：200

**表 10-225 响应 Body 参数**
               参数                 参数类型                描述

               [数组元素]             Array of            血缘导入结果
                                  ObjectIdInfo
                                  objects

<!-- PDF page 3157 -->

**表 10-226 ObjectIdInfo**

               参数                 参数类型     描述

               name               String   作业算子名称。

               type_name          String   资产类型。

               qualified_name     String   作业资产唯一限定名称。

              状态码：400

**表 10-227 响应 Body 参数**

               参数                 参数类型     描述

               error_code         String   错误码。

               error_msg          String   错误描述。

              状态码：401

**表 10-228 响应 Body 参数**

               参数                 参数类型     描述

               error_code         String   错误码。

               error_msg          String   错误描述。

              状态码：403

**表 10-229 响应 Body 参数**

               参数                 参数类型     描述

               error_code         String   错误码。

               error_msg          String   错误描述。

              状态码：404

**表 10-230 响应 Body 参数**

               参数                 参数类型     描述

               error_code         String   错误码。

<!-- PDF page 3158 -->

参数                       参数类型                     描述

                  error_msg                String                   错误描述。

## 请求示例
              {
                  "cluster_id" : "actual_cluster_id",
                  "data_source_type" : "actual_data_source_type",
                  "connection_id" : "003b3ed52daf41e6829a0bc74526f5f7",
                  "connection_name" : "dli_test",
                  "workspace_id" : "1b59d3c777ad4d619b89eeac4f3cce87",
                  "job_id" : "testJobID",
                  "node_name" : "testNodeMName",
                  "table_lineage" : {
                    "input_tables" : [ {
                      "catalog" : "spark_catalog",
                      "database" : "nbbtemp",
                      "schema" : "",
                      "table" : "origndata_typeall"
                    } ],
                    "output_tables" : [ {
                      "catalog" : "spark_catalog",
                      "database" : "nbbtemp",
                      "schema" : "",
                      "table" : "lineageTable1"
                    } ],
                    "column_lineages" : [ {
                      "input_columns" : [ {
                        "database" : "nbbtemp",
                        "schema" : "",
                        "table" : "origndata_typeall",
                        "column" : "stringf"
                      } ],
                      "output_columns" : [ {
                        "database" : "nbbtemp",
                        "schema" : "",
                        "table" : "lineageTable1",
                        "column" : "col1"
                      }]
                    }]
                  }
              }

## 响应示例
              状态码：200

              OK
              [{
               "name" : "test",
               "type_name" : "Node",
               "qualified_name" : "manual.a0683065-cfb6-42d3-
              a0ff-87b2cc5e3c79@node.0833a5737480d53b2f25c010dc1a7b88-workspace-
              ee119e8faee347a389e8c295b926331c"
              }]

SDK 代码示例
              SDK代码示例如下。

<!-- PDF page 3159 -->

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

              public class CreateLineageInfoSolution {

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
                      CreateLineageInfoRequest request = new CreateLineageInfoRequest();
                      try {
                         CreateLineageInfoResponse response = client.createLineageInfo(request);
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

<!-- PDF page 3160 -->

ak = os.environ["CLOUD_SDK_AK"]
                  sk = os.environ["CLOUD_SDK_SK"]
                  projectId = "{project_id}"

                  credentials = BasicCredentials(ak, sk, projectId)

                  client = DataArtsStudioClient.new_builder() \
                     .with_credentials(credentials) \
                     .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = CreateLineageInfoRequest()
                     response = client.create_lineage_info(request)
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

                  request := &model.CreateLineageInfoRequest{}
                  response, err := client.CreateLineageInfo(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 3161 -->

## 状态码
               状态码          描述

               200          OK

               400          BadRequest

               401          Unauthorized

               403          Forbidden

               404          Not Found
