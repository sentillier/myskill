---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "识别规则接口"
operation_id: "CheckSecurityDataClassificationCombineRule"
method: "POST"
path: "/v1/{project_id}/security/data-classification/rule/check"
risk_level: "write"
deprecated: false
source_pages: [3880, 3881, 3882, 3883, 3884, 3885, 3886, 3887]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.2.10 组合识别规则测试 - CheckSecurityDataClassificationCombineRule

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3880 -->

## 功能介绍
              组合识别规则测试

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

<!-- PDF page 3881 -->

●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/data-classification/rule/check

**表 12-155 路径参数**
               参数               是否必选            参数类型             描述

               project_id       是               String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

## 请求参数

**表 12-156 请求 Header 参数**
               参数               是否必选            参数类型             描述

               workspace        是               String           工作空间ID，获取方法请参见实
                                                                 例ID和工作空间ID。

               X-Auth-Token     是               String           IAM Token，通过调用IAM服务
                                                                 获取用户Token接口获取（响应
                                                                 消息头中X-Subject-Token的
                                                                 值）使用Token认证时必选。

**表 12-157 请求 Body 参数**
               参数               是否必选            参数类型             描述

               expression       否               String           条件表达式

               combine_inpu     否               combine_inp      模拟数据
               t_data                           ut_data
                                                object

               combine          否               Boolean          分类ID

               single_rule_ch   否               Array of         条件单规则列表
               eck_list                         DataClassific
                                                ationSingleR
                                                uleDTO
                                                objects

<!-- PDF page 3882 -->

**表 12-158 combine_input_data**

               参数                是否必选         参数类型          描述

               column_conte      否            String        字段内容模拟数据
               nt

               column_name       否            String        列名模拟数据

               column_com        否            String        列注释模拟数据
               ment

               table_comme       否            String        表注释模拟数据
               nt

               table_name        否            String        表名模拟数据

               database_na       否            String        库名模拟数据
               me

**表 12-159 DataClassificationSingleRuleDTO**

               参数                是否必选         参数类型          描述

               rule_code         是            String        规则序号,大写字母

               algorithm_typ     是            String        算法类型,
               e                                            REGEX,REGEX_INSENSITIVE,GR
                                                            OOVY,LENGTH_EQ,LENGTH_G
                                                            T,LENGTH_LT,BUILTIN

               match_type        是            String        匹配类型,
                                                            CONTENT,COLUMN,COMMIT,T
                                                            ABLE_NAME,TABLE_COMMEN
                                                            T,DATABASE_NAME

               expression        是            String        expression

               builtin_rule_id   否            String        内置规则ID

## 响应参数
              状态码：204

              No Content

              状态码：400

**表 12-160 响应 Body 参数**

               参数                    参数类型              描述

               error_code            String            错误码。

<!-- PDF page 3883 -->

参数                        参数类型                      描述

                  error_msg                 String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/data-classification/rule/{id}

              {
                  "expression" : "A&&B",
                  "combine" : true,
                  "combine_input_data" : {
                    "column_content" : "1367777xxxx",
                    "table_comment" : "TEL",
                    "column_name" : "MOL_TEL"
                  },
                  "single_rule_check_list" : [ {
                    "rule_code" : "A",
                    "algorithm_type" : "REGEX",
                    "match_type" : "CONTENT",
                    "expression" : "a*"
                  }, {
                    "rule_code" : "B",
                    "algorithm_type" : "LENGTH_EQ",
                    "match_type" : "TABLE_COMMENT",
                    "expression" : 11
                  }]
              }

## 响应示例
              无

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

              public class CheckSecurityDataClassificationCombineRuleSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");

<!-- PDF page 3884 -->

