---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "ExportJobList"
method: "POST"
path: "/v1/{project_id}/jobs/batch-export"
risk_level: "write"
deprecated: false
source_pages: [482, 483, 484]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.7 批量导出作业 - ExportJobList

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 482 -->

## 功能介绍
              此接口可以批量导出DLF作业定义，包括作业依赖的脚本和CDM作业定义。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●      URI格式
                     POST /v1/{project_id}/jobs/batch-export
              ●      参数说明

<!-- PDF page 483 -->

**表 5-161 URI 参数说明**
                    参数名                是否       参数类型          说明
                                       必选

                    project_id         是        String        项目编号，获取方法请参见项目ID和账
                                                              号ID。

## 请求参数

**表 5-162 请求 Header 参数**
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

**表 5-163 参数说明**
               参数名                 是否        参数类型           说明
                                   必选

               jobList             是         列表数据           要导出的作业名称列表，一次最多支持导
                                             结构             出100个作业。

               exportDepend        否         boolean        是否导出作业依赖的脚本和资源。
                                                            默认值：true

## 响应参数
              批量导出作业响应消息和导出作业响应消息一致，请参考响应参数。

## 请求示例
              导出两个作业，作业名称分别为job_batch和job_stream。是否导出作业依赖的脚本和
              资源默认为true。
              POST /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/batch-export
              {

<!-- PDF page 484 -->

"jobList":["job_batch","job_stream"],
                  "exportDepend":true
              }

## 响应示例
              ●      成功响应
                     响应消息的Content-Type是application/octet-stream，需要解析转化为一个文
                     件，可以参考解析响应消息体中的流样例代码。响应是一个压缩文件，文件名为
                     jobs.zip，解压后文件结构如下：
                     jobs
                     +---job_batch
                     |     dws_sql.script
                     |     job_batch.job
                     \---job_stream
                     job_stream.job

                     job_batch.job和job_stream.job是作业定义文件
                     dws_sql.script是job_batch.job所使用的DWS SQL脚本文件。
              ●      失败响应
                     HTTP状态码 400
                     {
                         "error_code":"DLF.3051",
                         "error_msg":"The request parameter is invalid."
                     }
