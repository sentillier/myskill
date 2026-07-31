---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "概览"
operation_id: "CountTableModels"
method: "GET"
path: "/v2/{project_id}/design/table-models/statistic"
risk_level: "read"
deprecated: false
source_pages: [808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 818, 819, 820, 821, 822, 823]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.1.2 模型统计信息 - CountTableModels

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 808 -->

## 功能介绍
              单个模型中的统计信息。

<!-- PDF page 809 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/table-models/statistic

**表 8-10 路径参数**

               参数              是否必选             参数类型               描述

               project_id      是                String             项目ID，获取方法请参见项目ID
                                                                   和账号ID。

**表 8-11 Query 参数**

               参数              是否必选             参数类型               描述

               model_id        否                String             依据关系建模的模型ID查询统计
                                                                   信息，ID字符串。

## 请求参数

**表 8-12 请求 Header 参数**

               参数              是否必选             参数类型               描述

               X-Auth-Token    是                String             IAM Token，通过调用IAM服务
                                                                   获取用户Token接口获取（响应
                                                                   消息头中X-Subject-Token的
                                                                   值）
                                                                   使用Token认证时必选。

               workspace       是                String             工作空间ID，获取方法请参见实
                                                                   例ID和工作空间ID。

               X-Project-Id    否                String             项目ID，获取方法请参见项目ID
                                                                   和账号ID。
                                                                   多project场景采用AK/SK认证的
                                                                   接口请求，则该字段必选。

<!-- PDF page 810 -->

参数                是否必选              参数类型          描述

               Content-Type      否                 String        默认值：application/
                                                                 json;charset=UTF-8
                                                                 可选，有Body体的情况下必
                                                                 选，没有Body体则无需填写和
                                                                 校验。

## 响应参数
              状态码：200

**表 8-13 响应 Body 参数**

               参数                    参数类型                   描述

               data                  data object            data，统一的返回结果的最外层数据结
                                                            构。

**表 8-14 data**

               参数                    参数类型                   描述

               value                 TableModelStatis       value，统一的返回结果的外层数据结
                                     ticVO object           构。

**表 8-15 TableModelStatisticVO**

               参数                    参数类型                   描述

               total                 StatisticStandard      逻辑实体数量。
                                     CoverageVO
                                     object

               published             StatisticStandard      已发布逻辑实体数量。
                                     CoverageVO
                                     object

               sync_total            SyncStatusStatist      同步整体状态。
                                     icVO object

               physical_table        SyncStatusStatist      创建表状态。
                                     icVO object

               technical_asset       SyncStatusStatist      技术资产同步状态。
                                     icVO object

               business_asset        SyncStatusStatist      业务资产同步状态。
                                     icVO object

<!-- PDF page 811 -->

参数                  参数类型                描述

               meta_data_link      SyncStatusStatist   资产关联状态。
                                   icVO object

               data_quality        SyncStatusStatist   质量作业状态。
                                   icVO object

**表 8-16 StatisticStandardCoverageVO**
               参数                  参数类型                描述

               all_col_num         String              字段总数，ID字符串。

               col_num             String              关联标准字段数，ID字符串。

               coverage            Double              标准覆盖率。

               details             Array of            引用表数组。
                                   AllTableVO
                                   objects

**表 8-17 AllTableVO**
               参数                  参数类型                描述

               id                  String              l1的ID，ID字符串。

               name                String              l1名称。

               tb_logic_guid       String              表发布后对应的逻辑实体guid。

               quality_id          String              质量ID。

               quality_id_extend   String              质量id，扩展字段。

               reversed            Boolean             是否是逆向的。

               partition_conf      String              分区表达式。

               dirty_out_switch    Boolean             异常数据输出开关。

               dirty_out_databas   String              异常数据输出库。
               e

               dirty_out_prefix    String              异常表前缀。

               dirty_out_suffix    String              异常表后缀。

               tb_guid             String              表发布后对应的物理表guid。

               code                String              编码。

               create_by           String              创建人。

<!-- PDF page 812 -->

