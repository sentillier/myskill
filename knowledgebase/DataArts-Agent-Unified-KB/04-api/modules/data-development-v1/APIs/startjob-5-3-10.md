---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "StartJob"
method: "POST"
path: "/v1/{project_id}/jobs/{job_name}/start"
risk_level: "write"
deprecated: false
source_pages: [491, 492, 493]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.10 启动作业 - StartJob

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 491 -->

## 功能介绍
              本接口用于执行调度一个作业。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  POST /v1/{project_id}/jobs/{job_name}/start
              ●   参数说明

**表 5-176 URI 参数说明**
                   参数名            是否      参数类型         说明
                                  必选

                   project_id     是       String       项目编号，获取方法请参见项目ID和账
                                                       号ID。

                   job_name       是       String       作业名称。

<!-- PDF page 492 -->

## 请求参数

**表 5-177 请求 Header 参数**

               参数名          是否必选     参数类型           说明

               workspac     否        String         工作空间id。获取方法请参见实例ID和
               e                                    工作空间ID。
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

**表 5-178 参数说明**

               参数名          是否必选     类型             描述

               jobParam     否        List<JobPara   作业启动的参数。
               s                     m>

               start_date   否        Long           启动日期。比如：20241030

               ignore_fir   否        boolean        忽略首天依赖。
               st_self_de
               p

**表 5-179 JobParam 数据结构说明**

               参数名          是否必选     参数类型           说明

               name         是        String         参数名称，长度不能超过64个字符。

               value        是        String         参数值，长度不能超过1024个字符。

               paramTyp     否        String         参数类型。
               e                                    ● variable：变量
                                                    ● constants：常量

## 响应参数
              无

<!-- PDF page 493 -->

## 请求示例
              启动作业myJob。
              POST /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/myJob/start
              {
                "jobParams": [
                  {
                    "name": "string",
                    "value": "string",
                    "paramType": "variable"
                  }
                ]
              }

## 响应示例
              ●    成功响应
                   HTTP状态码 204
              ●    失败响应
                   HTTP状态码 400
                   {
                       "error_code":"DLF.30100",
                       "error_msg":"The job does not exists."
                   }
