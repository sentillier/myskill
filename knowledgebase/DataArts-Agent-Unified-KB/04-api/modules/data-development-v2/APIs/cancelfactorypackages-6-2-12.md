---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "作业开发API"
operation_id: "CancelFactoryPackages"
method: "POST"
path: "/v2/{project_id}/factory/release-packages/unpack"
risk_level: "write"
deprecated: false
source_pages: [566, 567, 568]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.2.12 撤销任务包 - CancelFactoryPackages

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 566 -->

## 功能介绍
              目前支持发布包管理中相关包的撤销，支持撤销多个任务包。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  POST /v2/{project_id}/factory/release-packages/unpack
              ●   参数说明

**表 6-62 URI 参数说明**
                      参数名                  是否         参数类型           说明
                                           必选

                      project_id           是          String         项目编号，获取方法请参见项目ID和账
                                                                     号ID。

<!-- PDF page 567 -->

## 请求参数

**表 6-63 请求 Header 参数**

               参数名           是否必选             参数类型              说明

               workspac      否                String            工作空间id。获取方法请参见实例ID和
               e                                                工作空间ID。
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

               X-Auth-       否                String            IAM Token
               Token                                            最小长度：0
                                                                最大长度：4096

               Content-      否                String            有Body体的情况下必选，无Body体的情
               Type                                             况下则无需填写和校验。
                                                                示例：Content-Type: application/
                                                                json;charset=UTF-8

**表 6-64 请求 Body 参数**

               参数名           是否必选             参数类型              说明

               package_i     否                array[string]     发布包ID集合。获取方法请参见“查询
               ds                                               发布包列表”的响应参数。

## 响应参数
              无

## 请求示例
              POST /v2/b384b9e9ab9b4ee8994c8633aabc9505/factory/release-packages/unpack
              {"package_ids":["12","13"]}

## 响应示例
              ●    成功响应
                   HTTP状态码 200

<!-- PDF page 568 -->

●   失败响应
                  HTTP状态码 400
                  {
                      "error_code": "DLF.20810",
                      "error_msg": "Task does not exist."
                  }
