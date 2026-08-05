---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "ListFactoryJobs"
method: "GET"
path: "/v2/{project_id}/factory/jobs"
risk_level: "read"
deprecated: false
source_pages: [612, 613, 614, 615, 616]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.21 查询作业列表 - ListFactoryJobs

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。
>
> Agent 执行提示：如果当前 KooCLI/Huawei SDK 不支持 `ListFactoryJobs`，不要停止在客户端能力缺口；按 [AK/SK 自签名 REST API 兜底指南](../../../rest-api-aksk-fallback.md)构造此 GET 请求，并在每次发送前重新签名。

<!-- PDF page 612 -->

## 功能介绍
              查询作业列表清单

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/factory/jobs

**表 6-111 路径参数**

               参数              是否必选               参数类型      描述

               project_id      是                  String    项目ID，获取方法请参见项目ID
                                                            和账号ID。

**表 6-112 Query 参数**

               参数              是否必选               参数类型      描述

               limit           否                  Integer   分页返回结果，指定每页最大记
                                                            录数。范围[1,1000]
                                                            默认值：100

               offset          否                  Integer   分页列表的页数，默认值为0，
                                                            取值范围大于等于0。

<!-- PDF page 613 -->

参数              是否必选       参数类型      描述

               job_type        否          String    作业类型:
                                                    - REAL_TIME: 实时处理
                                                    - BATCH: 批处理（默认）

               job_name        否          String    作业名称。

               job_id          否          String    作业ID，多个ID以英文逗号分
                                                    隔，最多50个。

               status          否          String    作业状态：
                                                    ● STARTING：启动中（实
                                                      时）。
                                                    ● NORMAL：正常（实时）。
                                                    ● EXCEPTION：异常（实
                                                      时）。
                                                    ● STOPPING：停止中（实
                                                      时）。
                                                    ● STOPPED：停止。
                                                    ● SCHEDULING：调度中（批
                                                      处理）。
                                                    ● PAUSED：暂停（批处理）。
                                                    ● PAUSE：暂停（实时）。
                                                    ● ABNORMAL：异常（实
                                                      时）。

               need_alarms     否          Boolean   是否需要返回作业配置的告警信
                                                    息。

               tags            否          String    作业标签。

               match_all_tag   否          Boolean   匹配所有标签。
               s

               connection_n    否          String    数据连接名称。
               ame

               source_type     否          String    源端数据连接类型（集成作业源
                                                    端类型）。

               source_name     否          String    源端数据连接名称（集成作业源
                                                    端数据连接名称）。

               sink_type       否          String    目的端数据连接类型（集成作业
                                                    目的端类型）。

               sink_name       否          String    目的端数据连接名称（集成作业
                                                    目的端数据连接名称）。

<!-- PDF page 614 -->

## 请求参数
              无

## 响应参数
              状态码：200

**表 6-113 响应 Body 参数**

               参数                   参数类型          描述

               total                Integer       作业总数

               jobs                 Array of      作业列表
                                    JobResultV2
                                    objects

**表 6-114 JobResultV2**

               参数                   参数类型          描述

               name                 String        作业名称

               job_type             String        作业类型

               status               String        作业状态

               create_user          String        创建人

               create_time          Long          创建时间戳，单位毫秒

               start_time           Long          开始时间戳，单位毫秒

               end_time             Long          结束时间戳，单位毫秒

               last_instance_stat   String        最近一次实例的状态。批作业为最近一
               us                                 次已结束实例的状态，实时作业为最近
                                                  子作业实例的当前状态。

               last_instance_end    Long          最近实例结束时间戳，单位毫秒
               _time

               owner                String        作业负责人

               last_update_user     String        最后更新人

               priority             Integer       优先级

               flink_job_info       String        Flink作业信息（JSON格式）

               path                 String        作业路径

               single_node_job_fl   Boolean       是否为单任务作业
               ag

<!-- PDF page 615 -->

参数                        参数类型                描述

                  alarms                    Array of            告警信息列表
                                            JobAlarm objects

                  last_update_time          Long                最后更新时间戳，单位毫秒

                  single_node_job_t         String              单任务作业
                  ype

                  empty_running_jo          String              空跑作业标识
                  b

                  next_plan_time            String              下次计划执行时间。

**表 6-115 JobAlarm**

                  参数                        参数类型                描述

                  alarm_type                String              告警类型

                  topic_urn                 String              SMN主题URN

              状态码：400

**表 6-116 响应 Body 参数**

                  参数                        参数类型                描述

                  error_code                String              错误码。

                  error_msg                 String              错误描述。

## 请求示例
              /v2/{project_id}/factory/jobs?limit=2

## 响应示例
              状态码：200
              查询成功，返回作业列表。
              {
                  "jobs" : [ {
                    "create_time" : 1778730096000,
                    "create_user" : "ei_dlf_l00341563",
                    "empty_running_job" : "0",
                    "job_type" : "BATCH",
                    "last_instance_end_time" : 1778730592000,
                    "last_instance_status" : "success",
                    "last_update_time" : 1778730327000,
                    "last_update_user" : "ei_dlf_l00341563",

<!-- PDF page 616 -->

"name" : "migrationJob_6328",
                    "owner" : "ei_dlf_l00341563",
                    "path" : "/",
                    "priority" : 0,
                    "single_node_job_flag" : true,
                    "single_node_job_type" : "NormalJob",
                    "next_plan_time" : "2025-09-26T00:00:00+08",
                    "status" : "STOPPED"
                  }, {
                    "create_time" : 1777360805000,
                    "create_user" : "ei_dlf_l00341563",
                    "job_type" : "BATCH",
                    "last_update_time" : 1777361094000,
                    "last_update_user" : "ei_dlf_l00341563",
                    "name" : "MRSspark12AA",
                    "owner" : "ei_dlf_l00341563",
                    "path" : "/",
                    "priority" : 0,
                    "single_node_job_flag" : false,
                    "next_plan_time" : "2025-09-26T00:00:00+08",
                    "status" : "STOPPED"
                  } ],
                  "total" : 68
              }

              状态码：400
              查询失败
              {
                  "error_code" : "DLF.3051",
                  "error_msg" : "The request parameter is invalid."
              }

## 状态码
                  状态码             描述

                  200             查询成功，返回作业列表。

                  400             查询失败
