---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "ShowFactoryFullText"
method: "GET"
path: "/v2/{project_id}/factory/search"
risk_level: "read"
deprecated: false
source_pages: [589, 590, 591, 592, 593, 594, 595, 596, 597, 598, 599, 600]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.17 全局搜索 - ShowFactoryFullText

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 589 -->

## 功能介绍
              全局搜索

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/factory/search

**表 6-85 路径参数**

               参数                   是否必选                   参数类型                  描述

               project_id           是                      String                项目ID，获取方法请参见项目ID
                                                                                 和账号ID。

<!-- PDF page 590 -->

**表 6-86 Query 参数**
               参数             是否必选       参数类型     描述

               workspace_id   否          String   搜索空间范围:
                                                  默认不传参，在全部空间内搜
                                                  索。
                                                  ● 当前工作空间ID: 当前工作空
                                                    间的ID

               search_text    是          String   全局搜索关键字，请输入至少两
                                                  位字符。

               job_type       否          String   作业类型: （多选）样例:
                                                  job_type=BATCH
                                                  默认为全部。
                                                  ● BATCH: 批作业
                                                  ● REAL_TIME: 流作业

               script_type    否          String   脚本类型: （多选）样例:
                                                  script_type=HIVE,DLI。
                                                  默认为全部，不过滤任何类型脚
                                                  本。
                                                  ● HIVE: Hive SQL
                                                  ● DLI: DLI SQL
                                                  ● DWS: DWS SQL
                                                  ● SparkSQL: Spark SQL
                                                  ● SparkPython: Spark Python
                                                  ● FlinkSQL: Flink SQL
                                                  ● RDS: RDS SQL
                                                  ● PRESTO: Presto SQL
                                                  ● HETUENGINE: HeruEngine
                                                  ● ClickHouse: ClickHouse
                                                  ● IMPALA: Impala SQL
                                                  ● SHELL: Shell
                                                  ● PYTHON: Python

<!-- PDF page 591 -->

参数          是否必选       参数类型     描述

               node_type   否          String   节点类型: （多选）节点类型列
                                               表。样例:
                                               node_type=com.cloud.datacraf
                                               t.processactivity.ExecuteHiveJo
                                               b
                                               默认为全部。
                                               ● com.cloud.datacraft.process
                                                 activity.ExecuteHiveJob:
                                                 MRS Hive SQL
                                               ● com.cloud.datacraft.activity.
                                                 ExecuteSparkSQL: MRS
                                                 Spark SQL
                                               ● com.cloud.datacraft.activity.
                                                 MRSSparkPython: MRS
                                                 Spark Python
                                               ● com.cloud.datacraft.process
                                                 activity.ExecuteImpalaJob:
                                                 MRS Impala SQL
                                               ● com.cloud.datacraft.activity.
                                                 DLISQL: DLI SQL
                                               ● com.cloud.datacraft.activity.
                                                 DliFlinkJob: DLI Flink Job
                                               ● com.cloud.datacraft.process
                                                 activity.ExecuteDWSJob:
                                                 DWS SQL
                                               ● com.cloud.datacraft.activity.
                                                 ExecuteQuery: RDS SQL
                                               ● com.cloud.datacraft.activity.
                                                 MRSPrestoSQL: MRS Presto
                                                 SQL
                                               ● com.cloud.datacraft.process
                                                 activity.ExecuteScript: Shell
                                               ● com.cloud.datacraft.process
                                                 activity.ExecutePythonScript
                                                 : Python
                                               ● com.cloud.datacraft.process
                                                 activity.ExecuteClickHouseJ
                                                 ob: ClickHouse
                                               ● com.cloud.datacraft.process
                                                 activity.ExecuteHetuEngineJ
                                                 ob: HetuEngine
                                               ● com.cloud.datacraft.activity.
                                                 DataMigration:
                                                 DataMigration

<!-- PDF page 592 -->

参数              是否必选       参数类型      描述

               new_save_or_    否          String    最新修改: 样例:
               commit                               new_save_or_commit=save
                                                    默认为save: 最新保存
                                                    ● save: 最新保存
                                                    ● commit: 最新提交

               owners          否          String    责任人名称: （多选）人员列表
                                                    或我的节点。样例:
                                                    owners=dayu_wm
                                                    默认不过滤责任人。

               doc_types       否          String    搜索范围: （多选）样例:
                                                    doc_types=script
                                                    默认为全部。
                                                    ● node: 开发作业
                                                    ● script: 脚本

               begin_time      否          Long      开始时间，配合结束时间参数使
                                                    用，默认没有时间范围。样例:
                                                    begin_time=1746633600000

               end_time        否          Long      结束时间，配合开始时间参数使
                                                    用，默认没有时间范围。样例:
                                                    endTime=1746806399999

               limit           否          Integer   分页返回结果，指定每页最大记
                                                    录数，范围[1,100]。样例:
                                                    limit=10
                                                    默认值: 10。

               offset          否          Integer   分页的起始页，取值范围大于等
                                                    于0。样例: offset=0
                                                    默认值: 0。

               if_query_para   否          String    是否搜索配置参数部分的内容:
               meters                               样例:
                                                    if_query_parameters=false
                                                    默认为false: 不搜索配置参数部
                                                    分的内容
                                                    ● true: 是
                                                    ● false: 否

               match_type      否          Integer   匹配方式: 样例: match_type=0
                                                    默认为0: 通用。
                                                    ● 0: 通用
                                                    ● 1: 模糊

