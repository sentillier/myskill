---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "审批管理接口"
operation_id: "BatchPublish"
method: "POST"
path: "/v2/{project_id}/design/approvals/batch-publish"
risk_level: "write"
deprecated: false
source_pages: [1233, 1234, 1235, 1236, 1237, 1238, 1239, 1240, 1241, 1242, 1243, 1244, 1245]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.8.4 批量发布 - BatchPublish

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1233 -->

## 功能介绍
              批量发布。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/approvals/batch-publish

<!-- PDF page 1234 -->

**表 8-390 路径参数**
               参数              是否必选       参数类型        描述

               project_id      是          String      项目ID，获取方法请参见项目ID
                                                      和账号ID。

## 请求参数

**表 8-391 请求 Header 参数**
               参数              是否必选       参数类型        描述

               X-Auth-Token    是          String      IAM Token，通过调用IAM服务
                                                      获取用户Token接口获取（响应
                                                      消息头中X-Subject-Token的
                                                      值）
                                                      使用Token认证时必选。

               workspace       是          String      工作空间ID，获取方法请参见实
                                                      例ID和工作空间ID。

               X-Project-Id    否          String      项目ID，获取方法请参见项目ID
                                                      和账号ID。
                                                      多project场景采用AK/SK认证的
                                                      接口请求，则该字段必选。

               Content-Type    否          String      默认值：application/
                                                      json;charset=UTF-8
                                                      可选，有Body体的情况下必
                                                      选，没有Body体则无需填写和
                                                      校验。

**表 8-392 请求 Body 参数**
               参数              是否必选       参数类型        描述

               biz_infos       是          Array of    业务信息列表。
                                          BizInfoVO
                                          objects

               approver_user   是          String      审批人ID。
               _id

               approver_user   是          String      审批人姓名。
               _name

               email           否          String      审批人邮箱，仅在创建审批人时
                                                      填写。

<!-- PDF page 1235 -->

参数              是否必选       参数类型      描述

               fast_approval   否          Boolean   快速审批，非正式场景，用于快
                                                    速上手体验，仅在当前用户有审
                                                    批权限时提供。

               schedule_time   否          String    作业调度时间。格式参照：
                                                    30_18，表示18点30分。

               env_type        否          String    开发生产环境类型。
                                                    枚举值：
                                                    ● INVALID_TYPE: 无效环境
                                                    ● DEV_TYPE: 开发环境
                                                    ● PROD_TYPE: 生产环境
                                                    ● DEV_PROD_TYPE: 开发生产
                                                      环境

**表 8-393 BizInfoVO**
               参数              是否必选       参数类型      描述

               biz_id          是          String    业务ID，ID字符串。

<!-- PDF page 1236 -->

参数         是否必选       参数类型     描述

               biz_type   是          String   业务实体类型。
                                              枚举值：
                                              ● AGGREGATION_LOGIC_TAB
                                                LE: 汇总表
                                              ● ATOMIC_INDEX: 原子指标
                                              ● ATOMIC_METRIC: 原子指标
                                                （新）
                                              ● BIZ_CATALOG: 流程架构目
                                                录
                                              ● BIZ_METRIC: 业务指标
                                              ● CODE_TABLE: 码表
                                              ● COMMON_CONDITION: 通
                                                用限定
                                              ● COMPOSITE_METRIC: 复合
                                                指标（新）
                                              ● COMPOUND_METRIC: 复合
                                                指标
                                              ● CONDITION_GROUP: 限定
                                                分组
                                              ● DEGENERATE_DIMENSION:
                                                退化维度
                                              ● DERIVATIVE_INDEX: 衍生指
                                                标
                                              ● DERIVED_METRIC: 衍生指标
                                                （新）
                                              ● DIMENSION: 维度
                                              ● DIMENSION_ATTRIBUTE:
                                                维度属性
                                              ● DIMENSION_HIERARCHIES:
                                                维度层级
                                              ● DIMENSION_LOGIC_TABLE:
                                                维度表
                                              ● DIMENSION_TABLE_ATTRIB
                                                UTE: 维度属性
                                              ● DIRECTORY: 目录
                                              ● FACT_ATTRIBUTE: 事实表属
                                                性
                                              ● FACT_DIMENSION: 事实表
                                                维度
                                              ● FACT_LOGIC_TABLE: 事实表
                                              ● FACT_MEASURE: 事实表度
                                                量

<!-- PDF page 1237 -->

