---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "脚本开发API"
operation_id: "ExecuteScript"
method: "POST"
path: "/v1/{project_id}/scripts/{script_name}/execute"
risk_level: "write"
deprecated: false
source_pages: [389, 390, 391]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.1.7 执行脚本 - ExecuteScript

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 389 -->

## 功能介绍
              该接口用于执行指定脚本，支持执行DWS SQL、DLI SQL、RDS SQL、Hive SQL、
              Spark SQL、Presto SQL、Shell、ClickHouse SQL、HetuEngine SQL、Python、
              Spark Python和Impala SQL脚本。脚本每执行一次，生成一个脚本实例。执行脚本接
              口是一个异步命令，需要通过查询脚本实例执行结果 - ListScriptResults获取执行状
              态和结果。

                               说明

                          DLI SQL和Presto SQL不支持多语句场景。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●            如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●            如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●            URI格式
                           POST /v1/{project_id}/scripts/{script_name}/execute

              ●            参数说明

<!-- PDF page 390 -->

**表 5-26 URI 参数说明**
                  参数名               是否    参数类型     说明
                                    必选

                  project_id        是     String   项目编号，获取方法请参见项目ID和账
                                                   号ID。

                  script_name       是     String   脚本名称。

## 请求参数

**表 5-27 请求 Header 参数**
               参数名        是否必选           参数类型      说明

               workspac   否              String    工作空间id。获取方法请参见实例ID和
               e                                   工作空间ID。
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

**表 5-28 参数说明**
               参数名              是否       参数类型       说明
                                必选

               params           否        Object     脚本参数Map<String,String>。如果脚
                                                    本中定义了参数，通过params携带参
                                                    数值。

              脚本参数指的是脚本内容里的参数，如下所示：

<!-- PDF page 391 -->

## 响应参数

**表 5-29 参数说明**
               参数名                     是否          参数类型           说明
                                       必选

               instanceId              是           String         执行脚本的实例ID。在查询脚本实例执行
                                                                  结果 - ListScriptResults使用instanceId获
                                                                  取执行结果。

## 请求示例
              执行脚本名称为dws_sql的脚本，脚本中参数tableVar的值为cities，脚本中参数time的
              值为2019-07-25。
              POST /v1/b384b9e9ab9b4ee8994c8633aabc9505/scripts/dws_sql/execute
              {
                "params": {
                  "tableVar": "cities",
                  "time": "2019-07-25"
                }
              }

## 响应示例
              ●    成功响应
                   HTTP状态码 200
              ●    失败响应
                   HTTP状态码 400
                   {
                       "error_code":"DLF.6201",
                       "error_msg":"The script does not exist."
                   }

## 状态码
              状态码请参见状态码。
