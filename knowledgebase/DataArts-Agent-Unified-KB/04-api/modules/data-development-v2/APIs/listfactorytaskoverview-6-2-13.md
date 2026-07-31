---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "ListFactoryTaskOverview"
method: "GET"
path: "/v2/{project_id}/factory/monitor/task-statistics-overview"
risk_level: "read"
deprecated: false
source_pages: [568, 569, 570, 571]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.13 查询实例运行状态 - ListFactoryTaskOverview

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 568 -->

## 功能介绍
              此接口可以查询实例运行状态，包括当天、昨天、前天以及近7天的实例状态情况。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  GET /v2/{project_id}/factory/monitor/task-statistics-overview
              ●   参数说明

**表 6-65 URI 参数说明**

                      参数名                  是否         参数类型     说明
                                           必选

                      project_id           是          String   项目编号，获取方法请参见项目ID和账
                                                               号ID。

**表 6-66 Query 参数**

                      参数                  是否          参数类型     描述
                                          必选

                      is_own              否           String   是否查询当前用户的实例，默认为
                                                               false，表示查询全部用户实例，为true
                                                               时，表示查询当前用户的实例。

<!-- PDF page 569 -->

参数           是否     参数类型     描述
                                必选

                   query_days   否      String   查询的天数，取值范围为：today、
                                                yesterday、before_yesterday、all，默
                                                认为today，表示查询今天的数据，支持
                                                查询近7天的数据。
                                                today：查询当天的实例状态数量。
                                                yesterday：查询昨天的实例状态数量。
                                                before_yesterday：查询前天的实例状态
                                                数量。
                                                all查询7天前到当天的实例状态总量。

## 请求参数

**表 6-67 请求 Header 参数**
               参数名          是否必选     参数类型        说明

               workspac     否        String      工作空间id。获取方法请参见实例ID和
               e                                 工作空间ID。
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

               X-Auth-      否        String      IAM Token
               Token                             最小长度：0
                                                 最大长度：4096

## 响应参数

**表 6-68 响应参数说明**
               参数名              是否   参数类型       说明
                                必选

               fail_count       否    Integer    失败的实例数量

<!-- PDF page 570 -->

参数名                     是否        参数类型         说明
                                       必选

               force_success_c         否         Integer      强制成功的实例数量
               ount

               freeze_count            否         Integer      冻结的实例数量

               ignore_success_         否         Integer      忽略失败的实例数量
               count

               manual_stop_c           否         Integer      取消的实例数量
               ount

               pause_count             否         Integer      暂停的实例数量

               running_count           否         Integer      运行中的实例数量

               running_excepti         否         Integer      异常的实例数量。
               on_count

               skip_count              否         Integer      跳过的实例数量

               success_count           否         Integer      运行成功的实例数量

               waiting_confir          否         Integer      待确认执行的实例数量
               m_count

               waiting_count           否         Integer      等待运行的实例数量

               total_count             否         Integer      实例总数

## 请求示例
              GET /v2/b384b9e9ab9b4ee8994c8633aabc9505/factory/monitor/task-statistics-overview?
              is_own=false&query_days=today

## 响应示例
              ●    成功响应
                   HTTP状态码 200
                   {
                       "fail_count": 0,
                       "force_success_count": 0,
                       "freeze_count": 0,
                       "ignore_success_count": 0,
                       "manual_stop_count": 0,
                       "pause_count": 0,
                       "running_count": 0,
                       "running_exception_count": 0,
                       "skip_count": 0,
                       "success_count": 1,
                       "total_count": 1,
                       "waiting_confirm_count": 0,
                       "waiting_count": 0
                   }

              ●    失败响应
                   HTTP状态码 400

<!-- PDF page 571 -->

{
                    "error_code": "DLF.21113",
                    "error_msg": "The task query parameters [today2] are incorrect. Currently, the supported types of
                  parameters are today, yesterday, before_yesterday, and all."
                  }