参数            参数类型       描述

               tenant_id     String     租户ID。

               description   String     描述。

               status        String     实体的发布状态，只读，创建和更新时
                                        无需填写。
                                        枚举值：
                                        ● DRAFT: 草稿
                                        ● PUBLISH_DEVELOPING: 发布待审核
                                        ● PUBLISHED: 已发布
                                        ● OFFLINE_DEVELOPING: 下线待审核
                                        ● OFFLINE: 已下线
                                        ● REJECT: 已驳回

<!-- PDF page 813 -->

参数         参数类型       描述

               biz_type   String     业务实体类型。
                                     枚举值：
                                     ● AGGREGATION_LOGIC_TABLE: 汇总
                                       表
                                     ● ATOMIC_INDEX: 原子指标
                                     ● ATOMIC_METRIC: 原子指标（新）
                                     ● BIZ_CATALOG: 流程架构目录
                                     ● BIZ_METRIC: 业务指标
                                     ● CODE_TABLE: 码表
                                     ● COMMON_CONDITION: 通用限定
                                     ● COMPOSITE_METRIC: 复合指标
                                       （新）
                                     ● COMPOUND_METRIC: 复合指标
                                     ● CONDITION_GROUP: 限定分组
                                     ● DEGENERATE_DIMENSION: 退化维
                                       度
                                     ● DERIVATIVE_INDEX: 衍生指标
                                     ● DERIVED_METRIC: 衍生指标（新）
                                     ● DIMENSION: 维度
                                     ● DIMENSION_ATTRIBUTE: 维度属性
                                     ● DIMENSION_HIERARCHIES: 维度层
                                       级
                                     ● DIMENSION_LOGIC_TABLE: 维度表
                                     ● DIMENSION_TABLE_ATTRIBUTE: 维
                                       度属性
                                     ● DIRECTORY: 目录
                                     ● FACT_ATTRIBUTE: 事实表属性
                                     ● FACT_DIMENSION: 事实表维度
                                     ● FACT_LOGIC_TABLE: 事实表
                                     ● FACT_MEASURE: 事实表度量
                                     ● FUNCTION: 函数
                                     ● INFO_ARCH: 信息架构（批量修改主
                                       题使用）
                                     ● MODEL: 模型
                                     ● QUALITY_RULE: 质量规则
                                     ● SECRECY_LEVEL: 密级
                                     ● STANDARD_ELEMENT: 数据标准
                                     ● STANDARD_ELEMENT_TEMPLATE:
                                       数据标准模板

<!-- PDF page 814 -->

参数            参数类型       描述

                                        ● SUBJECT: 主题
                                        ● SUMMARY_DIMENSION_ATTRIBUT
                                          E: 汇总表维度属性
                                        ● SUMMARY_INDEX: 汇总表指标属性
                                        ● SUMMARY_TIME: 汇总表时间周期属
                                          性
                                        ● TABLE_MODEL: 关系模型（逻辑模
                                          型/物理模型）
                                        ● TABLE_MODEL_ATTRIBUTE: 关系模
                                          型属性（逻辑模型/物理模型）
                                        ● TABLE_MODEL_LOGIC: 逻辑实体
                                        ● TABLE_TYPE: 表类型
                                        ● TAG: 标签
                                        ● TIME_CONDITION: 时间限定

               create_time   String     创建时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

               update_time   String     更新时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

               db_name       String     数据库名。

               dw_type       String     数据连接类型，对应表所在的数仓类
                                        型，取值可以为DWS、MRS_HIVE、
                                        POSTGRESQL、MRS_SPARK、
                                        CLICKHOUSE、MYSQL、ORACLE和
                                        DORIS等。

               queue_name    String     dli数据连接执行sql所需的队列，数据连
                                        接类型为DLI时必须。

               schema        String     DWS类型需要。

               l1            String     主题域分组。

               l2            String     主题域。

               l3            String     业务对象。

               l1_id         String     主题域分组ID，只读，ID字符串。

               l2_id         String     主题域ID。

               l3_id         String     业务对象ID，只读，ID字符串。

<!-- PDF page 815 -->

