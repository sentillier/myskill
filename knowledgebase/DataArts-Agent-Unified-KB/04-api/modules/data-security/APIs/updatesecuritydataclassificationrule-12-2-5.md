---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "识别规则接口"
operation_id: "UpdateSecurityDataClassificationRule"
method: "PUT"
path: "/v1/{project_id}/security/data-classification/rule/{id}"
risk_level: "write"
deprecated: false
source_pages: [3850, 3851, 3852, 3853, 3854, 3855, 3856, 3857]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.2.5 修改识别规则接口 - UpdateSecurityDataClassificationRule

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3850 -->

## 功能介绍
              修改识别规则接口。

<!-- PDF page 3851 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v1/{project_id}/security/data-classification/rule/{id}

**表 12-129 路径参数**

               参数                是否必选            参数类型             描述

               project_id        是               String           项目ID，获取方法请参见项目ID
                                                                  和账号ID。

               id                是               String           识别规则id。

## 请求参数

**表 12-130 请求 Header 参数**

               参数                是否必选            参数类型             描述

               workspace         是               String           工作空间ID，获取方法请参见实
                                                                  例ID和工作空间ID。

               X-Auth-Token      是               String           IAM Token，通过调用IAM服务
                                                                  获取用户Token接口获取（响应
                                                                  消息头中X-Subject-Token的
                                                                  值）使用Token认证时必选。

**表 12-131 请求 Body 参数**

               参数                是否必选            参数类型             描述

               rule_type         是               String           规则类型, CUSTOM, BUILTIN

               secrecy_level_i   是               String           密级ID。
               d

<!-- PDF page 3852 -->

参数                是否必选          参数类型             描述

               name              是             String           规则名称;rule_type为CUSTOM
                                                                时用户可自定义名称,rule_type
                                                                为BUILTIN时输入的名称需要和
                                                                内置模板中的名称一致。

               method            否             String           规则方式, REGULAR, NONE,
                                                                DEFAULT, COMBINE

               content_expre     否             String           内容表达式;只有当rule_type为
               ssion                                            CUSTOM且method为REGULAR
                                                                时才需要此参数。

               column_expre      否             String           列表达式;只有当rule_type为
               ssion                                            CUSTOM且method为REGULAR
                                                                时才需要此参数。

               commit_expre      否             String           备注表达式;只有当rule_type为
               ssion                                            CUSTOM且method为REGULAR
                                                                时才需要此参数。

               builtin_rule_id   否             String           内置规则id,只有当rule_type为
                                                                BUILTIN时才需要此参数。

               description       否             String           规则描述。

               category_id       否             String           分类ID。

## 响应参数
              状态码：200

**表 12-132 响应 Body 参数**
               参数                    参数类型               描述

               uuid                  String             规则ID。

               rule_type             String             规则类型, CUSTOM, BUILTIN

               secrecy_level         String             密级名称。

               secrecy_level_num     Long               密级层级。

               name                  String             规则名称。

               guid                  String             guid。

               enable                Boolean            规则是否开启。

               method                String             规则方式, REGULAR, NONE, DEFAULT,
                                                        COMBINE

<!-- PDF page 3853 -->

参数                       参数类型                     描述

                  content_expressio        String                   内容表达式。
                  n

                  column_expressio         String                   列表达式。
                  n

                  commit_expressio         String                   备注表达式。
                  n

                  combine_expressi         String                   条件表达式。
                  on

                  project_id               String                   项目ID。

                  description              String                   规则描述。

                  created_by               String                   策略创建人。

                  created_at               Long                     策略创建时间。

                  updated_by               String                   策略更新人。

                  updated_at               Long                     策略更新时间。

                  builtin_rule_id          String                   内置规则ID。

                  category_id              String                   分类ID。

                  instance_id              String                   实例ID。

                  match_type               String                   匹配类型。

              状态码：400

**表 12-133 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码。

                  error_msg                String                   错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-classification/rule/
              8a9480a58b0d64a1018b137553670006

              {
                  "rule_type" : "CUSTOM",
                  "secrecy_level_id" : "8a9480ad7e992660017e9a381244000d",
                  "category_id" : "0cce38e7c28547828905ae9e4f10a4bf",
                  "name" : "matchRules",
                  "method" : "REGULAR",
                  "description" : "testModifyDesc",

<!-- PDF page 3854 -->

"content_expression" : "testExpression"
              }

