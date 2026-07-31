---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "ListJobInstances"
method: "GET"
path: "/v1/{project_id}/jobs/instances/detail"
risk_level: "read"
deprecated: false
source_pages: [505, 506, 507, 508, 509]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.16 查询作业实例列表 - ListJobInstances

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 505 -->

## 功能介绍
              查询作业实例列表。

              对于配置了周期调度或事件触发调度的批处理作业，触发一次运行就会产生一个作业
              实例。如果实时作业里面包含了配置周期调度或事件触发调度节点，可以通过此接口
              查询节点所关联的子作业的实例列表，参数jobName格式为[实时作业名称]_[节点名
              称]。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  GET /v1/{project_id}/jobs/instances/detail
              ●   参数说明

**表 5-196 URI 参数说明**

                   参数名            是否       参数类型         说明
                                  必选

                   project_id     是        String       项目编号，获取方法请参见项目ID和账
                                                        号ID。

**表 5-197 Query 参数**

                   参数              是否      参数类型         描述
                                   必选

                   jobName         否       String       作业名称。
                                                        ● 如果要查询指定批处理作业的实例列
                                                          表，jobName就是批处理作业名称；
                                                        ● 如果要查询实时作业下某个节点关联
                                                          的子作业，jobName格式为[实时作业
                                                          名称]_[节点名称]。

<!-- PDF page 506 -->

参数             是否   参数类型      描述
                                 必选

                  minPlanTime    否    Long      返回作业实例开始运行时间大于
                                                minPlanTime的作业实例，单位为毫秒
                                                ms，默认设置为查询当天0点。

                  maxPlanTim     否    Long      返回作业实例开始运行时间小于
                  e                             maxPlanTime的作业实例，单位为毫秒
                                                ms，默认设置为此时的时间点，且开始
                                                时间和结束时间的查询范围不超过7天。

                  limit          否    int       分页返回结果，指定每页最大记录数。
                                                范围[1,1000]
                                                默认值：10

                  offset         否    int       分页的起始页，默认值为0。取值范围大
                                                于等于0。

                  status         否    String    实例运行状态：
                                                ● waiting：等待运行
                                                ● running：运行中
                                                ● success：运行成功
                                                ● forceSuccess：强制成功
                                                ● ignoreSuccess：忽略失败
                                                ● freeze：冻结
                                                ● skip-by-depend：跳过
                                                ● waiting-confirm：待确认执行
                                                ● fail：运行失败
                                                ● running-exception：运行异常
                                                ● pause：暂停
                                                ● manual-stop：取消

                  instanceType   否    int       作业调度方式：
                                                ● 0：正常调度
                                                ● 2：手工调度
                                                ● 5：补数据
                                                ● 6：子作业调度
                                                ● 7：单次调度

                  preciseQuery   否    boolean   支持通过作业名进行精确查询。

<!-- PDF page 507 -->

## 请求参数

**表 5-198 请求 Header 参数**
               参数名         是否必选       参数类型          说明

               workspac    否          String        工作空间id。获取方法请参见实例ID和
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

## 响应参数

**表 5-199 参数说明**
               参数名             是否     参数类型         说明
                               必选

               total           是      int          总记录数

               instances       是      List<Insta   作业实例状态，参考表5-200。
                                      nce>

**表 5-200 Instance 属性说明**
               参数名             是否     参数类型         说明
                               必选

               jobName         是      String       作业名称。如果要查询指定批处理作业的
                                                   实例列表，jobName就是批处理作业名
                                                   称；如果要查询实时作业下某个节点关联
                                                   的子作业，jobName格式为[实时作业名
                                                   称]_[节点名称]。

               jobId           否      Long         作业id。

               jobInstanceNa   是      String       作业实例运行时日志记录的实例名称，非
               me                                  作业定义的名称。

<!-- PDF page 508 -->

参数名               是否        参数类型           说明
                                    必选

                  status            是         String         状态：
                                                             ● waiting：等待运行
                                                             ● running：运行中
                                                             ● success： 运行成功
                                                             ● fail：运行失败
                                                             ● running-exception ：运行异常
                                                             ● pause ：暂停
                                                             ● manual-stop ：取消

                  planTime          是         Long           作业实例计划执行时间

                  startTime         是         Long           作业实例实际执行开始时间

                  endTime           否         Long           作业实例实际执行结束时间

                  executeTime       否         Long           执行耗时，单位：毫秒

                  instanceId        是         Long           作业实例ID，用于查询作业实例详情。

                  submitTime        是         Long           作业提交运行时间

                  instanceType      是         int            作业调度方式：
                                                             ● 0：正常调度
                                                             ● 2：手工调度
                                                             ● 5：补数据
                                                             ● 6：子作业调度
                                                             ● 7：单次调度

                  forceSuccess      否         boolean        作业实例状态筛选为强制成功
                                                             默认值：false

                  ignoreSuccess     否         boolean        作业实例状态筛选为忽略失败
                                                             默认值：false

                  version           否         int            作业实例版本。

                  errorMessage      否         String         作业实例失败的错误信息。

## 请求示例
              查询批处理作业job_batch的实例列表
              GET /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/instances/detail?jobName=job_batch

## 响应示例
              成功响应
              {
                  "total": 2,

<!-- PDF page 509 -->

"instances": [{
                     "endTime": 1551671598000,
                     "executeTime": 0.3,
                     "forceSuccess": false,
                     "ignoreSuccess": false,
                     "instanceId": 34765,
                     "instanceType": 2,
                     "jobId": 608627,
                     "jobName": "job_batch",
                     "jobInstanceName": "job_batch",
                     "planTime": 1551671580000,
                     "startTime": 1551671580000,
                     "status": "success",
                     "submitTime": 1550910278706,
                     "version": 1
                  },
                  {
                     "endTime": 1551671538000,
                     "executeTime": 0.3,
                     "forceSuccess": false,
                     "ignoreSuccess": false,
                     "instanceId": 34764,
                     "instanceType": 5,
                     "jobId": 608627,
                     "jobName": "job_batch",
                     "jobInstanceName": "job_batch",
                     "planTime": 1551671520000,
                     "startTime": 1551671521000,
                     "status": "success",
                     "submitTime": 1550910278706,
                     "version": 1
                  }]
              }
