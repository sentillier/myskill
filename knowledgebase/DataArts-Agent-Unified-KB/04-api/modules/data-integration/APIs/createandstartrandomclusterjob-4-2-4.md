---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "作业管理"
operation_id: "CreateAndStartRandomClusterJob"
method: "POST"
path: "/v1.1/{project_id}/clusters/job"
risk_level: "write"
deprecated: false
source_pages: [203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.2.4 随机集群创建作业并执行 - CreateAndStartRandomClusterJob

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 203 -->

## 功能介绍
              随机集群创建作业并执行接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1.1/{project_id}/clusters/job

**表 4-124 路径参数**
               参数              是否必选             参数类型     描述

               project_id      是                String   项目ID，获取方法请参见项目ID
                                                         和账号ID。

<!-- PDF page 204 -->

## 请求参数

**表 4-125 请求 Header 参数**
               参数             是否必选       参数类型           描述

               X-Auth-Token   是          String         用户Token，使用Token认证时
                                                        必选。通过调用IAM服务的“获
                                                        取用户Token”接口获取响应消
                                                        息头中X-Subject-Token的值。

               X-Language     是          String         请求语言。

**表 4-126 请求 Body 参数**
               参数             是否必选       参数类型           描述

               jobs           是          Array of Job   作业列表。
                                         objects

               clusters       是          Array of       CDM集群ID列表，系统会从里
                                         strings        面随机选择一个开机状态的集
                                                        群，在该集群中创建作业并执行
                                                        作业。

**表 4-127 Job**
               参数             是否必选       参数类型           描述

               job_type       是          String         作业类型：
                                                        ● NORMAL_JOB：表/文件迁
                                                          移。
                                                        ● BATCH_JOB：整库迁移。

<!-- PDF page 205 -->

参数               是否必选       参数类型           描述

               from-            是          String         源端连接类型，对应的连接参数
               connector-                                 如下：
               name                                       ● generic-jdbc-connector：关
                                                            系数据库连接。
                                                          ● obs-connector：OBS连接。
                                                          ● hdfs-connector：HDFS连
                                                            接。
                                                          ● hbase-connector：HBase连
                                                            接、CloudTable连接。
                                                          ● hive-connector：Hive连
                                                            接。
                                                          ● ftp-connector/sftp-
                                                            connector：FTP/SFTP连接。
                                                          ● mongodb-connector：
                                                            MongoDB连接。
                                                          ● redis-connector：Redis/DCS
                                                            连接。
                                                          ● kafka-connector：Kafka连
                                                            接。
                                                          ● dis-connector：DIS连接。
                                                          ● elasticsearch-connector：
                                                            Elasticsearch/云搜索服务连
                                                            接。
                                                          ● dli-connector：DLI连接。
                                                          ● http-connector：HTTP/
                                                            HTTPS连接，该连接暂无连
                                                            接参数。
                                                          ● dms-kafka-connector：
                                                            DMS Kafka连接。

               to-config-       是          ConfigValues   目的连接参数配置。根据不同目
               values                      object         的端有不同的参数配置，具体可
                                                          参考目的端作业参数说明下相应
                                                          的目的端参数配置。

               to-link-name     是          String         目的端连接名称，即为通过“创
                                                          建连接”接口创建的连接对应的
                                                          连接名。

               driver-config-   是          ConfigValues   作业任务参数配置。例如配置作
               values                      object         业失败重试、抽取并发数，具体
                                                          可参考作业任务参数说明。

<!-- PDF page 206 -->

参数              是否必选       参数类型           描述

               from-config-    是          ConfigValues   源连接参数配置。根据不同源端
               values                     object         有不同的参数配置，具体可参考
                                                         源端作业参数说明下相应的源端
                                                         参数配置。

               to-connector-   是          String         目的端连接类型，对应的连接参
               name                                      数如下：
                                                         ● generic-jdbc-connector：关
                                                           系数据库连接。
                                                         ● obs-connector：OBS连接。
                                                         ● hdfs-connector：HDFS连
                                                           接。
                                                         ● hbase-connector：HBase连
                                                           接、CloudTable连接。
                                                         ● hive-connector：Hive连
                                                           接。
                                                         ● ftp-connector/sftp-
                                                           connector：FTP/SFTP连接。
                                                         ● mongodb-connector：
                                                           MongoDB连接。
                                                         ● redis-connector：Redis/DCS
                                                           连接。
                                                         ● kafka-connector：Kafka连
                                                           接。
                                                         ● dis-connector：DIS连接。
                                                         ● elasticsearch-connector：
                                                           Elasticsearch/云搜索服务连
                                                           接。
                                                         ● dli-connector：DLI连接。
                                                         ● http-connector：HTTP/
                                                           HTTPS连接，该连接暂无连
                                                           接参数。
                                                         ● dms-kafka-connector：
                                                           DMS Kafka连接。

               name            是          String         作业名称，长度在1到240个字
                                                         符之间。

               from-link-      是          String         源连接名称，即为通过“创建连
               name                                      接”接口创建的连接对应的连接
                                                         名。

               creation-user   否          String         创建作业的用户。由系统生成，
                                                         用户无需填写。

               creation-date   否          Long           作业创建的时间，单位：毫秒。
                                                         由系统生成，用户无需填写。

<!-- PDF page 207 -->

参数               是否必选       参数类型      描述

               update-date      否          Long      作业最后更新的时间，单位：毫
                                                     秒。由系统生成，用户无需填
                                                     写。

               is_incre_job     否          Boolean   是否是增量作业。已废弃。

               flag             否          Integer   是否是定时作业标记，如果是定
                                                     时作业则为1，否则为0。由系
                                                     统根据定时任务配置生成，用户
                                                     无需填写。

               files_read       否          Integer   已读文件数。由系统生成，用户
                                                     无需填写。

               update-user      否          String    最后更新作业的用户。由系统生
                                                     成，用户无需填写。

               external_id      否          String    具体执行的作业ID，如果是本地
                                                     作业，则一般为
                                                     "job_local1202051771_0002"
                                                     形式，如果是DLI作业，则为DLI
                                                     作业ID，比如"12345"。由系统
                                                     生成，用户无需填写。

               type             否          String    与job_type一致，作业类型：
                                                     ● NORMAL_JOB：表/文件迁
                                                       移。
                                                     ● BATCH_JOB：整库迁移。

               execute_start_   否          Long      最近一次执行任务开始时间，单
               date                                  位：毫秒。由系统生成，用户无
                                                     需填写。

               delete_rows      否          Integer   增量作业删除行数，已废弃。

               enabled          否          Boolean   是否激活连接。由系统生成，用
                                                     户无需填写。

               bytes_written    否          Long      作业写入的字节。由系统生成，
                                                     用户无需填写。

               id               否          Integer   作业ID。由系统生成，用户无需
                                                     填写。

               is_use_sql       否          Boolean   用户是否使用sql。由系统根据
                                                     源端抽取是否使用sql语句生
                                                     成，用户无需填写。

               update_rows      否          Integer   增量作业更新行数，已废弃。

               group_name       否          String    组名。

               bytes_read       否          Long      作业读取的字节。由系统生成，
                                                     用户无需填写。

<!-- PDF page 208 -->

参数              是否必选       参数类型             描述

               execute_upda    否          Long             最近一次执行任务更新时间，单
               te_date                                     位：毫秒。由系统生成，用户无
                                                           需填写。

               write_rows      否          Integer          增量作业写入行数，已废弃。

               rows_written    否          Integer          作业写入的行数。由系统生成，
                                                           用户无需填写。

               rows_read       否          Long             作业读取的行数。由系统生成，
                                                           用户无需填写。

               files_written   否          Integer          写入文件数。由系统生成，用户
                                                           无需填写。

               is_incrementi   否          Boolean          是否是增量作业，同
               ng                                          is_incre_job，已废弃。

               execute_creat   否          Long             最近一次执行任务创建时间，单
               e_date                                      位：毫秒。由系统生成，用户无
                                                           需填写。

               status          否          String           作业最后的执行状态：
                                                           ● BOOTING：启动中。
                                                           ● RUNNING：运行中。
                                                           ● SUCCEEDED：成功。
                                                           ● FAILED：失败。
                                                           ● NEW：未被执行。

**表 4-128 ConfigValues**
               参数              是否必选       参数类型             描述

               configs         是          Array of         源连接参数、目的连接参数和作
                                          configs          业任务参数，它们的配置数据结
                                          objects          构相同，其中“inputs”里的参
                                                           数不一样。

               extended-       否          extended-        扩展配置。扩展配置暂不对外开
               configs                    configs object   放，用户无需填写。

<!-- PDF page 209 -->

**表 4-129 configs**
               参数               是否必选       参数类型            描述

               inputs           是          Array of        输入参数列表，列表中的每个参
                                           Input objects   数为“name,value”结构。在
                                                           “from-config-values”数据结
                                                           构中，不同的源连接类型有不同
                                                           的“inputs”参数列表，请参见
                                                           源端作业参数说明下的章节。在
                                                           “to-config-values”数据结构
                                                           中，不同的目的连接类型有不同
                                                           的“inputs”参数列表，请参见
                                                           目的端作业参数说明下面的子章
                                                           节。在“driver-config-values”
                                                           数据结构中，“inputs”具体参
                                                           数请参见作业任务参数说明。

               name             是          String          配置名称：源端作业的配置名称
                                                           为“fromJobConfig”。目的端
                                                           作业的配置名称为
                                                           “toJobConfig”，连接的配置
                                                           名称固定为“linkConfig”。

               id               否          Integer         配置ID，由系统生成，用户无需
                                                           填写。

               type             否          String          配置类型，由系统生成，用户无
                                                           需填写。值为LINK或者JOB，如
                                                           果是连接管理API，则为LINK；
                                                           如果是作业管理API，则为
                                                           JOB。

<!-- PDF page 210 -->

**表 4-130 Input**
               参数             是否必选       参数类型     描述

               name           是          String   参数名:
                                                  ● 如果是连接管理API，则以
                                                    “linkConfig.”开头，对于
                                                    不同连接类型有不同的参
                                                    数，具体可参见连接参数说
                                                    明下相应连接的参数说明。
                                                  ● 如果是作业管理API，对于源
                                                    端连接参数，则以
                                                    “fromJobConfig.”开头，
                                                    具体可参见源端作业参数说
                                                    明下相应的源端参数说明；
                                                    对于目的端连接参数，则以
                                                    “toJobConfig.”开头，具体
                                                    可参见目的端作业参数说明
                                                    下相应的目的端参数说明；
                                                    对于作业任务参数，请参见
                                                    作业任务参数说明下相应的
                                                    任务参数说明。

               value          是          Object   参数值，参数名对应的值，必须
                                                  填写为字符串。

               type           否          String   值类型，如STRING、
                                                  INTEGER，由系统设定，用户无
                                                  需填写。

**表 4-131 extended-configs**
               参数             是否必选       参数类型     描述

               name           否          String   扩展配置名称，暂不对外开放，
                                                  用户无需填写。

               value          否          String   扩展配置值，暂不对外开放，用
                                                  户无需填写。

## 响应参数
              状态码：200

<!-- PDF page 211 -->

**表 4-132 响应 Body 参数**

               参数                  参数类型               描述

               submissions         Array of           作业运行信息。
                                   StartJobSubmissi
                                   on objects

**表 4-133 StartJobSubmission**

               参数                  参数类型               描述

               isIncrementing      Boolean            作业是否为增量迁移。

               delete_rows         Integer            删除数据行数。

               update_rows         Integer            更新数据行数。

               write_rows          Integer            写入数据行数。

               submission-id       Integer            作业提交ID。

               job-name            String             作业名称。

               creation-user       String             创建用户。

               creation-date       Long               创建时间，单位：毫秒。

               execute-date        Long               执行时间，单位：毫秒。

               progress            Float              作业进度，失败时为“-1”，其它情况
                                                      为0～100。

               status              String             作业状态：
                                                      ● BOOTING：启动中。
                                                      ● FAILURE_ON_SUBMIT：提交失败。
                                                      ● RUNNING：运行中。
                                                      ● SUCCEEDED：成功。
                                                      ● FAILED：失败。
                                                      ● UNKNOWN：未知。
                                                      ● NEVER_EXECUTED：未被执行。

               isStopingIncremen   String             是否停止增量迁移。
               t

               is-execute-auto     Boolean            是否定时执行作业。

               last-update-date    Long               作业最后更新时间，单位：毫秒。

               last-update-user    String             最后更新作业状态的用户。

               isDeleteJob         Boolean            作业执行完成后是否删除。

<!-- PDF page 212 -->

## 请求示例
              在CDM集群ID列表中随机选择一个集群，创建一个源端为elasticsearch，目的端为
              DIS，作业名为es_css的表迁移作业。
              POST /v1.1/1551c7f6c808414d8e9f3c514a170f2e/clusters/job

              {
                  "jobs" : [ {
                    "job_type" : "NORMAL_JOB",
                    "from-connector-name" : "elasticsearch-connector",
                    "to-config-values" : {
                      "configs" : [ {
                        "inputs" : [ {
                          "name" : "toJobConfig.streamName",
                          "value" : "dis-lkGm"
                        }, {
                          "name" : "toJobConfig.separator",
                          "value" : "|"
                        }, {
                          "name" : "toJobConfig.columnList",
                          "value" : "1&2&3"
                        } ],
                        "name" : "toJobConfig"
                      }]
                    },
                    "to-link-name" : "dis",
                    "driver-config-values" : {
                      "configs" : [ {
                        "inputs" : [ {
                          "name" : "throttlingConfig.numExtractors",
                          "value" : "1"
                        }, {
                          "name" : "throttlingConfig.submitToCluster",
                          "value" : "false"
                        }, {
                          "name" : "throttlingConfig.numLoaders",
                          "value" : "1"
                        }, {
                          "name" : "throttlingConfig.recordDirtyData",
                          "value" : "false"
                        } ],
                        "name" : "throttlingConfig"
                      }, {
                        "inputs" : [ ],
                        "name" : "jarConfig"
                      }, {
                        "inputs" : [ {
                          "name" : "schedulerConfig.isSchedulerJob",
                          "value" : "false"
                        }, {
                          "name" : "schedulerConfig.disposableType",
                          "value" : "NONE"
                        } ],
                        "name" : "schedulerConfig"
                      }, {
                        "inputs" : [ ],
                        "name" : "transformConfig"
                      }, {
                        "inputs" : [ {
                          "name" : "retryJobConfig.retryJobType",
                          "value" : "NONE"
                        } ],
                        "name" : "retryJobConfig"
                      }]
                    },
                    "from-config-values" : {
                      "configs" : [ {
                        "inputs" : [ {

<!-- PDF page 213 -->

"name" : "fromJobConfig.index",
                       "value" : "52est"
                     }, {
                       "name" : "fromJobConfig.type",
                       "value" : "est_array"
                     }, {
                       "name" : "fromJobConfig.columnList",
                       "value" : "array_f1_int:long&array_f2_text:string&array_f3_object:nested"
                     }, {
                       "name" : "fromJobConfig.splitNestedField",
                       "value" : "false"
                     } ],
                     "name" : "fromJobConfig"
                    }]
                  },
                  "to-connector-name" : "dis-connector",
                  "name" : "es_css",
                  "from-link-name" : "css"
                } ],
                "clusters" : [ "b0791496-e111-4e75-b7ca-9277aeab9297", "c2db1191-eb6c-464a-a0d3-b434e6c6df26",
              "c2db1191-eb6c-464a-a0d3-b434e6c6df26" ]
              }

## 响应示例
              状态码：200
              OK。
              {
                  "submissions" : [ {
                   "isIncrementing" : false,
                   "job-name" : "obs2obs-03",
                   "submission-id" : 13,
                   "isStopingIncrement" : "",
                   "last-update-date" : 1635909057030,
                   "is-execute-auto" : false,
                   "delete_rows" : 0,
                   "write_rows" : 0,
                   "isDeleteJob" : false,
                   "creation-user" : "cdmUser",
                   "progress" : 0,
                   "creation-date" : 1635909057030,
                   "update_rows" : 0,
                   "status" : "PENDING",
                   "execute-date" : 1635909057030
                  }]
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              在CDM集群ID列表中随机选择一个集群，创建一个源端为elasticsearch，目的端为
              DIS，作业名为es_css的表迁移作业。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.cdm.v1.region.CdmRegion;

<!-- PDF page 214 -->

import com.huaweicloud.sdk.cdm.v1.*;
              import com.huaweicloud.sdk.cdm.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class CreateAndStartRandomClusterJobSolution {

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

                   CdmClient client = CdmClient.newBuilder()
                          .withCredential(auth)
                          .withRegion(CdmRegion.valueOf("<YOUR REGION>"))
                          .build();
                   CreateAndStartRandomClusterJobRequest request = new CreateAndStartRandomClusterJobRequest();
                   CdmRandomCreateAndStartJobJsonReq body = new CdmRandomCreateAndStartJobJsonReq();
                   List<String> listbodyClusters = new ArrayList<>();
                   listbodyClusters.add("b0791496-e111-4e75-b7ca-9277aeab9297");
                   listbodyClusters.add("c2db1191-eb6c-464a-a0d3-b434e6c6df26");
                   listbodyClusters.add("c2db1191-eb6c-464a-a0d3-b434e6c6df26");
                   List<Input> listConfigsInputs = new ArrayList<>();
                   listConfigsInputs.add(
                       new Input()
                          .withName("fromJobConfig.index")
                          .withValue("52est")
                   );
                   listConfigsInputs.add(
                       new Input()
                          .withName("fromJobConfig.type")
                          .withValue("est_array")
                   );
                   listConfigsInputs.add(
                       new Input()
                          .withName("fromJobConfig.columnList")
                          .withValue("array_f1_int:long&array_f2_text:string&array_f3_object:nested")
                   );
                   listConfigsInputs.add(
                       new Input()
                          .withName("fromJobConfig.splitNestedField")
                          .withValue("false")
                   );
                   List<Configs> listFromConfigValuesConfigs = new ArrayList<>();
                   listFromConfigValuesConfigs.add(
                       new Configs()
                          .withInputs(listConfigsInputs)
                          .withName("fromJobConfig")
                   );
                   ConfigValues fromconfigvaluesJobs = new ConfigValues();
                   fromconfigvaluesJobs.withConfigs(listFromConfigValuesConfigs);
                   List<Input> listConfigsInputs1 = new ArrayList<>();
                   listConfigsInputs1.add(
                       new Input()
                          .withName("retryJobConfig.retryJobType")
                          .withValue("NONE")
                   );
                   List<Input> listConfigsInputs2 = new ArrayList<>();

<!-- PDF page 215 -->

listConfigsInputs2.add(
                     new Input()
                       .withName("schedulerConfig.isSchedulerJob")
                       .withValue("false")
                 );
                 listConfigsInputs2.add(
                     new Input()
                       .withName("schedulerConfig.disposableType")
                       .withValue("NONE")
                 );
                 List<Input> listConfigsInputs3 = new ArrayList<>();
                 listConfigsInputs3.add(
                     new Input()
                       .withName("throttlingConfig.numExtractors")
                       .withValue("1")
                 );
                 listConfigsInputs3.add(
                     new Input()
                       .withName("throttlingConfig.submitToCluster")
                       .withValue("false")
                 );
                 listConfigsInputs3.add(
                     new Input()
                       .withName("throttlingConfig.numLoaders")
                       .withValue("1")
                 );
                 listConfigsInputs3.add(
                     new Input()
                       .withName("throttlingConfig.recordDirtyData")
                       .withValue("false")
                 );
                 List<Configs> listDriverConfigValuesConfigs = new ArrayList<>();
                 listDriverConfigValuesConfigs.add(
                     new Configs()
                       .withInputs(listConfigsInputs1)
                       .withName("retryJobConfig")
                 );
                 ConfigValues driverconfigvaluesJobs = new ConfigValues();
                 driverconfigvaluesJobs.withConfigs(listDriverConfigValuesConfigs);
                 List<Input> listConfigsInputs4 = new ArrayList<>();
                 listConfigsInputs4.add(
                     new Input()
                       .withName("toJobConfig.streamName")
                       .withValue("dis-lkGm")
                 );
                 listConfigsInputs4.add(
                     new Input()
                       .withName("toJobConfig.separator")
                       .withValue("|")
                 );
                 listConfigsInputs4.add(
                     new Input()
                       .withName("toJobConfig.columnList")
                       .withValue("1&2&3")
                 );
                 List<Configs> listToConfigValuesConfigs = new ArrayList<>();
                 listToConfigValuesConfigs.add(
                     new Configs()
                       .withInputs(listConfigsInputs4)
                       .withName("toJobConfig")
                 );
                 ConfigValues toconfigvaluesJobs = new ConfigValues();
                 toconfigvaluesJobs.withConfigs(listToConfigValuesConfigs);
                 List<Job> listbodyJobs = new ArrayList<>();
                 listbodyJobs.add(
                     new Job()
                       .withJobType(Job.JobTypeEnum.fromValue("NORMAL_JOB"))
                       .withFromConnectorName("elasticsearch-connector")
                       .withToConfigValues(toconfigvaluesJobs)

<!-- PDF page 216 -->

.withToLinkName("dis")
                         .withDriverConfigValues(driverconfigvaluesJobs)
                         .withFromConfigValues(fromconfigvaluesJobs)
                         .withToConnectorName("dis-connector")
                         .withName("es_css")
                         .withFromLinkName("css")
                    );
                    body.withClusters(listbodyClusters);
                    body.withJobs(listbodyJobs);
                    request.withBody(body);
                    try {
                       CreateAndStartRandomClusterJobResponse response =
              client.createAndStartRandomClusterJob(request);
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
              在CDM集群ID列表中随机选择一个集群，创建一个源端为elasticsearch，目的端为
              DIS，作业名为es_css的表迁移作业。
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkcdm.v1.region.cdm_region import CdmRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkcdm.v1 import *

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

                client = CdmClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(CdmRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = CreateAndStartRandomClusterJobRequest()
                   listClustersbody = [
                       "b0791496-e111-4e75-b7ca-9277aeab9297",
                       "c2db1191-eb6c-464a-a0d3-b434e6c6df26",
                       "c2db1191-eb6c-464a-a0d3-b434e6c6df26"
                   ]
                   listInputsConfigs = [
                       Input(
                          name="fromJobConfig.index",
                          value="52est"

<!-- PDF page 217 -->

),
                   Input(
                      name="fromJobConfig.type",
                      value="est_array"
                   ),
                   Input(
                      name="fromJobConfig.columnList",
                      value="array_f1_int:long&array_f2_text:string&array_f3_object:nested"
                   ),
                   Input(
                      name="fromJobConfig.splitNestedField",
                      value="false"
                   )
                 ]
                 listConfigsFromconfigvalues = [
                     Configs(
                        inputs=listInputsConfigs,
                        name="fromJobConfig"
                     )
                 ]
                 fromconfigvaluesJobs = ConfigValues(
                     configs=listConfigsFromconfigvalues
                 )
                 listInputsConfigs1 = [
                     Input(
                        name="retryJobConfig.retryJobType",
                        value="NONE"
                     )
                 ]
                 listInputsConfigs2 = [
                     Input(
                        name="schedulerConfig.isSchedulerJob",
                        value="false"
                     ),
                     Input(
                        name="schedulerConfig.disposableType",
                        value="NONE"
                     )
                 ]
                 listInputsConfigs3 = [
                     Input(
                        name="throttlingConfig.numExtractors",
                        value="1"
                     ),
                     Input(
                        name="throttlingConfig.submitToCluster",
                        value="false"
                     ),
                     Input(
                        name="throttlingConfig.numLoaders",
                        value="1"
                     ),
                     Input(
                        name="throttlingConfig.recordDirtyData",
                        value="false"
                     )
                 ]
                 listConfigsDriverconfigvalues = [
                     Configs(
                        inputs=listInputsConfigs1,
                        name="retryJobConfig"
                     )
                 ]
                 driverconfigvaluesJobs = ConfigValues(
                     configs=listConfigsDriverconfigvalues
                 )
                 listInputsConfigs4 = [
                     Input(
                        name="toJobConfig.streamName",

<!-- PDF page 218 -->

value="dis-lkGm"
                      ),
                      Input(
                         name="toJobConfig.separator",
                         value="|"
                      ),
                      Input(
                         name="toJobConfig.columnList",
                         value="1&2&3"
                      )
                   ]
                   listConfigsToconfigvalues = [
                       Configs(
                          inputs=listInputsConfigs4,
                          name="toJobConfig"
                       )
                   ]
                   toconfigvaluesJobs = ConfigValues(
                       configs=listConfigsToconfigvalues
                   )
                   listJobsbody = [
                       Job(
                          job_type="NORMAL_JOB",
                          from_connector_name="elasticsearch-connector",
                          to_config_values=toconfigvaluesJobs,
                          to_link_name="dis",
                          driver_config_values=driverconfigvaluesJobs,
                          from_config_values=fromconfigvaluesJobs,
                          to_connector_name="dis-connector",
                          name="es_css",
                          from_link_name="css"
                       )
                   ]
                   request.body = CdmRandomCreateAndStartJobJsonReq(
                       clusters=listClustersbody,
                       jobs=listJobsbody
                   )
                   response = client.create_and_start_random_cluster_job(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              在CDM集群ID列表中随机选择一个集群，创建一个源端为elasticsearch，目的端为
              DIS，作业名为es_css的表迁移作业。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                cdm "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/region"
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

<!-- PDF page 219 -->

auth, err := basic.NewCredentialsBuilder().
                  WithAk(ak).
                  WithSk(sk).
                  WithProjectId(projectId).
                  SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

                hcClient, err := cdm.CdmClientBuilder().
                   WithRegion(region.ValueOf("<YOUR REGION>")).
                   WithCredential(auth).
                   SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

                client := cdm.NewCdmClient(hcClient)

                request := &model.CreateAndStartRandomClusterJobRequest{}
                var listClustersbody = []string{
                   "b0791496-e111-4e75-b7ca-9277aeab9297",
                   "c2db1191-eb6c-464a-a0d3-b434e6c6df26",
                   "c2db1191-eb6c-464a-a0d3-b434e6c6df26",
                }
                valueInputs:= "52est"
                var valueInputsInterface interface{} = valueInputs
                valueInputs1:= "est_array"
                var valueInputsInterface1 interface{} = valueInputs1
                valueInputs2:= "array_f1_int:long&array_f2_text:string&array_f3_object:nested"
                var valueInputsInterface2 interface{} = valueInputs2
                valueInputs3:= "false"
                var valueInputsInterface3 interface{} = valueInputs3
                var listInputsConfigs = []model.Input{
                   {
                       Name: "fromJobConfig.index",
                       Value: &valueInputsInterface,
                   },
                   {
                       Name: "fromJobConfig.type",
                       Value: &valueInputsInterface1,
                   },
                   {
                       Name: "fromJobConfig.columnList",
                       Value: &valueInputsInterface2,
                   },
                   {
                       Name: "fromJobConfig.splitNestedField",
                       Value: &valueInputsInterface3,
                   },
                }
                var listConfigsFromConfigValues = []model.Configs{
                   {
                       Inputs: listInputsConfigs,
                       Name: "fromJobConfig",
                   },
                }
                fromconfigvaluesJobs := &model.ConfigValues{
                   Configs: listConfigsFromConfigValues,
                }
                valueInputs4:= "NONE"
                var valueInputsInterface4 interface{} = valueInputs4
                var listInputsConfigs1 = []model.Input{

<!-- PDF page 220 -->

{
                      Name: "retryJobConfig.retryJobType",
                      Value: &valueInputsInterface4,
                   },
                }
                valueInputs5:= "false"
                var valueInputsInterface5 interface{} = valueInputs5
                valueInputs6:= "NONE"
                var valueInputsInterface6 interface{} = valueInputs6
                var listInputsConfigs2 = []model.Input{
                   {
                       Name: "schedulerConfig.isSchedulerJob",
                       Value: &valueInputsInterface5,
                   },
                   {
                       Name: "schedulerConfig.disposableType",
                       Value: &valueInputsInterface6,
                   },
                }
                valueInputs7:= "1"
                var valueInputsInterface7 interface{} = valueInputs7
                valueInputs8:= "false"
                var valueInputsInterface8 interface{} = valueInputs8
                valueInputs9:= "1"
                var valueInputsInterface9 interface{} = valueInputs9
                valueInputs10:= "false"
                var valueInputsInterface10 interface{} = valueInputs10
                var listInputsConfigs3 = []model.Input{
                   {
                       Name: "throttlingConfig.numExtractors",
                       Value: &valueInputsInterface7,
                   },
                   {
                       Name: "throttlingConfig.submitToCluster",
                       Value: &valueInputsInterface8,
                   },
                   {
                       Name: "throttlingConfig.numLoaders",
                       Value: &valueInputsInterface9,
                   },
                   {
                       Name: "throttlingConfig.recordDirtyData",
                       Value: &valueInputsInterface10,
                   },
                }
                var listConfigsDriverConfigValues = []model.Configs{
                   {
                       Inputs: listInputsConfigs1,
                       Name: "retryJobConfig",
                   },
                }
                driverconfigvaluesJobs := &model.ConfigValues{
                   Configs: listConfigsDriverConfigValues,
                }
                valueInputs11:= "dis-lkGm"
                var valueInputsInterface11 interface{} = valueInputs11
                valueInputs12:= "|"
                var valueInputsInterface12 interface{} = valueInputs12
                valueInputs13:= "1&2&3"
                var valueInputsInterface13 interface{} = valueInputs13
                var listInputsConfigs4 = []model.Input{
                   {
                       Name: "toJobConfig.streamName",
                       Value: &valueInputsInterface11,
                   },
                   {
                       Name: "toJobConfig.separator",
                       Value: &valueInputsInterface12,
                   },

<!-- PDF page 221 -->

{
                        Name: "toJobConfig.columnList",
                        Value: &valueInputsInterface13,
                      },
                  }
                  var listConfigsToConfigValues = []model.Configs{
                      {
                         Inputs: listInputsConfigs4,
                         Name: "toJobConfig",
                      },
                  }
                  toconfigvaluesJobs := &model.ConfigValues{
                      Configs: listConfigsToConfigValues,
                  }
                  var listJobsbody = []model.Job{
                      {
                         JobType: model.GetJobJobTypeEnum().NORMAL_JOB,
                         FromConnectorName: "elasticsearch-connector",
                         ToConfigValues: toconfigvaluesJobs,
                         ToLinkName: "dis",
                         DriverConfigValues: driverconfigvaluesJobs,
                         FromConfigValues: fromconfigvaluesJobs,
                         ToConnectorName: "dis-connector",
                         Name: "es_css",
                         FromLinkName: "css",
                      },
                  }
                  request.Body = &model.CdmRandomCreateAndStartJobJsonReq{
                      Clusters: listClustersbody,
                      Jobs: listJobsbody,
                  }
                  response, err := client.CreateAndStartRandomClusterJob(request)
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

## 错误码
              请参见错误码。