参数                  参数类型              描述

               new_biz             BizVersionManag   业务版本管理，只读。
                                   eVO object

               physical_table      String            生产环境创建表状态

               dev_physical_tabl   String            开发环境创建表状态
               e

               technical_asset     String            技术资产同步状态，只读。

               business_asset      String            业务资产同步状态，只读。

               meta_data_link      String            资产关联状态，只读。

               data_quality        String            质量作业状态，只读。

               dlf_task            String            数据开发作业状态，只读。

               materialization     String            码表数值落库状态，只读。

               publish_to_dlm      String            DLM API生成状态，只读。

               summary_status      String            同步整体状态，只读。

               standard_count      String            标准数量，只读，ID字符串。

               alias               String            别名。

               api_id              String            汇总表API ID。

               dlf_task_id         String            DLF 作业 ID。

               workspace_id        String            工作空间ID。

               workspace_name      String            工作空间名称。

               dev_version         String            开发环境版本，只读，ID字符串。

               prod_version        String            生产环境版本，只读，ID字符串。

               dev_version_name    String            开发环境版本名称，只读。

               prod_version_nam    String            生产环境版本名称，只读。
               e

               env_type            String            开发生产环境类型。
                                                     枚举值：
                                                     ● INVALID_TYPE: 无效环境
                                                     ● DEV_TYPE: 开发环境
                                                     ● PROD_TYPE: 生产环境
                                                     ● DEV_PROD_TYPE: 开发生产环境

<!-- PDF page 816 -->

**表 8-18 BizVersionManageVO**
               参数               参数类型      描述

               id               String    ID信息，ID字符串。

<!-- PDF page 817 -->

参数         参数类型       描述

               biz_type   String     业务实体类型。
                                     枚举值：
                                     ● AGGREGATION_LOGIC_TABLE: 汇总
                                       表
                                     ● ATOMIC_INDEX: 原子指标
                                     ● ATOMIC_METRIC: 原子指标（新）
                                     ● BIZ_CATALOG: 流程架构目录
                                     ● BIZ_METRIC: 业务指标
                                     ● CODE_TABLE: 码表
                                     ● COMMON_CONDITION: 通用限定
                                     ● COMPOSITE_METRIC: 复合指标
                                       （新）
                                     ● COMPOUND_METRIC: 复合指标
                                     ● CONDITION_GROUP: 限定分组
                                     ● DEGENERATE_DIMENSION: 退化维
                                       度
                                     ● DERIVATIVE_INDEX: 衍生指标
                                     ● DERIVED_METRIC: 衍生指标（新）
                                     ● DIMENSION: 维度
                                     ● DIMENSION_ATTRIBUTE: 维度属性
                                     ● DIMENSION_HIERARCHIES: 维度层
                                       级
                                     ● DIMENSION_LOGIC_TABLE: 维度表
                                     ● DIMENSION_TABLE_ATTRIBUTE: 维
                                       度属性
                                     ● DIRECTORY: 目录
                                     ● FACT_ATTRIBUTE: 事实表属性
                                     ● FACT_DIMENSION: 事实表维度
                                     ● FACT_LOGIC_TABLE: 事实表
                                     ● FACT_MEASURE: 事实表度量
                                     ● FUNCTION: 函数
                                     ● INFO_ARCH: 信息架构（批量修改主
                                       题使用）
                                     ● MODEL: 模型
                                     ● QUALITY_RULE: 质量规则
                                     ● SECRECY_LEVEL: 密级
                                     ● STANDARD_ELEMENT: 数据标准
                                     ● STANDARD_ELEMENT_TEMPLATE:
                                       数据标准模板

<!-- PDF page 818 -->

