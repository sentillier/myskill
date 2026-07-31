---
service: "DataArts Studio"
kind: "api"
module: "data-catalog"
section: "统计资产接口"
operation_id: "ShowBusinessAssetsStatistic"
method: "GET"
path: "/v3/{project_id}/asset/statistic/assets/business-assets"
risk_level: "read"
deprecated: false
source_pages: [3044, 3045, 3046, 3047, 3048, 3049, 3050]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 10.3.2 获取业务资产统计信息 - ShowBusinessAssetsStatistic

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3044 -->

## 功能介绍
              获取业务资产统计信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 3045 -->

## URI
              GET /v3/{project_id}/asset/statistic/assets/business-assets

**表 10-52 路径参数**
               参数               是否必选              参数类型            描述

               project_id       是                 String          项目ID，获取方法请参见项目ID
                                                                  和账号ID。

**表 10-53 Query 参数**
               参数               是否必选              参数类型            描述

               offset           否                 Integer         分页参数，查询偏移量，默认查
                                                                  询所有。

               limit            否                 Integer         分页参数，每页数量，默认查询
                                                                  所有。

## 请求参数

**表 10-54 请求 Header 参数**
               参数               是否必选              参数类型            描述

               X-Auth-Token     是                 String          用户Token，使用Token认证时
                                                                  必选。通过调用IAM服务的“获
                                                                  取用户Token”接口获取响应消
                                                                  息头中X-Subject-Token的值。

               workspace        是                 String          工作空间ID，获取方法请参见实
                                                                  例ID和工作空间ID。

## 响应参数
              状态码：200

**表 10-55 响应 Body 参数**
               参数                   参数类型                    描述

               count                Integer                 主题域分组的总数。

               subject_area_grou    Array of                主题域分组的统计信息。
               p_statistics         L1Statistic
                                    objects

<!-- PDF page 3046 -->

**表 10-56 L1Statistic**

               参数                   参数类型          描述

               subject_area_grou    String        主题域分组名称。
               p_name

               subject_area_grou    String        主题域分组英文名称。
               p_name_en

               subject_area_grou    String        主题域分组的guid。
               p_guid

               ordinal              Integer       主题域分组序号。

               subject_area_coun    Integer       主题总数。
               t

               business_object_c    Integer       业务对象总数。
               ount

               logic_entity_count   Integer       逻辑实体总数。

               subject_area_stati   Array of      主题统计信息。
               stics                L2Statistic
                                    objects

**表 10-57 L2Statistic**

               参数                   参数类型          描述

               subject_area_nam     String        主题名称。
               e

               subject_area_guid    String        主题的guid。

               ordinal              Integer       主题序号。

               business_object_c    Integer       业务对象总数。
               ount

               logic_entity_count   Integer       逻辑实体总数。

              状态码：400

**表 10-58 响应 Body 参数**

               参数                   参数类型          描述

               error_code           String        错误码。

               error_msg            String        错误描述。

<!-- PDF page 3047 -->

状态码：401

**表 10-59 响应 Body 参数**
                  参数                      参数类型                     描述

                  error_code              String                   错误码。

                  error_msg               String                   错误描述。

              状态码：403

**表 10-60 响应 Body 参数**
                  参数                      参数类型                     描述

                  error_code              String                   错误码。

                  error_msg               String                   错误描述。

              状态码：404

**表 10-61 响应 Body 参数**
                  参数                      参数类型                     描述

                  error_code              String                   错误码。

                  error_msg               String                   错误描述。

## 请求示例
              无

## 响应示例
              状态码：200
              Business assets statistic。
              {
                  "count" : 1,
                  "subject_area_group_statistics" : [ {
                   "subject_area_group_name" : "subject_area_group",
                   "subject_area_group_name_en" : "subject_area_group",
                   "subject_area_group_guid" : "ea60986c-7de3-4743-9ae3-2b3d8b030366",
                   "ordinal" : 1,
                   "subject_area_count" : 1,
                   "business_object_count" : 1,
                   "logic_entity_count" : 1,
                   "subject_area_statistics" : [ {
                     "subject_area_name" : "subject_area",
                     "subject_area_guid" : "e80d6b75-83a9-40aa-b621-59188690d28a",

<!-- PDF page 3048 -->

"business_object_count" : 1,
                     "logic_entity_count" : 1,
                     "ordinal" : 1
                   }]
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

              public class ShowBusinessAssetsStatisticSolution {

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
                       ShowBusinessAssetsStatisticRequest request = new ShowBusinessAssetsStatisticRequest();
                       try {
                          ShowBusinessAssetsStatisticResponse response = client.showBusinessAssetsStatistic(request);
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

<!-- PDF page 3049 -->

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
                   request = ShowBusinessAssetsStatisticRequest()
                   response = client.show_business_assets_statistic(request)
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

                request := &model.ShowBusinessAssetsStatisticRequest{}
                response, err := client.ShowBusinessAssetsStatistic(request)

<!-- PDF page 3050 -->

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

                  200            Business assets statistic。

                  400            BadRequest。

                  401            Unauthorized。

                  403            Forbidden。

                  404            Not Found