参数         是否必选       参数类型     描述

                                              ● FUNCTION: 函数
                                              ● INFO_ARCH: 信息架构（批
                                                量修改主题使用）
                                              ● MODEL: 模型
                                              ● QUALITY_RULE: 质量规则
                                              ● SECRECY_LEVEL: 密级
                                              ● STANDARD_ELEMENT: 数据
                                                标准
                                              ● STANDARD_ELEMENT_TEM
                                                PLATE: 数据标准模板
                                              ● SUBJECT: 主题
                                              ● SUMMARY_DIMENSION_AT
                                                TRIBUTE: 汇总表维度属性
                                              ● SUMMARY_INDEX: 汇总表
                                                指标属性
                                              ● SUMMARY_TIME: 汇总表时
                                                间周期属性
                                              ● TABLE_MODEL: 关系模型
                                                （逻辑模型/物理模型）
                                              ● TABLE_MODEL_ATTRIBUTE:
                                                关系模型属性（逻辑模型/物
                                                理模型）
                                              ● TABLE_MODEL_LOGIC: 逻辑
                                                实体
                                              ● TABLE_TYPE: 表类型
                                              ● TAG: 标签
                                              ● TIME_CONDITION: 时间限
                                                定

               env_type   否          String   开发生产环境类型。
                                              枚举值：
                                              ● INVALID_TYPE: 无效环境
                                              ● DEV_TYPE: 开发环境
                                              ● PROD_TYPE: 生产环境
                                              ● DEV_PROD_TYPE: 开发生产
                                                环境

## 响应参数
              状态码：200

<!-- PDF page 1238 -->

**表 8-394 响应 Body 参数**
               参数                 参数类型              描述

               data               data object       批量发布的返回结果，成功的个数。

**表 8-395 data**
               参数                 参数类型              描述

               value              BatchOperationV   批量发布操作返回结果
                                  O object

**表 8-396 BatchOperationVO**
               参数                 参数类型              描述

               id                 String            批量审批ID，ID字符串。

               tenant_id          String            项目ID。

               group_id           String            组ID，ID字符串。

               biz_name           String            业务名。

               biz_id             String            业务ID，ID字符串。

               operation_status   String            操作结果类型枚举。RUNNING(运行
                                                    中)、SUCCESS(操作成功)、FAILED(操
                                                    作失败)。
                                                    枚举值：
                                                    ● RUNNING: 运行中
                                                    ● SUCCESS: 操作成功
                                                    ● FAILED: 操作失败

               operation_type     String            批量操作类型。
                                                    枚举值：
                                                    ● PUBLISH: 发布
                                                    ● APPROVAL: 审批
                                                    ● ER_REVERSE_DB: 关系建模逆向数据
                                                      库
                                                    ● TRANSFORM_LOGIC_MODEL: 逻辑
                                                      模型转物理模型

               biz_info           String            业务详情。

               create_by          String            创建人。

               remark             String            remark信息。

<!-- PDF page 1239 -->

参数             参数类型              描述

               total          Integer           总数。

               success        Integer           操作成功个数。

               failed         Integer           操作失败个数。

               rate           String            当前进度。

               logs           String            日志。

               groups         Array of          分组信息。
                              BatchOperationV
                              O objects

              状态码：400

**表 8-397 响应 Body 参数**

               参数             参数类型              描述

               error_code     String            错误码，如DS.6000，请求处理失败。

               error_msg      String            错误信息。

               data           Object            返回的数据信息。

              状态码：401

**表 8-398 响应 Body 参数**

               参数             参数类型              描述

               error_code     String            错误码，如DS.6000，请求处理失败。

               error_msg      String            错误信息。

               data           Object            返回的数据信息。

              状态码：403

**表 8-399 响应 Body 参数**

               参数             参数类型              描述

               error_code     String            错误码，如DS.6000，请求处理失败。

               error_msg      String            错误信息。

<!-- PDF page 1240 -->

参数                       参数类型                    描述

                  data                     Object                  返回的数据信息。

              状态码：404

**表 8-400 响应 Body 参数**

                  参数                       参数类型                    描述

                  error_code               String                  错误码，如DS.6000，请求处理失败。

                  error_msg                String                  错误信息。

                  data                     Object                  返回的数据信息。

## 请求示例
              根据物理模型ID，批量发布物理模型。
              POST https://{endpoint}/v2/{project_id}/design/approvals/batch-publish?from=standard

              {
                  "biz_infos" : [ {
                    "biz_id" : "1222853173564289024",
                    "biz_type" : "TABLE_MODEL"
                  }, {
                    "biz_id" : "1229920251379118081",
                    "biz_type" : "TABLE_MODEL"
                  } ],
                  "approver_user_id" : "0833a573fe80d5401f6dc010a775569a",
                  "approver_user_name" : "test_user",
                  "email" : null,
                  "fast_approval" : true,
                  "schedule_time" : "00_00"
              }