<!-- PDF page 593 -->

参数              是否必选       参数类型     描述

               schedule_stat   否          String   调度状态: 仅支持作业查找场
               e                                   景，需配置
                                                   new_save_or_commit参数为
                                                   commit
                                                   默认为全部。
                                                   ● running: 已调度
                                                   ● stop: 未调度

               is_exact        否          String   是否精确搜索: 开启后配合
                                                   exact_field参数使用。
                                                   默认为false: 非精确搜索
                                                   ● true: 精确搜索
                                                   ● false: 非精确搜索

               exact_field     否          String   精确查询的字段, 开启精确搜索
                                                   时生效:
                                                   ● jobName: 作业名
                                                   ● scriptName: 脚本名
                                                   ● jobId: 作业ID
                                                   ● scriptId: 脚本ID

## 请求参数

**表 6-87 请求 Header 参数**
               参数              是否必选       参数类型     描述

               workspace       是          String   工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

               X-Auth-Token    否          String   IAM Token，通过调用IAM服务
                                                   获取用户Token接口获取（响应
                                                   消息头中X-Subject-Token的
                                                   值），使用Token认证时必选，
                                                   最小长度：0，最大长度：
                                                   4096。

## 响应参数
              状态码：200

<!-- PDF page 594 -->

**表 6-88 响应 Body 参数**
               参数                  参数类型             描述

               limit               Integer          分页大小限制。
                                                    取值范围[1,100]。

               offset              Integer          当前所在分页。

               search_details      Array of         查询成功，返回搜索结果。
                                   SearchDetailV2
                                   objects

               total_hits          Long             成功命中数量。

**表 6-89 SearchDetailV2**
               参数                  参数类型             描述

               id                  String           唯一标识符

               tenant_id           String           租户ID

               project_id          String           项目ID

               dgc_instance_id     String           DGC实例ID

               workspace           String           工作空间ID

               doc_type            String           搜索范围: （多选）
                                                    默认为全部。
                                                    ● node: 开发作业
                                                    ● script: 脚本

               owner               String           负责人

               new_save_or_com     String           最新修改:
               mit                                  默认为save: 最新保存
                                                    ● save: 最新保存
                                                    ● commit: 最新提交

               version             Integer          数字版本号或草稿标识

               last_modified_tim   Long             最后修改时间
               e

               job_name            String           作业名称

<!-- PDF page 595 -->

参数            参数类型       描述

               job_type      String     作业类型: （多选）样例:
                                        job_type=BATCH
                                        默认为全部。
                                        ● BATCH: 批作业
                                        ● REAL_TIME: 流作业

               job_params    String     作业参数

               node_name     String     节点名称

               node_type     String     节点类型: （多选）节点类型列表。
                                        默认为全部。
                                        ● com.cloud.datacraft.processactivity.E
                                          xecuteHiveJob: MRS Hive SQL
                                        ● com.cloud.datacraft.activity.Execute
                                          SparkSQL: MRS Spark SQL
                                        ● com.cloud.datacraft.activity.MRSSpa
                                          rkPython: MRS Spark Python
                                        ● com.cloud.datacraft.processactivity.E
                                          xecuteImpalaJob: MRS Impala SQL
                                        ● com.cloud.datacraft.activity.DLISQL:
                                          DLI SQL
                                        ● com.cloud.datacraft.activity.DliFlinkJ
                                          ob: DLI Flink Job
                                        ● com.cloud.datacraft.processactivity.E
                                          xecuteDWSJob: DWS SQL
                                        ● com.cloud.datacraft.activity.Execute
                                          Query: RDS SQL
                                        ● com.cloud.datacraft.activity.MRSPre
                                          stoSQL: MRS Presto SQL
                                        ● com.cloud.datacraft.processactivity.E
                                          xecuteScript: Shell
                                        ● com.cloud.datacraft.processactivity.E
                                          xecutePythonScript: Python
                                        ● com.cloud.datacraft.processactivity.E
                                          xecuteClickHouseJob: ClickHouse
                                        ● com.cloud.datacraft.processactivity.E
                                          xecuteHetuEngineJob: HetuEngine
                                        ● com.cloud.datacraft.activity.DataMi
                                          gration: DataMigration

               script_name   String     脚本名称

