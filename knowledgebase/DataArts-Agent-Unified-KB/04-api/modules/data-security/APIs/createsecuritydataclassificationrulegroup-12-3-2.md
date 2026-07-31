---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "规则分组接口"
operation_id: "CreateSecurityDataClassificationRuleGroup"
method: "POST"
path: "/v1/{project_id}/security/data-classification/rule/group"
risk_level: "write"
deprecated: false
source_pages: [3893, 3894, 3895, 3896, 3897, 3898, 3899, 3900]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.3.2 创建规则分组接口 - CreateSecurityDataClassificationRuleGroup

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3893 -->

## 功能介绍
              创建规则分组接口

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/data-classification/rule/group

**表 12-168 路径参数**
               参数                是否必选           参数类型             描述

               project_id        是              String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

<!-- PDF page 3894 -->

## 请求参数

**表 12-169 请求 Header 参数**
               参数                是否必选       参数类型            描述

               workspace         是          String          工作空间ID，获取方法请参见实
                                                            例ID和工作空间ID。

               X-Auth-Token      是          String          IAM Token，通过调用IAM服务
                                                            获取用户Token接口获取（响应
                                                            消息头中X-Subject-Token的
                                                            值）使用Token认证时必选。

**表 12-170 请求 Body 参数**
               参数                是否必选       参数类型            描述

               name              是          String          规则名称

               rule_ids          是          Array of        规则id列表
                                            strings

               description       否          String          规则组描述

               create_rules      否          Array of        需要创建的规则
                                            DataClassific
                                            ationGroupC
                                            ombineRuleD
                                            TO objects

**表 12-171 DataClassificationGroupCombineRuleDTO**
               参数                是否必选       参数类型            描述

               name              是          String          规则名称

               secrecy_level_i   是          String          密级ID
               d

               combine_expr      是          String          条件表达式
               ession

               description       否          String          规则描述

               category_id       否          String          分类ID

               enable            否          Boolean         使能状态。

               method            是          String          规则方式, COMBINE

<!-- PDF page 3895 -->

参数                是否必选           参数类型            描述

               single_express    是              Array of        条件单规则
               ions                             DataClassific
                                                ationSingleR
                                                uleDTO
                                                objects

**表 12-172 DataClassificationSingleRuleDTO**

               参数                是否必选           参数类型            描述

               rule_code         是              String          规则序号,大写字母

               algorithm_typ     是              String          算法类型,
               e                                                REGEX,REGEX_INSENSITIVE,GR
                                                                OOVY,LENGTH_EQ,LENGTH_G
                                                                T,LENGTH_LT,BUILTIN

               match_type        是              String          匹配类型,
                                                                CONTENT,COLUMN,COMMIT,T
                                                                ABLE_NAME,TABLE_COMMEN
                                                                T,DATABASE_NAME

               expression        是              String          expression

               builtin_rule_id   否              String          内置规则ID

## 响应参数
              状态码：200

**表 12-173 响应 Body 参数**

               参数                    参数类型                描述

               uuid                  String              规则组ID。

               name                  String              规则组名称。

               rules                 Array of            规则实体。
                                     DataClassificatio
                                     nRuleQueryDTO
                                     objects

               description           String              规则组描述。

               created_by            String              规则组创建人。

               created_at            Long                规则组创建时间。

               updated_by            String              规则组更新人。

<!-- PDF page 3896 -->

参数                  参数类型             描述

               updated_at          Long             规则组更新时间。

               project_id          String           项目ID。

**表 12-174 DataClassificationRuleQueryDTO**

               参数                  参数类型             描述

               uuid                String           规则ID。

               rule_type           String           规则类型, CUSTOM, BUILTIN

               secrecy_level       String           密级名称。

               secrecy_level_num   Long             密级层级。

               name                String           规则名称。

               guid                String           guid。

               enable              Boolean          规则是否开启。

               method              String           规则方式, REGULAR, NONE, DEFAULT,
                                                    COMBINE

               content_expressio   String           内容表达式。
               n

               column_expressio    String           列表达式。
               n

               commit_expressio    String           备注表达式。
               n

               combine_expressi    String           条件表达式。
               on

               project_id          String           项目ID。

               description         String           规则描述。

               created_by          String           策略创建人。

               created_at          Long             策略创建时间。

               updated_by          String           策略更新人。

               updated_at          Long             策略更新时间。

               builtin_rule_id     String           内置规则ID。

               category_id         String           分类ID。

               instance_id         String           实例ID。

               match_type          String           匹配类型。

<!-- PDF page 3897 -->

状态码：400

**表 12-175 响应 Body 参数**

                  参数                        参数类型                        描述

                  error_code                String                      错误码。

                  error_msg                 String                      错误描述。

## 请求示例
              v1/0833a5737480d53b2f25c010dc1a7b88/security/data-classification/rule/group

              {
                  "name" : "Special_Administrative_Region_test",
                  "description" : "testModifyDes",
                  "rule_ids" : [ "250f1e5f6cd3d48fd4d10dbd0f94f533" ]
              }

## 响应示例
              状态码：200
              ok
              {
                  "created_at" : 1697600262611,
                  "created_by" : "ei_dayu_test_01",
                  "description" : "test",
                  "name" : "test_rule_group",
                  "project_id" : "0833a5737480d512fa51w010dc1a7b88",
                  "rules" : null,
                  "updated_at" : 1697600262611,
                  "updated_by" : "ei_dayu_test_01",
                  "uuid" : "8a125fdsesa0b421012saed35c770004"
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

              import java.util.List;
              import java.util.ArrayList;

<!-- PDF page 3898 -->

public class CreateSecurityDataClassificationRuleGroupSolution {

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
                    CreateSecurityDataClassificationRuleGroupRequest request = new
              CreateSecurityDataClassificationRuleGroupRequest();
                    DataClassificationGroupCreateDTO body = new DataClassificationGroupCreateDTO();
                    List<String> listbodyRuleIds = new ArrayList<>();
                    listbodyRuleIds.add("250f1e5f6cd3d48fd4d10dbd0f94f533");
                    body.withDescription("testModifyDes");
                    body.withRuleIds(listbodyRuleIds);
                    body.withName("Special_Administrative_Region_test");
                    request.withBody(body);
                    try {
                        CreateSecurityDataClassificationRuleGroupResponse response =
              client.createSecurityDataClassificationRuleGroup(request);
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

<!-- PDF page 3899 -->

client = DataArtsStudioClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = CreateSecurityDataClassificationRuleGroupRequest()
                   listRuleIdsbody = [
                       "250f1e5f6cd3d48fd4d10dbd0f94f533"
                   ]
                   request.body = DataClassificationGroupCreateDTO(
                       description="testModifyDes",
                       rule_ids=listRuleIdsbody,
                       name="Special_Administrative_Region_test"
                   )
                   response = client.create_security_data_classification_rule_group(request)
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

                request := &model.CreateSecurityDataClassificationRuleGroupRequest{}
                var listRuleIdsbody = []string{
                   "250f1e5f6cd3d48fd4d10dbd0f94f533",
                }
                descriptionDataClassificationGroupCreateDto:= "testModifyDes"
                request.Body = &model.DataClassificationGroupCreateDto{
                   Description: &descriptionDataClassificationGroupCreateDto,
                   RuleIds: listRuleIdsbody,
                   Name: "Special_Administrative_Region_test",
                }
                response, err := client.CreateSecurityDataClassificationRuleGroup(request)

<!-- PDF page 3900 -->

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
                  状态码             描述

                  200             ok

                  400             Bad Request