String projectId = "{project_id}";

                   ICredential auth = new BasicCredentials()
                        .withProjectId(projectId)
                        .withAk(ak)
                        .withSk(sk);

                    DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                           .withCredential(auth)
                           .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                           .build();
                    CheckSecurityDataClassificationCombineRuleRequest request = new
              CheckSecurityDataClassificationCombineRuleRequest();
                    DataClassificationCombineRuleCheckDTO body = new DataClassificationCombineRuleCheckDTO();
                    List<DataClassificationSingleRuleDTO> listbodySingleRuleCheckList = new ArrayList<>();
                    listbodySingleRuleCheckList.add(
                        new DataClassificationSingleRuleDTO()
                           .withRuleCode("A")
                           .withAlgorithmType(DataClassificationSingleRuleDTO.AlgorithmTypeEnum.fromValue("REGEX"))
                           .withMatchType(DataClassificationSingleRuleDTO.MatchTypeEnum.fromValue("CONTENT"))
                           .withExpression("a*")
                    );
                    listbodySingleRuleCheckList.add(
                        new DataClassificationSingleRuleDTO()
                           .withRuleCode("B")
                           .withAlgorithmType(DataClassificationSingleRuleDTO.AlgorithmTypeEnum.fromValue("LENGTH_E
              Q"))
                           .withMatchType(DataClassificationSingleRuleDTO.MatchTypeEnum.fromValue("TABLE_COMMENT
              "))
                           .withExpression("11")
                    );
                    DataClassificationCombineRuleCheckDTOCombineInputData combineInputDatabody = new
              DataClassificationCombineRuleCheckDTOCombineInputData();
                    combineInputDatabody.withColumnContent("1367777xxxx")
                        .withColumnName("MOL_TEL")
                        .withTableComment("TEL");
                    body.withSingleRuleCheckList(listbodySingleRuleCheckList);
                    body.withCombine(true);
                    body.withCombineInputData(combineInputDatabody);
                    body.withExpression("A&&B");
                    request.withBody(body);
                    try {
                        CheckSecurityDataClassificationCombineRuleResponse response =
              client.checkSecurityDataClassificationCombineRule(request);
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

<!-- PDF page 3885 -->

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
                   request = CheckSecurityDataClassificationCombineRuleRequest()
                   listSingleRuleCheckListbody = [
                       DataClassificationSingleRuleDTO(
                          rule_code="A",
                          algorithm_type="REGEX",
                          match_type="CONTENT",
                          expression="a*"
                       ),
                       DataClassificationSingleRuleDTO(
                          rule_code="B",
                          algorithm_type="LENGTH_EQ",
                          match_type="TABLE_COMMENT",
                          expression="11"
                       )
                   ]
                   combineInputDatabody = DataClassificationCombineRuleCheckDTOCombineInputData(
                       column_content="1367777xxxx",
                       column_name="MOL_TEL",
                       table_comment="TEL"
                   )
                   request.body = DataClassificationCombineRuleCheckDTO(
                       single_rule_check_list=listSingleRuleCheckListbody,
                       combine=True,
                       combine_input_data=combineInputDatabody,
                       expression="A&&B"
                   )
                   response = client.check_security_data_classification_combine_rule(request)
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

<!-- PDF page 3886 -->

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

                  request := &model.CheckSecurityDataClassificationCombineRuleRequest{}
                  var listSingleRuleCheckListbody = []model.DataClassificationSingleRuleDto{
                      {
                         RuleCode: "A",
                         AlgorithmType: model.GetDataClassificationSingleRuleDtoAlgorithmTypeEnum().REGEX,
                         MatchType: model.GetDataClassificationSingleRuleDtoMatchTypeEnum().CONTENT,
                         Expression: "a*",
                      },
                      {
                         RuleCode: "B",
                         AlgorithmType: model.GetDataClassificationSingleRuleDtoAlgorithmTypeEnum().LENGTH_EQ,
                         MatchType: model.GetDataClassificationSingleRuleDtoMatchTypeEnum().TABLE_COMMENT,
                         Expression: "11",
                      },
                  }
                  columnContentCombineInputData:= "1367777xxxx"
                  columnNameCombineInputData:= "MOL_TEL"
                  tableCommentCombineInputData:= "TEL"
                  combineInputDatabody := &model.DataClassificationCombineRuleCheckDtoCombineInputData{
                      ColumnContent: &columnContentCombineInputData,
                      ColumnName: &columnNameCombineInputData,
                      TableComment: &tableCommentCombineInputData,
                  }
                  combineDataClassificationCombineRuleCheckDto:= true
                  expressionDataClassificationCombineRuleCheckDto:= "A&&B"
                  request.Body = &model.DataClassificationCombineRuleCheckDto{
                      SingleRuleCheckList: &listSingleRuleCheckListbody,
                      Combine: &combineDataClassificationCombineRuleCheckDto,
                      CombineInputData: combineInputDatabody,
                      Expression: &expressionDataClassificationCombineRuleCheckDto,
                  }
                  response, err := client.CheckSecurityDataClassificationCombineRule(request)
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

                  204            No Content

<!-- PDF page 3887 -->

状态码          描述

               400          Bad Request