<!-- PDF page 596 -->

参数                参数类型       描述

               script_type       String     脚本类型: （多选）样例:
                                            script_type=HIVE,DLI。
                                            默认为全部，不过滤任何类型脚本。
                                            ● HIVE: Hive SQL
                                            ● DLI: DLI SQL
                                            ● DWS: DWS SQL
                                            ● SparkSQL: Spark SQL
                                            ● Spark Python: Spark Python
                                            ● FlinkSQL: Flink SQL
                                            ● RDS: RDS SQL
                                            ● PRESTO: Presto SQL
                                            ● HETUENGINE: HeruEngine
                                            ● ClickHouse: ClickHouse
                                            ● IMPALA: Impala SQL
                                            ● SHELL: Shell
                                            ● PYTHON: Python

               script_params     String     脚本参数

               cdm_cluster_nam   String     CDM集群名称
               e

               cdm_job_name      String     CDM作业名称

               cdm_params        String     CDM参数

               workspace_name    String     工作空间名称

               job_id            String     作业ID

               script_id         String     脚本ID

<!-- PDF page 597 -->

参数                       参数类型                      描述

                  single_node_job_t        String                    单节点作业类型：
                  ype                                                ● DliSQL
                                                                     ● DwsSQL
                                                                     ● HiveSQL
                                                                     ● SparkSQL
                                                                     ● RdsSQL
                                                                     ● DorisSQL
                                                                     ● DataMigration
                                                                     ● MrsFlink.FlinkSQL
                                                                     ● FlinkJar
                                                                     ● DLISpark
                                                                     ● FabricSql

                  schedule_state           String                    调度状态:
                                                                     默认为全部。
                                                                     ● running: 已调度
                                                                     ● stop: 未调度

              状态码：400

**表 6-90 响应 Body 参数**

                  参数                       参数类型                      描述

                  error_code               String                    错误码。

                  error_msg                String                    错误描述。

## 请求示例
              全局搜索关键字“select”，当前分页为第1页，单页最大数量限制为10。
              GET /v2/62099355b894428e8916573ae635f1f9/search?search_text=select&offset=0&limit=10

## 响应示例
              状态码：200
              查询成功，返回搜索结果
              {
                  "limit" : 10,
                  "offset" : 0,
                  "search_details" : [ {
                    "dgc_instance_id" : "9e763f354c6e46e1a87e2f63fc471d85",

<!-- PDF page 598 -->

"doc_type" : "node",
                    "id" : "ClvD7ZQBjnPSvBMriixA",
                    "job_id" : "549",
                    "job_name" : "job_9944",
                    "job_type" : "BATCH",
                    "last_modified_time" : 1739155370115,
                    "new_save_or_commit" : "save",
                    "node_name" : "DLI_SQL_4403",
                    "node_type" : "com.cloud.datacraft.activity.DLISQL",
                    "owner" : "ei_dlf_l00341563",
                    "project_id" : "62099355b894428e8916573ae635f1f9",
                    "tenant_id" : "61c2cde19d9c47cfb2123d4c8ec0d1e8",
                    "version" : 0,
                    "workspace" : "1390a9d8c7154126ad662be0f2ebe2e0",
                    "workspace_name" : "testRDS"
                  } ],
                  "total_hits" : 1
              }

              状态码：400
              查询失败，返回错误信息。
              {
                  "error_code" : "DLF.3051",
                  "error_msg" : "The request parameter is invalid."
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

              public class ShowFactoryFullTextSolution {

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
                      ShowFactoryFullTextRequest request = new ShowFactoryFullTextRequest();

<!-- PDF page 599 -->

try {
                         ShowFactoryFullTextResponse response = client.showFactoryFullText(request);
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
                     request = ShowFactoryFullTextRequest()
                     response = client.show_factory_full_text(request)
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

<!-- PDF page 600 -->

variables and decrypted during use to ensure security.
                 // In this example, AK and SK are stored in environment variables for authentication. Before running this
              example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                 ak := os.Getenv("CLOUD_SDK_AK")
                 sk := os.Getenv("CLOUD_SDK_SK")
                 projectId := "{project_id}"

                  auth, err := basic.NewCredentialsBuilder().
                    WithAk(ak).
                    WithSk(sk).
                    WithProjectId(projectId).
                    SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  hcClient, err := dataartsstudio.DataArtsStudioClientBuilder().
                     WithRegion(region.ValueOf("<YOUR REGION>")).
                     WithCredential(auth).
                     SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.ShowFactoryFullTextRequest{}
                  response, err := client.ShowFactoryFullText(request)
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

                  200             查询成功，返回搜索结果

                  400             查询失败，返回错误信息。
