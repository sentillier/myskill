---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "UpdateFactoryJobName"
method: "PUT"
path: "/v2/{project_id}/factory/jobs/{job_name}/rename"
risk_level: "write"
deprecated: false
source_pages: [534, 535, 536, 537]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.4 修改作业名称 - UpdateFactoryJobName

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 534 -->

## 功能介绍
              对作业名称进行重命名操作。

<!-- PDF page 535 -->

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  PUT /v2/{project_id}/factory/jobs/{job_name}/rename
              ●   参数说明

**表 6-22 URI 参数说明**
                   参数名            是否      参数类型       说明
                                  必选

                   project_id     是       String     项目编号，获取方法请参见项目ID和账
                                                     号ID。

                   job_name       是       String     原作业名称。

## 请求参数

**表 6-23 请求 Header 参数**
               参数名         是否必选         参数类型          说明

               workspac    否            String        工作空间id。获取方法请参见实例ID和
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

<!-- PDF page 536 -->

参数名              是否必选             参数类型           说明

                  X-Auth-          否                String         使用Token认证时该字段必选，用户
                  Token                                            Token的长度要求如下：
                                                                   最小长度：0
                                                                   最大长度：4096

                  Content-         否                String         有Body体的情况下必选，无Body体的情
                  Type                                             况下则无需填写和校验。
                                                                   示例：Content-Type: application/
                                                                   json;charset=UTF-8

                  Authoriza        否                String         使用AK/SK进行认证时该字段必选。
                  tion

                  Host             否                String         使用AK/SK进行认证时该字段必选。

**表 6-24 Body 参数说明**

                  参数名               是否必          参数类型         说明
                                    选

                  name              是            String       新的作业名称。

## 响应参数

**表 6-25 参数说明**

                  参数名                     是否        参数类型      说明
                                          必选

                  is_success              是         Boolean   true或者false

                  status_code             是         Integer   状态响应码

## 请求示例
              PUT /v2/62099355b894428e8916573ae635f1f9/factory/jobs/job_2284221/rename

              {
                  "name": "job_4269F"
              }

## 响应示例
              ●      成功响应
                     HTTP状态码 200
                     {
                         "is_success": true,

<!-- PDF page 537 -->

"status_code": 200
                  }

              ●   失败响应
                  HTTP状态码 400
                  {
                      "error_code": "DLF.30100",
                      "error_msg": "Job[job_2284221] does not exist"
                  }
