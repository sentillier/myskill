---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "DeleteJob"
method: "DELETE"
path: "/v1/{project_id}/jobs/{job_name}"
risk_level: "write"
deprecated: false
source_pages: [495, 496, 497]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.12 删除作业 - DeleteJob

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 495 -->

## 功能介绍
              本接口用于删除DLF作业，调度中的作业不允许删除，若要删除调度中的作业，请先停
              止该作业。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  DELETE /v1/{project_id}/jobs/{job_name}
              ●   参数说明

**表 5-182 URI 参数说明**
                   参数名            是否      参数类型       说明
                                  必选

                   project_id     是       String     项目编号，获取方法请参见项目ID和账号
                                                     ID。

                   job_name       是       String     作业名称。

**表 5-183 Query 参数**
                   参数             是否      参数类型        描述
                                  必选

                   approvers      否       String      审批人名称。
                                                      在开启审批开关后，需要填写该字段，表
                                                      示作业审批人。

<!-- PDF page 496 -->

## 请求参数

**表 5-184 请求 Header 参数**
               参数名           是否必选            参数类型              说明

               workspac      否               String            工作空间id。获取方法请参见实例ID和
               e                                               工作空间ID。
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

**表 5-185 参数说明**
               参数名                 是否        参数类型               说明
                                   必选

               approvers           否         List<JobAppro      在开启审批开关后，需要填写该字段，
                                             ver>               表示作业审批人，参考表5-186。
                                                                审批开关的配置请参见审批中心。

**表 5-186 审批人属性说明**
               参数名                     是否必选                   参数类型               说明

               approverName            是                      String             审批人名称。

## 响应参数
              无

## 请求示例
              DELETE /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/joba

              打开审批开关的情况下，删除作业的示例。
              DELETE /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/joba
              {
                "approvers": [
                 {
                   "approverName": "userName1"
                 },

<!-- PDF page 497 -->

{
                          "approverName": "userName2"
                      }
                  ]
              }

## 响应示例
              ●            响应
                           HTTP状态码 204
              ●            失败响应
                           HTTP状态码 400
                           {
                               "error_code":"DLF.30100",
                               "error_msg":"The job does not exists."
                           }

## 状态码
              状态码请参见状态码。
