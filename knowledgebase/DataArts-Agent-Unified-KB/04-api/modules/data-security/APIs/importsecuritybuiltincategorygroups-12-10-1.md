---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据分类接口"
operation_id: "ImportSecurityBuiltinCategoryGroups"
method: "POST"
path: "/v1/{project_id}/security/data-category/import-builtin-category"
risk_level: "write"
deprecated: false
source_pages: [4006, 4007, 4008, 4009, 4010, 4011, 4012, 4013]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.10.1 导入预置分类 - ImportSecurityBuiltinCategoryGroups

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 4006 -->

## 功能介绍
              导入预置分类。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/data-category/import-builtin-category

**表 12-284 路径参数**

               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

<!-- PDF page 4007 -->

## 请求参数

**表 12-285 请求 Header 参数**

               参数                是否必选          参数类型           描述

               workspace         是             String         工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Auth-Token      是             String         IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）使用Token认证时必选。

               X-Language        是             String         请求语言
                                                              ● zh-cn 中文
                                                              ● en-us 英文

**表 12-286 请求 Body 参数**

               参数                是否必选          参数类型           描述

               rule_secrecy_l    否             Array of       规则对应密级的列表，需要将所
               evel_list                       ImportRuleS    有未导入的内置规则导入。
                                               ecrecyLevelD
                                               to objects

**表 12-287 ImportRuleSecrecyLevelDto**

               参数                是否必选          参数类型           描述

               builtin_rule_id   否             String         内置规则模板id。

               secrecy_level     否             String         密级id，获取方法请参见获取数
                                                              据密级。

## 响应参数
              状态码：200

**表 12-288 响应 Body 参数**

               参数                    参数类型               描述

               result                Array of           导入结果。
                                     ImportDefaultCa
                                     tegoryResultDto
                                     objects

<!-- PDF page 4008 -->

**表 12-289 ImportDefaultCategoryResultDto**
               参数                 参数类型              描述

               import_status      String            导入状态
                                                    ● success 导入成功
                                                    ● failed 导入失败

               import_error_mes   String            导入错误原因。
               sage

               children           Array of          子分类导入结果。
                                  ImportDefaultCa
                                  tegoryResultDto
                                  objects

               rule_result        Array of          此分类绑定的规则导入的结果。
                                  ImportDefaultRu
                                  leResultDto
                                  objects

               uuid               String            数据分类id。

               name               String            数据分类名称。

               description        String            数据分类描述。

**表 12-290 ImportDefaultRuleResultDto**
               参数                 参数类型              描述

               import_status      String            导入状态
                                                    ● success 导入成功
                                                    ● failed 导入失败

               import_error_mes   String            导入错误原因。
               sage

               uuid               String            内置规则模板id。

               import_data_classif ImportDataClassif 导入成功的识别规则。
               ication_rule        icationRuleDto
                                   object

               rule_name          String            数据识别规则名称。

               rule_type          String            数据识别规则类型
                                                    ● REGEX 正则表达式
                                                    ● KEYWORD 关键字

<!-- PDF page 4009 -->

参数                    参数类型            描述

               rule_desc             String          规则描述。

               rule_name_en          String          英文名称。

               rule_desc_en          String          英文描述。

               country               String          规则所属地区。

**表 12-291 ImportDataClassificationRuleDto**

               参数                    参数类型            描述

               uuid                  String          数据识别规则id。

               classification_type   String          识别规则类型
                                                     ● BUILTIN 内置
                                                     ● CUSTOM 自定义

               secrecy_level         String          数据密级id。

               name                  String          数据识别规则名称。

               enable                Boolean         是否启用。

               method                String          识别规则类型
                                                     ● NONE 无
                                                     ● REGULAR 正则表达式
                                                     ● DEFAULT 默认

               description           String          描述。

               category_id           String          数据分类id。

               builtin_rule_id       String          预置规则id。

               updated_by            String          更新人。

               update_at             Long            更新时间。

               created_by            String          创建人。

               create_at             Long            创建时间。

              状态码：400

**表 12-292 响应 Body 参数**

               参数                    参数类型            描述

               error_code            String          错误码。

<!-- PDF page 4010 -->

参数                        参数类型                      描述

                  error_msg                 String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-category/import-builtin-category

              {
                  "rule_secrecy_level_list" : [ {
                   "builtin_rule_id" : "a5adcd6881f011e9a870765a9db3b202",
                   "secrecy_level" : "8a9480087df0657e017df070a7620000"
                  }]
              }

