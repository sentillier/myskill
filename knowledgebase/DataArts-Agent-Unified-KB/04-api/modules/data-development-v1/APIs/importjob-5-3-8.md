---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "ImportJob"
method: "POST"
path: "/v1/{project_id}/jobs/import"
risk_level: "write"
deprecated: false
source_pages: [484, 485, 486, 487, 488]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.8 导入作业 - ImportJob

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 484 -->

## 功能介绍
              将存放在OBS桶的作业文件导入到DLF，一次可以导入一个或多个作业。

                         说明

                     执行本接口之前，需要将作业文件放到OBS的桶中。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●      URI格式
                     POST /v1/{project_id}/jobs/import
              ●      参数说明

<!-- PDF page 485 -->

**表 5-164 URI 参数说明**

                   参数名               是否     参数类型          说明
                                     必选

                   project_id        是      String        项目编号，获取方法请参见项目ID和账
                                                          号ID。

## 请求参数

**表 5-165 请求 Header 参数**

               参数名           是否必选         参数类型            说明

               workspac      否            String          工作空间id。获取方法请参见实例ID和
               e                                          工作空间ID。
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

**表 5-166 参数说明**

               参数名               是否       参数类型             说明
                                 必选

               path              是        String           有OBS场景：作业定义文件在OBS上的
                                                           路径，作业定义文件的格式参考导出作
                                                           业的响应消息。例如obs://myBucket/
                                                           jobs.zip。

               params            否        Map<String,St    公共作业参数。
                                          ring>

               sameNamePoli      否        String           重名策略
               cy                                          ● SKIP：跳过
                                                           ● OVERWRITE：覆盖
                                                           默认值是SKIP。

               jobsParam         否        List<JobParam    指定作业参数，参考表5-167。
                                          >

               executeUser       否        String           执行作业的用户。

<!-- PDF page 486 -->

参数名            是否      参数类型             说明
                              必选

               targetStatus   否       String           在开启审批开关后，需要填写该字段。
                                                       表示创建作业的目标状态，有三种状
                                                       态：SAVED、SUBMITTED和
                                                       PRODUCTION，分别表示作业创建后
                                                       是保存态，提交态，生产态。
                                                       ● 保存态表示作业仅保存，无法调度
                                                         运行，需要提交并审核通过后才能
                                                         运行。
                                                       ● 提交态表示作业保存后会自动提
                                                         交，需要审核通过才能运行。
                                                       ● 生产态表示作业跳过审批环节，创
                                                         建后可以直接运行。注意：只有工
                                                         作空间的管理员用户才能创建生产
                                                         态的作业。

               approvers      否       List<JobAppro    在开启审批开关后，需要填写该字段，
                                      ver>             表示作业审批人，参考表5-168。
                                                       审批开关的配置请参见审批中心。

               resources      否       List<JobResou    如需替换资源，需要填写该字段，包含
                                      rceInfo>         替换的资源名和资源类型和替换后的资
                                                       源名。参考表5-169。

**表 5-167 JobParam 属性说明**

               参数名            是否必     参数类型              说明
                              选

               name           是       String            作业名称。

               params         否       Map<String,St     作业参数。
                                      ring>

**表 5-168 审批人属性说明**

               参数名                是否必选                参数类型       说明

               approverName       是                   String     审批人名称。

**表 5-169 资源表说明**

               参数名                是否必选                参数类型       说明

               name               是                   String     资源名。

<!-- PDF page 487 -->

参数名                     是否必选                   参数类型     说明

               type                    是                      String   资源类型，支持的
                                                                       资源类型如下：
                                                                       DWS_CONNECTIO
                                                                       N、
                                                                       DIS_STREAM、
                                                                       CDM_CLUSTER、
                                                                       MRS_CLUSTER、
                                                                       MRS_HIVE_CONN
                                                                       ECTION、
                                                                       MRS_SPARK_CON
                                                                       NECTION、
                                                                       GES_GRAPH、
                                                                       ROMA_INSTANCE
                                                                       、
                                                                       TICS_INSTANCE、
                                                                       DRS_TASK。

               replace                 否                      String   替换后的资源名。

## 响应参数

**表 5-170 参数说明**
               参数名                 是否        参数类         说明
                                   必选        型

               taskId              是         String      任务ID，请调用查询系统任务接口获取导入
                                                         状态。

## 请求示例
              从OBS路径上导入作业，如果有重名作业、脚本，则覆盖。所导入的作业定义文件在
              OBS上的路径为obs://aaaaa/job_batch.zip，指定的作业参数的作业名称为
              job_batch。
              POST /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/import
              {
                "path": "obs://aaaaa/job_batch.zip",
                "jobsParam": [
                   {
                     "name": "job_batch"
                   }
                ]
              }

              打开审批开关的情况下，从OBS路径上导入作业，如果有重名作业、脚本，则覆盖。
              POST /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/import
              {
                "path": "obs://aaaaa/job_batch.zip",
                "jobsParam": [
                   {
                     "name": "job_batch"

<!-- PDF page 488 -->

}
                      ],
                      "targetStatus": "SUBMITTED",
                      "approvers": [
                      {
                        "approverName": "userName1"
                      },
                      {
                        "approverName": "userName2"
                      }
                  ]
              }

## 响应示例
              ●         成功响应
                        HTTP状态码 200
                        {
                            "taskId":"008aae2e675933c7016759418e870000"
                        }

              ●         失败响应
                        HTTP状态码 400
                        {
                            "error_code":"DLF.20815",
                            "error_msg":"Fail to read OBS file."
                        }
