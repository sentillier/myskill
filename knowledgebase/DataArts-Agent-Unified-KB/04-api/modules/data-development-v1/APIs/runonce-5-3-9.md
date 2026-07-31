---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "RunOnce"
method: "POST"
path: "/v1/{project_id}/jobs/{job_name}/run-immediate"
risk_level: "write"
deprecated: false
source_pages: [488, 489, 490]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.9 立即执行作业 - RunOnce

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 488 -->

## 功能介绍
              本接口用于立即执行作业，验证作业是否能执行成功。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●         如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●         如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●         URI格式
                        POST /v1/{project_id}/jobs/{job_name}/run-immediate
              ●         参数说明

<!-- PDF page 489 -->

**表 5-171 URI 参数说明**

                  参数名              是否     参数类型         说明
                                   必选

                  project_id       是      String       项目编号，获取方法请参见项目ID和账
                                                       号ID。

                  job_name         是      String       作业名称。

## 请求参数

**表 5-172 请求 Header 参数**

               参数名             是否必      参数类型           说明
                               选

               workspace       否        String         工作空间id。获取方法请参见实例ID和
                                                       工作空间ID。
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

**表 5-173 参数说明**

               参数名             是否必      参数类型           说明
                               选

               jobParams       否        List<JobPara   作业立即执行的参数。
                                        m>

               useExecutionU   否        String         是否使用执行账号，取值范围为
               ser                                     “true”或者“false”。如果没有设
                                                       置，则生效的值为“false”。

**表 5-174 JobParam 数据结构说明**

               参数名             是否必      参数类型           说明
                               选

               name            是        String         参数名称，长度不能超过64个字符。

<!-- PDF page 490 -->

参数名                    是否必          参数类型          说明
                                      选

               value                  是            String        参数值，长度不能超过1024个字符。

               type                   否            String        参数类型。
                                                                 ● variable：变量
                                                                 ● constants：常量

## 响应参数

**表 5-175 参数说明**
               参数名                     是否必         参数类型         说明
                                       选

               instanceId              是           Long         作业实例id。

## 请求示例
              单次执行作业myJob。作业中的参数为aaa，参数值为111，作业中的参数为bbb，参
              数值为222。
              POST /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/myJob/run-immediate?job_path=/layer1/layer2
              {
                "jobParams": [
                   {
                      "name": "aaa",
                      "value": "111"
                   },
                   {
                      "name": "bbb",
                      "value": "222"
                   }
                ]
              }

## 响应示例
              ●    成功响应
                   {
                       "instanceId":132343
                   }

              ●    失败响应
                   HTTP状态码 400
                   {
                       "error_code":"DLF.30100",
                       "error_msg":"The job does not exists."
                   }
