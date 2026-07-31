---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "RestoreJobInstance"
method: "POST"
path: "/v1/{project_id}/jobs/{job_name}/instances/{instance_id}/restart"
risk_level: "write"
deprecated: false
source_pages: [499, 500, 501]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.14 重跑作业实例 - RestoreJobInstance

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 499 -->

## 功能介绍
              重跑指定作业实例。只有作业实例的状态是成功、失败和取消，才能重跑作业实例。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  POST /v1/{project_id}/jobs/{job_name}/instances/{instance_id}/restart
              ●   参数说明

**表 5-189 URI 参数说明**
                   参数名            是否       参数类型        说明
                                  必选

                   project_id     是        String      项目编号，获取方法请参见项目ID和账
                                                       号ID。

                   job_name       是        String      作业名称。

                   instance_id    是        Long        作业实例ID，获取方法请参见查询作业
                                                       实例列表 - ListJobInstances。

<!-- PDF page 500 -->

## 请求参数

**表 5-190 请求 Header 参数**
               参数名          是否必选     参数类型      说明

               workspac     否        String    工作空间id。获取方法请参见实例ID和
               e                               工作空间ID。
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

**表 5-191 参数说明**
               参数名          是否必选     类型        描述

               retry_loca   否        String    作业重跑的位置。error_node （从错误
               tion                            节点开始重跑） first_node （从第一个
                                               节点开始重跑）、 specified_node (从
                                               指定的节点开始) ，particular_node
                                               （仅重跑选中的节点），默认从第一个
                                               节点开始重跑。

               job_para     否        String    使用的作业参数。original_version （使
               m_version                       用原有作业参数）、latest_version （使
                                               用最新提交作业参数重跑）。

               ignore_ob    否        boolean   是否忽略obs监听。
               s_monitor

               node_na      否        String    指定的节点名。当retry_location选择
               me                              specified_node指定重跑节点，当
                                               retry_location选择particular_node时，
                                               重跑选中的节点。如果有多个节点，以
                                               英文逗号间隔分开。比如
                                               "node1,node2,node3"。

## 响应参数
              无

<!-- PDF page 501 -->

## 请求示例
              POST /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/job_batch/instances/34765/restart
              {
                "retry_location": "error_node",
                "job_param_version": "original_version"，
                "ignore_obs_monitor": "true",
                "node_name": "test_node"
              }

## 响应示例
              ●    成功响应
                   HTTP状态码 204
              ●    失败响应
                   HTTP状态码 400
                   {
                       "error_code":"DLF.30137",
                       "error_msg":"Job instance does not exist."
                   }