参数            参数类型       描述

                                        ● SUBJECT: 主题
                                        ● SUMMARY_DIMENSION_ATTRIBUT
                                          E: 汇总表维度属性
                                        ● SUMMARY_INDEX: 汇总表指标属性
                                        ● SUMMARY_TIME: 汇总表时间周期属
                                          性
                                        ● TABLE_MODEL: 关系模型（逻辑模
                                          型/物理模型）
                                        ● TABLE_MODEL_ATTRIBUTE: 关系模
                                          型属性（逻辑模型/物理模型）
                                        ● TABLE_MODEL_LOGIC: 逻辑实体
                                        ● TABLE_TYPE: 表类型
                                        ● TAG: 标签
                                        ● TIME_CONDITION: 时间限定

               biz_id        String     业务ID，ID字符串。

               biz_info      String     业务对象信息。

               status        String     实体的发布状态，只读，创建和更新时
                                        无需填写。
                                        枚举值：
                                        ● DRAFT: 草稿
                                        ● PUBLISH_DEVELOPING: 发布待审核
                                        ● PUBLISHED: 已发布
                                        ● OFFLINE_DEVELOPING: 下线待审核
                                        ● OFFLINE: 已下线
                                        ● REJECT: 已驳回

               biz_version   Integer    业务版本，只读。

               create_time   String     创建时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

               update_time   String     更新时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

<!-- PDF page 819 -->

**表 8-19 SyncStatusStatisticVO**

               参数                 参数类型       描述

               success            String     成功数，ID字符串。

               failed             String     失败数，ID字符串。

               running            String     同步中，ID字符串。

               other              String     未同步数，ID字符串。

              状态码：400

**表 8-20 响应 Body 参数**

               参数                 参数类型       描述

               error_code         String     错误码，如DS.6000，请求处理失败。

               error_msg          String     错误信息。

               data               Object     返回的数据信息。

              状态码：401

**表 8-21 响应 Body 参数**

               参数                 参数类型       描述

               error_code         String     错误码，如DS.6000，请求处理失败。

               error_msg          String     错误信息。

               data               Object     返回的数据信息。

              状态码：403

**表 8-22 响应 Body 参数**

               参数                 参数类型       描述

               error_code         String     错误码，如DS.6000，请求处理失败。

               error_msg          String     错误信息。

               data               Object     返回的数据信息。

<!-- PDF page 820 -->

## 请求示例
              关系建模统计信息。
              GET https://{endpoint}/v2/{project_id}/design/table-models/statistic

## 响应示例
              状态码：200
              Success，返回data数据是TableModelStatisticVO信息。
              {
                  "data" : {
                    "value" : {
                      "total" : {
                        "all_col_num" : "2",
                        "col_num" : "20",
                        "coverage" : 0.15,
                        "details" : null
                      },
                      "published" : {
                        "all_col_num" : "2",
                        "col_num" : "20",
                        "coverage" : 0.15,
                        "details" : null
                      },
                      "sync_total" : {
                        "success" : "1",
                        "failed" : "1",
                        "running" : "0",
                        "other" : "0"
                      },
                      "physical_table" : {
                        "success" : "2",
                        "failed" : "0",
                        "running" : "0",
                        "other" : "0"
                      },
                      "technical_asset" : {
                        "success" : "1",
                        "failed" : "1",
                        "running" : "0",
                        "other" : "0"
                      },
                      "business_asset" : {
                        "success" : "2",
                        "failed" : "0",
                        "running" : "0",
                        "other" : "0"
                      },
                      "meta_data_link" : {
                        "success" : "1",
                        "failed" : "1",
                        "running" : "0",
                        "other" : "0"
                      },
                      "data_quality" : {
                        "success" : "2",
                        "failed" : "0",
                        "running" : "0",
                        "other" : "0"
                      }
                    }
                  }
              }

              状态码：400

<!-- PDF page 821 -->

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

              public class CountTableModelsSolution {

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
                      CountTableModelsRequest request = new CountTableModelsRequest();
                      try {
                         CountTableModelsResponse response = client.countTableModels(request);
                         System.out.println(response.toString());

<!-- PDF page 822 -->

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
                     request = CountTableModelsRequest()
                     response = client.count_table_models(request)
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

<!-- PDF page 823 -->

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

                  request := &model.CountTableModelsRequest{}
                  response, err := client.CountTableModels(request)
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

                  200            Success，返回data数据是TableModelStatisticVO信息。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
