---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "DeployFactoryPackages"
method: "POST"
path: "/v2/{project_id}/factory/release-packages/deploy"
risk_level: "write"
deprecated: false
source_pages: [563, 564, 565, 566]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.11 发布任务包 - DeployFactoryPackages

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 563 -->

## 功能介绍
              目前支持发布包管理中相关包的发布，支持发布多个任务包。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 564 -->

## URI
              ●   URI格式
                  POST /v2/{project_id}/factory/release-packages/deploy
              ●   参数说明

**表 6-57 URI 参数说明**
                   参数名            是否      参数类型        说明
                                  必选

                   project_id     是       String      项目编号，获取方法请参见项目ID和账
                                                      号ID。

## 请求参数

**表 6-58 请求 Header 参数**
               参数名         是否必选         参数类型           说明

               workspac    否            String         工作空间id。获取方法请参见实例ID和
               e                                       工作空间ID。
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

               X-Auth-     否            String         IAM Token
               Token                                   最小长度：0
                                                       最大长度：4096

               Content-    否            String         有Body体的情况下必选，无Body体的情
               Type                                    况下则无需填写和校验。
                                                       示例：Content-Type: application/
                                                       json;charset=UTF-8

<!-- PDF page 565 -->

**表 6-59 请求 Body 参数**
               参数名              是否必选             参数类型             说明

               package_i        是                array[string]    发布包ID集合，不能为空，且一次不能
               ds                                                 超过100个。发布包ID请通过“查询发
                                                                  布包列表”接口获取。

               startup_m        否                Integer          发布后是否立即启动作业。取值范围为0
               ode                                                和1，默认为1。
                                                                  1：发布成功后立即启动作业
                                                                  0：不立即启动

## 响应参数

**表 6-60 响应参数说明**
               参数名                     是否        参数类型            说明
                                       必选

               deploy_packag           否         List<Obje       发布包信息，请参考表6-61。
               e_details                         ct>

**表 6-61 deploy_package_details 数据结构**
               参数名                     是否            参数类型        说明
                                       必选

               asy_subtask_nu          否             Integer     总的异步执行的子任务个数。
               m

               asy_task_id             否             String      异步作业id，返回给前台轮询结果。

               package_id              否             Long        发布包ID。

## 请求示例
              POST /v2/b384b9e9ab9b4ee8994c8633aabc9505/factory/release-packages/deploy
              {
                "package_ids": ["23"],
                "startup_mode": 0
              }

## 响应示例
              ●    成功响应
                   HTTP状态码 200
                   {
                       "deploy_package_details": [
                         {
                            "asy_subtask_num": 1,

<!-- PDF page 566 -->

"asy_task_id": "ff8080818c81c8ab018c8b43f85d0008",
                               "package_id": 23
                           }
                       ]
                  }

              ●   失败响应
                  HTTP状态码 400
                  {
                      "error_code": "DLF.20810",
                      "error_msg": "Task does not exist."
                  }