## 响应示例
              状态码：200
              Success，返回data数据是 BatchOperationVO对象，批量对象在
              BatchOperationVO.group属性中。
              {
                  "data" : {
                   "value" : {
                    "id" : null,
                    "tenant_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "group_id" : "1230938450061053952",
                    "biz_name" : null,
                    "biz_id" : null,
                    "operation_status" : "SUCCESS",
                    "operation_type" : "PUBLISH",
                    "biz_info" : null,
                    "create_by" : "test_user",
                    "remark" : null,
                    "total" : 2,

<!-- PDF page 1241 -->

"success" : 2,
                          "failed" : 0,
                          "rate" : "1.00",
                          "logs" : null,
                          "groups" : [ {
                            "id" : "1230938456012771328",
                            "tenant_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                            "group_id" : "1230938450061053952",
                            "biz_name" : "test_czh_0328",
                            "biz_id" : "1222853173564289024",
                            "operation_status" : "SUCCESS",
                            "operation_type" : "PUBLISH",
                            "biz_info" : "{}",
                            "create_by" : "test_user",
                            "remark" : "PASSED",
                            "total" : 0,
                            "success" : 0,
                            "failed" : 0,
                            "rate" : null,
                            "logs" : null,
                            "groups" : null
                          }, {
                            "id" : "1230938456012771329",
                            "tenant_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                            "group_id" : "1230938450061053952",
                            "biz_name" : "test_czh_0416",
                            "biz_id" : "1229920251379118081",
                            "operation_status" : "SUCCESS",
                            "operation_type" : "PUBLISH",
                            "biz_info" : "{}",
                            "create_by" : "test_user",
                            "remark" : "PASSED",
                            "total" : 0,
                            "success" : 0,
                            "failed" : 0,
                            "rate" : null,
                            "logs" : null,
                            "groups" : null
                          }]
                      }
                  }
              }

              状态码：400

              BadRequest
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user request is illegal."
              }

              状态码：401

              Unauthorized
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "User authentication failed."
              }

              状态码：403

              Forbidden
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

<!-- PDF page 1242 -->

状态码：404
              Not Found
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The User Request API does not exist."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              根据物理模型ID，批量发布物理模型。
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

              public class BatchPublishSolution {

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
                      BatchPublishRequest request = new BatchPublishRequest();
                      ApprovalBatchParam body = new ApprovalBatchParam();
                      List<BizInfoVO> listbodyBizInfos = new ArrayList<>();
                      listbodyBizInfos.add(
                          new BizInfoVO()
                            .withBizId("1222853173564289024")
                            .withBizType(BizInfoVO.BizTypeEnum.fromValue("TABLE_MODEL"))
                      );
                      listbodyBizInfos.add(
                          new BizInfoVO()
                            .withBizId("1229920251379118081")
                            .withBizType(BizInfoVO.BizTypeEnum.fromValue("TABLE_MODEL"))
                      );
                      body.withScheduleTime("00_00");
                      body.withFastApproval(true);

<!-- PDF page 1243 -->

body.withApproverUserName("test_user");
                      body.withApproverUserId("0833a573fe80d5401f6dc010a775569a");
                      body.withBizInfos(listbodyBizInfos);
                      request.withBody(body);
                      try {
                         BatchPublishResponse response = client.batchPublish(request);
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
              根据物理模型ID，批量发布物理模型。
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
                     request = BatchPublishRequest()
                     listBizInfosbody = [
                         BizInfoVO(
                            biz_id="1222853173564289024",
                            biz_type="TABLE_MODEL"
                         ),
                         BizInfoVO(
                            biz_id="1229920251379118081",
                            biz_type="TABLE_MODEL"
                         )
                     ]
                     request.body = ApprovalBatchParam(
                         schedule_time="00_00",
                         fast_approval=True,
                         approver_user_name="test_user",
                         approver_user_id="0833a573fe80d5401f6dc010a775569a",
                         biz_infos=listBizInfosbody
                     )

<!-- PDF page 1244 -->

response = client.batch_publish(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据物理模型ID，批量发布物理模型。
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

                request := &model.BatchPublishRequest{}
                bizTypeBizInfos:= model.GetBizInfoVoBizTypeEnum().TABLE_MODEL
                bizTypeBizInfos1:= model.GetBizInfoVoBizTypeEnum().TABLE_MODEL
                var listBizInfosbody = []model.BizInfoVo{
                    {
                       BizId: "1222853173564289024",
                       BizType: &bizTypeBizInfos,
                    },
                    {
                       BizId: "1229920251379118081",
                       BizType: &bizTypeBizInfos1,
                    },
                }
                scheduleTimeApprovalBatchParam:= "00_00"
                fastApprovalApprovalBatchParam:= true
                request.Body = &model.ApprovalBatchParam{
                    ScheduleTime: &scheduleTimeApprovalBatchParam,
                    FastApproval: &fastApprovalApprovalBatchParam,
                    ApproverUserName: "test_user",
                    ApproverUserId: "0833a573fe80d5401f6dc010a775569a",
                    BizInfos: listBizInfosbody,
                }
                response, err := client.BatchPublish(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)

<!-- PDF page 1245 -->

} else {
                     fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码            描述

                  200            Success，返回data数据是 BatchOperationVO对象，批量对象在
                                 BatchOperationVO.group属性中。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden

                  404            Not Found