## 响应示例
              状态码：200
              ok
              {
                  "builtin_rule_id" : null,
                  "category_id" : "0cce38e7c28547828905ae9e4f10a4bf",
                  "column_expression" : null,
                  "commit_expression" : null,
                  "content_expression" : ".*",
                  "created_at" : 1698633124002,
                  "created_by" : "chenxiaoyu",
                  "description" : "",
                  "enable" : true,
                  "guid" : null,
                  "instance_id" : "dd97167b873d4a79b2aad54d4370a3bc",
                  "match_type" : null,
                  "method" : "REGULAR",
                  "name" : "matchRules",
                  "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
                  "rule_type" : "CUSTOM",
                  "secrecy_level" : "asd",
                  "secrecy_level_num" : 1,
                  "updated_at" : 1698633124002,
                  "updated_by" : "chenxiaoyu",
                  "uuid" : "8a94800e8b753a35018b7e6be6950023"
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

              public class UpdateSecurityDataClassificationRuleSolution {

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

<!-- PDF page 3855 -->

DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                          .withCredential(auth)
                          .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                          .build();
                    UpdateSecurityDataClassificationRuleRequest request = new
              UpdateSecurityDataClassificationRuleRequest();
                    request.withId("{id}");
                    DataClassificationRuleOperateDTO body = new DataClassificationRuleOperateDTO();
                    body.withCategoryId("0cce38e7c28547828905ae9e4f10a4bf");
                    body.withDescription("testModifyDesc");
                    body.withContentExpression("testExpression");
                    body.withMethod(DataClassificationRuleOperateDTO.MethodEnum.fromValue("REGULAR"));
                    body.withName("matchRules");
                    body.withSecrecyLevelId("8a9480ad7e992660017e9a381244000d");
                    body.withRuleType(DataClassificationRuleOperateDTO.RuleTypeEnum.fromValue("CUSTOM"));
                    request.withBody(body);
                    try {
                       UpdateSecurityDataClassificationRuleResponse response =
              client.updateSecurityDataClassificationRule(request);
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
                   request = UpdateSecurityDataClassificationRuleRequest()
                   request.id = "{id}"
                   request.body = DataClassificationRuleOperateDTO(
                      category_id="0cce38e7c28547828905ae9e4f10a4bf",
                      description="testModifyDesc",
                      content_expression="testExpression",

<!-- PDF page 3856 -->

method="REGULAR",
                      name="matchRules",
                      secrecy_level_id="8a9480ad7e992660017e9a381244000d",
                      rule_type="CUSTOM"
                   )
                   response = client.update_security_data_classification_rule(request)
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

                request := &model.UpdateSecurityDataClassificationRuleRequest{}
                request.Id = "{id}"
                categoryIdDataClassificationRuleOperateDto:= "0cce38e7c28547828905ae9e4f10a4bf"
                descriptionDataClassificationRuleOperateDto:= "testModifyDesc"
                contentExpressionDataClassificationRuleOperateDto:= "testExpression"
                methodDataClassificationRuleOperateDto:=
              model.GetDataClassificationRuleOperateDtoMethodEnum().REGULAR
                request.Body = &model.DataClassificationRuleOperateDto{
                    CategoryId: &categoryIdDataClassificationRuleOperateDto,
                    Description: &descriptionDataClassificationRuleOperateDto,
                    ContentExpression: &contentExpressionDataClassificationRuleOperateDto,
                    Method: &methodDataClassificationRuleOperateDto,
                    Name: "matchRules",
                    SecrecyLevelId: "8a9480ad7e992660017e9a381244000d",
                    RuleType: model.GetDataClassificationRuleOperateDtoRuleTypeEnum().CUSTOM,
                }
                response, err := client.UpdateSecurityDataClassificationRule(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)

<!-- PDF page 3857 -->

}
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码          描述

                  200          ok

                  400          Bad Request