## 响应示例
              状态码：200

              OK
              {
                  "result" : [ {
                    "name" : "个人信息",
                    "children" : [ ],
                    "description" : null,
                    "import_error_message" : null,
                    "import_status" : "success",
                    "uuid" : "17fc7b0053c246518ade09feca480000",
                    "rule_result" : [ {
                      "uuid" : "a5adcb7a81f011e9a870765a9db3b202",
                      "country" : "China",
                      "import_data_classification_rule" : {
                        "builtin_rule_id" : "a5adcb7a81f011e9a870765a9db3b202",
                        "category_id" : "d4e8d3a67f984bc49907046e8fe37db0",
                        "classification_type" : "BUILTIN",
                        "create_at" : 1716773669838,
                        "created_by" : "user1",
                        "description" : "中国身份证号",
                        "enable" : true,
                        "method" : "DEFAULT",
                        "name" : "中国身份证号",
                        "secrecy_level" : "8a9481b68f7a96e7018fb7ae6814021b",
                        "update_at" : 1716773669838,
                        "updated_by" : "user1",
                        "uuid" : "8a9481b68f7a96e7018fb7af4bce0221"
                      },
                      "import_error_message" : null,
                      "import_status" : "success",
                      "rule_desc" : "中国身份证号",
                      "rule_desc_en" : "ID card number in (China)",
                      "rule_name" : "中国身份证号",
                      "rule_name_en" : "ID_Card_Number_(China)",
                      "rule_type" : "REGEX"
                    }]
                  }]
              }

SDK 代码示例
              SDK代码示例如下。

<!-- PDF page 4011 -->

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

              public class ImportSecurityBuiltinCategoryGroupsSolution {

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
                    ImportSecurityBuiltinCategoryGroupsRequest request = new
              ImportSecurityBuiltinCategoryGroupsRequest();
                    ImportBuiltinCategoryParam body = new ImportBuiltinCategoryParam();
                    List<ImportRuleSecrecyLevelDto> listbodyRuleSecrecyLevelList = new ArrayList<>();
                    listbodyRuleSecrecyLevelList.add(
                        new ImportRuleSecrecyLevelDto()
                           .withBuiltinRuleId("a5adcd6881f011e9a870765a9db3b202")
                           .withSecrecyLevel("8a9480087df0657e017df070a7620000")
                    );
                    body.withRuleSecrecyLevelList(listbodyRuleSecrecyLevelList);
                    request.withBody(body);
                    try {
                        ImportSecurityBuiltinCategoryGroupsResponse response =
              client.importSecurityBuiltinCategoryGroups(request);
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

<!-- PDF page 4012 -->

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
                   request = ImportSecurityBuiltinCategoryGroupsRequest()
                   listRuleSecrecyLevelListbody = [
                       ImportRuleSecrecyLevelDto(
                          builtin_rule_id="a5adcd6881f011e9a870765a9db3b202",
                          secrecy_level="8a9480087df0657e017df070a7620000"
                       )
                   ]
                   request.body = ImportBuiltinCategoryParam(
                       rule_secrecy_level_list=listRuleSecrecyLevelListbody
                   )
                   response = client.import_security_builtin_category_groups(request)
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

<!-- PDF page 4013 -->

WithAk(ak).
                    WithSk(sk).
                    WithProjectId(projectId).
                    Build()

                  client := dataartsstudio.NewDataArtsStudioClient(
                     dataartsstudio.DataArtsStudioClientBuilder().
                        WithRegion(region.ValueOf("<YOUR REGION>")).
                        WithCredential(auth).
                        Build())

                  request := &model.ImportSecurityBuiltinCategoryGroupsRequest{}
                  builtinRuleIdRuleSecrecyLevelList:= "a5adcd6881f011e9a870765a9db3b202"
                  secrecyLevelRuleSecrecyLevelList:= "8a9480087df0657e017df070a7620000"
                  var listRuleSecrecyLevelListbody = []model.ImportRuleSecrecyLevelDto{
                      {
                         BuiltinRuleId: &builtinRuleIdRuleSecrecyLevelList,
                         SecrecyLevel: &secrecyLevelRuleSecrecyLevelList,
                      },
                  }
                  request.Body = &model.ImportBuiltinCategoryParam{
                      RuleSecrecyLevelList: &listRuleSecrecyLevelListbody,
                  }
                  response, err := client.ImportSecurityBuiltinCategoryGroups(request)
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
                  状态码           描述

                  200           OK

                  400           Bad Request
