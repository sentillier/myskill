---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "ListFactoryAlarmInfo"
method: "GET"
path: "/v2/{project_id}/factory/alarm-info"
risk_level: "read"
deprecated: false
source_pages: [560, 561, 562, 563]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.10 查询告警通知记录 - ListFactoryAlarmInfo

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 560 -->

## 功能介绍
              此接口可以查询指定时间段内的告警通知记录。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●     URI格式
                    GET /v2/{project_id}/factory/alarm-info
              ●     参数说明

**表 6-52 URI 参数说明**
                        参数名                是否         参数类型       说明
                                           必选

                        project_id         是          String     项目编号，获取方法请参见项目ID和账
                                                                 号ID。

<!-- PDF page 561 -->

**表 6-53 Query 参数**

                   参数               是否     参数类型       描述
                                    必选

                   start_time       否      Long       告警的开始时间，默认当前时间的前一
                                                      个小时，13位时间戳。

                   end_time         否      Long       告警的最后时间，默认为当前时间，13
                                                      位时间戳，支持查询最近一周的时间段

                   offset           否      Integer    分页的起始页，默认值为0。取值范围大
                                                      于等于0。

                   limit            否      Integer    分页返回结果，指定每页最大记录数。
                                                      默认值为100，取值范围为[1, 1000]

## 请求参数

**表 6-54 请求 Header 参数**

               参数名          是否必选         参数类型         说明

               workspac     否            String       工作空间id。获取方法请参见实例ID和
               e                                      工作空间ID。
                                                      ● 如果不设置该参数，默认查询default
                                                        工作空间下的数据。
                                                      ● 如果需要查询其他工作空间的数据，
                                                        需要带上该消息头。
                                                          说明
                                                           ● 多个DataArts Studio实例需要指定工
                                                             作空间。
                                                           ● 当工作空间里面没有default工作空间
                                                             时，工作空间为必填参数，否则会报
                                                             错。

               X-Auth-      否            String       IAM Token
               Token                                  最小长度：0
                                                      最大长度：4096

## 响应参数

**表 6-55 参数说明**

               参数名              是否       参数类型        说明
                                必选

               alarm_info       否        List<Alar   通知记录信息，请参考表6-56。
                                         mInfo>

<!-- PDF page 562 -->

参数名                 是否        参数类型          说明
                                   必选

               total               否         Integer       通知记录数量。

**表 6-56 AlarmInfo 数据结构**
               参数名                  是否       参数类型           说明
                                    必选

               alarm_time           否        Long           告警通知时间。

               job_name             否        String         作业名称。

               schedule_type        否        Integer        作业实例调度方式。取值范围如下：
                                                            0：正常调度
                                                            2：手工调度
                                                            5：补数据
                                                            6：子作业调度
                                                            7：单次调度

               send_msg             否        String         发送信息。

               plan_time            否        Long           计划时间。

               remind_type          否        Integer        告警通知类型，取值范围如下：
                                                            0：运行成功
                                                            1：运行异常/失败
                                                            3：未完成
                                                            4：资源繁忙
                                                            12：周期未完成
                                                            13：运行取消
                                                            14：失败作业重跑成功
                                                            15：作业改动

               send_status          否        Integer        发送状态，取值范围如下：
                                                            0：发送成功
                                                            1：发送失败

               job_id               否        Long           作业ID。

## 请求示例
              GET /v2/b384b9e9ab9b4ee8994c8633aabc9505/factory/alarm-info?
              start_time=1702378620000&end_time=1702710169595&limit=3&offset=0

<!-- PDF page 563 -->

## 响应示例
              ●   成功响应
                  HTTP状态码 200
                  {
                      "alarm_info": [
                        {
                          "alarm_time": 1702710169460,
                          "job_name": "job_0998",
                          "schedule_type": 0,
                          "send_msg": "success",
                          "plan_time": 1702378440000,
                          "remind_type": 0,
                          "send_status": 0,
                          "instance_name": "N_赋值_20250813000100",
                          "instance_id": 1193763,
                          "job_id": 911925
                        },
                        {
                          "job_name": "job_0998",
                          "schedule_type": 0,
                          "send_msg": "success",
                          "remind_type": 0,
                          "send_status": 0,
                          "instance_name": "N_赋值_20250813000100",
                          "instance_id": 1193763,
                          "alarm_time": 1702710169375,
                          "plan_time": 1702378260000,
                          "job_id": 911925
                        }
                      ],
                      "total": 20
                  }

              ●   失败响应
                  HTTP状态码 400
                  {
                      "error_code": "DLF.20810",
                      "error_msg": "Task does not exist."
                  }
