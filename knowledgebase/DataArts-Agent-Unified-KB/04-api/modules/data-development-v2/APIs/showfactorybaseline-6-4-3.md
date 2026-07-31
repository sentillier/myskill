---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "基线运维"
operation_id: "ShowFactoryBaseline"
method: "GET"
path: "/v2/{project_id}/factory/aiops/{instance_id}/baseline/{baseline_id}"
risk_level: "read"
deprecated: false
source_pages: [639, 640, 641, 642, 643, 644]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.4.3 查询基线任务详情 - ShowFactoryBaseline

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 639 -->

## 功能介绍
              查询基线任务详情。

## 调用方法
              请参见如何调用API。

<!-- PDF page 640 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/factory/aiops/{instance_id}/baseline/{baseline_id}

**表 6-139 路径参数**

               参数              是否必选             参数类型             描述

               project_id      是                String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

               instance_id     是                String           DataArts Studio实例ID，获取
                                                                 方法请参见实例ID和工作空间
                                                                 ID。

               baseline_id     是                String           基线任务ID，可通过查询基线任
                                                                 务列表接口获取。

## 请求参数

**表 6-140 请求 Header 参数**

               参数              是否必选             参数类型             描述

               X-Auth-Token    否                String           IAM Token，通过调用IAM服务
                                                                 获取用户Token接口获取（响应
                                                                 消息头中X-Subject-Token的
                                                                 值），使用Token认证时必选，
                                                                 最小长度：0，最大长度：
                                                                 4096。

               X-Project-Id    否                String           project_id，项目编号。获取方
                                                                 法请参见项目ID和账号ID，
                                                                 多project场景采用AK/SK认证的
                                                                 接口请求，则该字段必选。

               workspace       是                String           工作空间ID，获取方法请参见实
                                                                 例ID和工作空间ID。

## 响应参数
              状态码：200

<!-- PDF page 641 -->

**表 6-141 响应 Body 参数**
               参数                  参数类型               描述

               id                  String             基线任务ID。

               name                String             基线任务名称。

               version             Integer            版本号。

               create_time         Long               创建时间戳，单位毫秒。

               last_update_time    Long               最后更新时间戳，单位毫秒。

               type                String             基线任务类型。

               owner_id            String             责任人用户ID。

               owner_name          String             责任人用户名称。

               domain_id           String             责任人租户ID。

               domain_name         String             责任人租户名称。

               project_id          String             项目ID。

               instance_id         String             DataArts Studio实例ID。

               workspace_id        String             工作空间ID。

               sla_task_ids        Array of strings   保障作业ID列表。

               priority            Integer            优先级。

               sla_min             Integer            天基线承诺分钟。

               buffer              Integer            预警余量。

               sla_hour            Integer            天基线承诺小时。

               exp_min             Integer            天基线预警分钟。

               exp_hour            Integer            天基线预警小时。

               hour_exp_detail     String             小时基线的预警时间配置（JSON格
                                                      式），key为周期号，value为hh:mm格
                                                      式。hh的取值范围为[0,47]，mm的取值
                                                      范围为[0,59]。

               hour_sla_detail     String             小时基线的承诺时间配置（JSON格
                                                      式），key为周期号，value为hh:mm格
                                                      式。hh的取值范围为[0,47]，mm的取值
                                                      范围为[0,59]。

               enable              Boolean            是否生效。

               alarm_enable        Boolean            报警是否打开。

               baseline_alarm_en   Boolean            基线报警是否打开。
               able

<!-- PDF page 642 -->

参数                 参数类型               描述

               smn_topics         Array of           SMN主题列表。
                                  SmnTopic objects

               event_alarm        Array of strings   事件告警开启类型。

               event_smn_topics   Array of           事件告警SMN主题列表。
                                  SmnTopic objects

               sign_enable        Boolean            基线签署是否打开。

               period             Array of           承诺时间周期列表，小时基线时生效。
                                  PeriodSlaTimeV2
                                  objects

**表 6-142 SmnTopic**

               参数                 参数类型               描述

               name               String             名称。

               urn                String             smn urn。

               notify_method      String             告警方式：主题、责任人，值班表和钉
                                                     钉机器人。

               protocol           String             告警协议：短信、邮件、电话，示例：
                                                     ["email"] "email"：邮件传输协
                                                     议,"sms"：短信传输协议,"callnotify":语
                                                     音, "dingding":个人钉钉。

               other_persons      String             抄送人，示例：["lin","hua"]。

               max_send_times     Integer            最大告警次数。

               send_interval      Integer            告警间隔。

               duty_schedule_id   Long               值班表id。

               duty_schedule_na   String             值班表名称。
               me

               smn_config_id      String             机器人id。

               smn_config_name    String             机器人名称。

**表 6-143 PeriodSlaTimeV2**

               参数                 参数类型               描述

               period_num         Long               周期序号。

               period_time        String             相应周期的时间。

<!-- PDF page 643 -->

状态码：400

**表 6-144 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码。

                  error_msg                String                   错误描述。

## 请求示例
              查询基线任务详情。
              GET /v2/62099355b894428e8916573ae635f1f9/factory/aiops/65212faf-91e2-4914-a116-be71b1aaf49e/
              baseline/1317695290897940652

## 响应示例
              状态码：200
              调用成功的响应体。
              {
                  "id" : "1317695290897940652",
                  "name" : "11134dddd2",
                  "version" : 1,
                  "create_time" : 1770185528978,
                  "last_update_time" : 1770185528978,
                  "type" : "HOUR",
                  "owner_id" : "7b71e498e75d44048c9a22dd3c54f978",
                  "owner_name" : "ei_dlf_l00341563",
                  "domain_id" : "61c2cde19d9c47cfb2123d4c8ec0d1e8",
                  "domain_name" : "ei_dlf_l00341563",
                  "project_id" : "62099355b894428e8916573ae635f1f9",
                  "instance_id" : "undefined",
                  "workspace_id" : "62fbba734e634c5087656fc3ff7adf34",
                  "sla_task_ids" : [ "935334" ],
                  "priority" : 3,
                  "sla_min" : 59,
                  "buffer" : 3600000,
                  "sla_hour" : 0,
                  "exp_min" : null,
                  "exp_hour" : null,
                  "hour_exp_detail" : null,
                  "hour_sla_detail" : null,
                  "enable" : true,
                  "alarm_enable" : true,
                  "baseline_alarm_enable" : true,
                  "smn_topics" : [ {
                    "name" : null,
                    "urn" : null,
                    "notify_method" : "DUTY_SCHEDULE",
                    "protocol" : "[\"sms\",\"email\",\"callnotify\"]",
                    "other_persons" : null,
                    "max_send_times" : 5,
                    "send_interval" : 5,
                    "duty_schedule_id" : 2,
                    "duty_schedule_name" : "444",
                    "smn_config_id" : null,

<!-- PDF page 644 -->

"smn_config_name" : null
                  } ],
                  "event_alarm" : [ ],
                  "event_smn_topics" : [ ],
                  "sign_enable" : false,
                  "period" : [ {
                    "period_num" : 1,
                    "period_time" : "00:59"
                  }]
              }

              状态码：400
              调用失败的返回体。
              {
                  "error_msg" : "The value of parameter [baseline_id] does not exist, please check again its value.",
                  "error_code" : "DLF.21203"
              }

## 状态码
                  状态码             描述

                  200             调用成功的响应体。

                  400             调用失败的返回体。
