---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "作业开发API"
operation_id: "UpdateJob"
method: "PUT"
path: "/v1/{project_id}/jobs/{job_name}"
risk_level: "write"
deprecated: false
source_pages: [429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.3.2 修改作业 - UpdateJob

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 429 -->

## 功能介绍
              此接口可以对一个作业进行编辑。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●     URI格式
                    PUT /v1/{project_id}/jobs/{job_name}

<!-- PDF page 430 -->

●   参数说明

**表 5-83 URI 参数说明**

                   参数名          是否     参数类型       说明
                                必选

                   project_id   是      String     项目编号，获取方法请参见项目ID和账
                                                  号ID。

                   job_name     是      String     作业名称。

## 请求参数

**表 5-84 请求 Header 参数**

               参数名         是否必选      参数类型         说明

               workspac    否         String       工作空间id。获取方法请参见实例ID和
               e                                  工作空间ID。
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

**表 5-85 请求消息体参数说明**

               参数名              是否   参数类型        说明
                                必选

               name             是    String      作业名称，只能包含六种字符：英文字
                                                 母、数字、中文、中划线、下划线和点
                                                 号，且长度小于等于128个字符。作业名称
                                                 不能重复。

               nodes            是    List<Node   节点定义，参考表5-86。
                                     >

               schedule         是    Schedule    调度配置，参考表5-87。
                                     数据结构

               params           否    List<Para   作业参数定义，参考表5-88。
                                     m>

<!-- PDF page 431 -->

参数名              是否   参数类型         说明
                                必选

               directory        否    String       作业在目录树上的路径。创建作业时如果
                                                  路径目录不存在，会自动创建目录，
                                                  如/dir/a/，默认在根目录/。

               cleanOverdueD    否    Int          设置作业的最大超时时间。
               ays

               cleanWaitingJo   否    String       清除等待的作业。
               b

               emptyRunningJ    否    String       取值为0和1,1表示空跑,0表示:取消空跑,不
               ob                                 设置该参数时,默认为0。

               processType      是    String       作业类型:
                                                  ● REAL_TIME：实时处理
                                                  ● BATCH：批处理

               id               否    Long         作业Id。获取方法请参见查询作业详情 -
                                                  ShowJob。返回的id即为作业id。

               lastUpdateUser   否    String       作业最后修改人。

               logPath          否    String       作业运行日志存放的OBS路径。

               basicConfig      否    BasicConfi   作业的基本信息，参考表5-111。
                                     g数据结构

               targetStatus     否    String       在开启审批开关后，需要填写该字段。表
                                                  示创建作业的目标状态，有三种状态：
                                                  SAVED、SUBMITTED和PRODUCTION，
                                                  分别表示作业创建后是保存态，提交态，
                                                  生产态。
                                                  ● 保存态表示作业仅保存，无法调度运
                                                    行，需要提交并审核通过后才能运行。
                                                  ● 提交态表示作业保存后会自动提交，需
                                                    要审核通过才能运行。
                                                  ● 生产态表示作业跳过审批环节，创建后
                                                    可以直接运行。注意：只有工作空间的
                                                    管理员用户才能创建生产态的作业。
                                                    审批开关的配置请参见审批中心。

               approvers        否    List<JobA    在开启审批开关后，需要填写该字段，表
                                     pprover>     示作业审批人，参考表5-115。
                                                  审批开关的配置请参见审批中心。

              用户指南

<!-- PDF page 432 -->

**表 5-86 Node 数据结构说明**
               参数名           是否    参数类型          说明
                             必选

               name          是     String        节点名称，只能包含六种字符：英文字
                                                 母、数字、中文、中划线、下划线和点
                                                 号，且长度小于等于128个字符。同一个作
                                                 业中节点名称不能重复。

               type          是     String        节点类型：
                                                 ● HiveSQL： 执行Hive SQL脚本
                                                 ● SparkSQL： 执行Spark SQL脚本
                                                 ● DWSSQL：执行DWS SQL脚本
                                                 ● DLISQL：执行DLI SQL脚本
                                                 ● Shell ：执行Shell SQL脚本
                                                 ● CDMJob：执行CDM作业
                                                 ● DISTransferTask：创建DIS转储任务
                                                 ● CloudTableManager：CloudTable表管
                                                   理，创建和删除表。
                                                 ● OBSManager：OBS路径管理，包括创
                                                   建和删除路径。
                                                 ● RestClient：REST API请求
                                                 ● SMN：发送短信或邮件
                                                 ● MRSSpark：执行MRS服务的Spark作业
                                                 ● MapReduce：执行MRS服务的
                                                   MapReduce作业
                                                 ● MRSFlinkJob: 执行MRS服务的FlinkJob
                                                   作业。
                                                 ● MRSHetuEngine: 执行MRS服务的
                                                   HetuEngine作业。
                                                 ● DLISpark：执行DLF服务的Spark作业
                                                 ● RDSSQL：传递SQL语句到RDS中执行。
                                                 ● ModelArts Train：执行ModelArts服务
                                                   的workflow作业。

               location      是     Location数     节点在作业画布上的位置，参考表5-89。
                                   据结构

               preNodeName   否     List<String   本节点依赖的前面的节点名称列表。
                                   >

               conditions    否     List<Condi    节点执行条件，如果配置此参数，本节点
                                   tion>         是否执行由condition的字段expression所
                                                 保存的EL表达式计算结果决定,参考表
                                                 5-90。

<!-- PDF page 433 -->

参数名               是否   参数类型         说明
                                 必选

               properties        是    List<Prope   节点属性，参考表5-96。
                                      rty>         每种节点类型有自己的定义，如下：
                                                   ● Hive SQL：参考表5-97。
                                                   ● Spark SQL：参考表5-98。
                                                   ● DWS SQL ： 参考表5-99。
                                                   ● DLI SQL ： 参考表5-100。
                                                   ● Shell ：参考表5-101。
                                                   ● CDM Job： 参考表5-102。
                                                   ● DIS TransferTask ：参考表5-103。
                                                   ● CloudTableManager ：参考表5-104。
                                                   ● OBSManager - 参考表5-105。
                                                   ● RESTAPI ：参考表5-106。
                                                   ● SMN ：参考表5-107。
                                                   ● MRS Spark： 参考表5-108。
                                                   ● MapReduce：参考表5-109。
                                                   ● DLI Spark ：参考表5-110。
                                                   ● MRS Flink: 参考表5-112。
                                                   ● MRS HetuEngine: 参考表5-113。
                                                   ● ModelArts Train：参考表5-114。

               pollingInterval   否    Int          轮询节点执行结果时间间隔。
                                                   单位 : 秒，取值范围[1, 60]
                                                   默认值: 10

               execTimeOutR      否    String       节点是否超时重试，默认值为"false"。
               etry

               maxExecutionT     否    Int          节点最大执行时间，如果节点在最大执行
               ime                                 时间内还未执行完成，会把节点置为失败
                                                   状态。
                                                   单位 : 分钟，取值范围[5, 1440]
                                                   默认值 : 60

               retryTimes        否    Int          节点失败重试次数。取值范围[1, 100]。
                                                   默认值 : 1

               retryInterval     否    Int          失败重试时间间隔。取值范围[5, 600]
                                                   单位 : 秒
                                                   默认值 : 120

<!-- PDF page 434 -->

参数名            是否   参数类型      说明
                              必选

               failPolicy     否    String    节点失败策略：
                                             ● FAIL：终止当前作业执行计划
                                             ● IGNORE：继续执行下一个节点
                                             ● SUSPEND：挂起当前作业执行计划
                                             ● FAIL_CHILD： 终止后续节点执行计划
                                               默认值是FAIL。

               eventTrigger   否    Event数据   实时作业节点事件触发配置，参考表
                                   结构        5-93。

               cronTrigger    否    Cron数据    实时作业节点Cron触发配置，参考表
                                   结构        5-91。

**表 5-87 Schedule 数据结构说明**
               参数名            是否   参数类型      说明
                              必选

               type           是    String    调度类型。
                                             ● EXECUTE_ONCE ：作业立即运行，只
                                               运行一次。
                                             ● CRON：作业按指定频率周期执行。
                                             ● EVENT ： 根据事件触发执行。

               cron           否    数据结构      当type为CRON时，配置调度频率、启动时
                                             间等信息，参考表5-92。

               event          否    数据结构      当type为EVENT时，配置事件源等信息，
                                             参考表5-93。

**表 5-88 Param 数据结构说明**
               参数名            是否   参数类型      说明
                              必选

               name           是    String    参数名称，只能包含英文字母、数字、中
                                             划线和下划线。不能超过64个字符。

               value          是    String    参数值，不能超过1024个字符。

               type           否    String    参数类型
                                             ● variable：变量
                                             ● constants：常量
                                               默认值 : variable

<!-- PDF page 435 -->

**表 5-89 Location 数据结构说明**
               参数名           是否必   参数类型     说明
                             选

               x             是     Int      节点在作业画布上的横轴位置。

               y             是     Int      节点在作业画布上的纵轴位置。

**表 5-90 condition 数据结构说明**
               参数名           是否必   参数类型     说明
                             选

               preNodeName   是     String   本节点依赖的前一个节点名称。

               expression    是     String   EL表达式，如果EL表达式的计算结果为
                                            true，则触发执行本节点。

**表 5-91 CronTrigger 数据结构说明**
               参数名           是否必   参数类型     说明
                             选

               startTime     是     String   调度开始时间，采用ISO 8601时间表示方
                                            法，格式为yyyy-MM-dd'T'HH:mm:ssZ，
                                            例如2018-10-22T23:59:59+08表示的时间
                                            为2018年10月22日23时59分59秒，在正8
                                            区，即北京时区。

               endTime       否     String   调度结束时间，采用ISO 8601时间表示方
                                            法，格式为yyyy-MM-dd'T'HH:mm:ssZ，
                                            例如2018-10-22T23:59:59+08表示的时间
                                            为2018年10月22日23时59分59秒，在正8
                                            区，即北京时区。如果结束时间不配置，
                                            作业会按照调度周期一直执行下去。

               expression    是     String   Cron表达式，格式为"<秒> <分> <时> <天
                                            > <月> <星期>"，每个字段允许的输入值
                                            参考表5-94。

<!-- PDF page 436 -->

参数名              是否必   参数类型       说明
                                选

               expressionTime   否     String     Cron表达式对应的时区信息，例如GMT
               Zone                              +8。调度系统会将表达式时间从该时区转
                                                 换为服务端系统时区后执行，转换偏移量
                                                 = 设置时区（小时） - 系统时区（小
                                                 时）。
                                                 例如：expressionTimeZone=GMT+2，服
                                                 务端时区为 GMT+8，则偏移量为 -6，
                                                 expression = 0 0 8 * * ? 将在服务端时间
                                                 02:00 执行。
                                                 默认值：使用DataArts Studio服务端所在
                                                 的时区。

               period           是     String     用于描述运行的间隔时间，格式为时间+时
                                                 间单位。
                                                 例如："1 hours","1 days","1 weeks","1
                                                 months"
                                                 需要与expression中的表达式对应。

               dependPrePeri    否     Boolean    是否依赖本作业上一个运行周期任务的执
               od                                行结果。
                                                 默认值 : false

               dependJobs       否     DependJo   依赖其它作业配置，参考表5-95。
                                      bs数据结
                                      构

               concurrent       否     Integer    支持并发执行数量。

**表 5-92 Cron 数据结构说明**
               参数名              是否必   参数类型       说明
                                选

               startTime        是     String     调度开始时间，采用ISO 8601时间表示方
                                                 法，格式为yyyy-MM-dd'T'HH:mm:ssZ，
                                                 例如2018-10-22T23:59:59+08表示的时间
                                                 为2018年10月22日23时59分59秒，在正8
                                                 区，即北京时区。

               endTime          否     String     调度结束时间，采用ISO 8601时间表示方
                                                 法，格式为yyyy-MM-dd'T'HH:mm:ssZ，
                                                 例如2018-10-22T23:59:59+08表示的时间
                                                 为2018年10月22日23时59分59秒，在正8
                                                 区，即北京时区。如果结束时间不配置，
                                                 作业会按照调度周期一直执行下去。

<!-- PDF page 437 -->

参数名              是否必   参数类型       说明
                                选

               expression       是     String     Cron表达式，格式为"<秒> <分> <时> <天
                                                 > <月> <星期>"，每个字段允许的输入值
                                                 参考表5-94。

               expressionTime   否     String     Cron表达式对应的时区信息，例如GMT
               Zone                              +8。调度系统会将表达式时间从该时区转
                                                 换为服务端系统时区后执行，转换偏移量
                                                 = 设置时区（小时） - 系统时区（小
                                                 时）。
                                                 例如：expressionTimeZone=GMT+2，服
                                                 务端时区为 GMT+8，则偏移量为 -6，
                                                 expression = 0 0 8 * * ? 将在服务端时间
                                                 02:00 执行。
                                                 默认值：使用DataArts Studio服务端所在
                                                 的时区。

               dependPrePeri    否     Boolean    是否依赖本作业上一个运行周期任务的执
               od                                行结果。
                                                 默认值：false

               dependJobs       否     DependJo   依赖其它作业配置，参考表5-95
                                      bs数据结
                                      构

**表 5-93 Event 数据结构说明**
               参数名              是否    参数类型       说明
                                必选

               eventType        是     String     选择对应的连接名称与topic，当有新的
                                                 kafka消息时将会触发作业运行一次。
                                                 配置为：KAFKA
                                                 事件类型，当前只支持监听DIS通道的新上
                                                 报数据事件，每上报一条数据，触发作业
                                                 运行一次。
                                                 配置为：DIS
                                                 选择要监听的OBS路径，如果该路径下有
                                                 新增文件，则触发调度；新增的文件的路
                                                 径名，可以通过变量
                                                 Job.trigger.obsNewFiles引用。前提条件：
                                                 该OBS路径已经配置DIS消息通知。
                                                 配置为：OBS

<!-- PDF page 438 -->

参数名          是否     参数类型            说明
                            必选

               channel      是      String          DIS通道名称。
                                                   通过DIS管理控制台获取通道名称：
                                                   1. 登录管理控制台。
                                                   2. 单击“数据接入服务”，左侧列表选择
                                                      “通道管理”。
                                                   3. 通道管理页面中列出了用户拥有的通
                                                      道。

               failPolicy   否      String          执行失败处理策略：
                                                   ● SUSPEND ：挂起
                                                   ● IGNORE：忽略失败，读取下一事件。
                                                   默认值：SUSPEND

               concurrent   否      int             调度并发数。
                                                   取值范围：1~128
                                                   默认值：1

               readPolicy   否      String          读取策略：
                                                   ● LAST ：从上次位置读取
                                                   ● NEW- 从最新位置读取
                                                   默认：LAST

**表 5-94 Cron 表达式字段取值**
               字段           取值范围            允许的特殊字         说明
                                            符

               秒            0-59            ,-*/           当前版本只允许输入0。

               分            0-59            ,-*/           -

               时            0-23            ,-*/           -

               天            1-31            ,-*?/LWC       -

               月            1-12            ,-*/           当前版本只允许输入*。

               星期           1-7             ,-*?/LC#       从星期日开始算起。

<!-- PDF page 439 -->

**表 5-95 DependJobs 数据结构说明**
               参数名              是否    参数类型          说明
                                必选

               jobs             是     List<String   依赖的作业名称列表，必须依赖已存在的
                                      >             作业。

               dependPeriod     否     String        依赖周期:
                                                    ● SAME_PERIOD :依赖被依赖作业的同周
                                                      期任务的执行结果。
                                                    ● PRE_PERIOD :依赖被依赖作业的前一周
                                                      期任务的执行结果。
                                                    默认值 : SAME_PERIOD

               dependFailPoli   否     String        依赖作业任务执行失败处理策略:
               cy                                   ● FAIL：停止作业，设置作业为失败状
                                                      态。
                                                    ● IGNORE：继续执行作业
                                                    ● SUSPEND ： 挂起作业
                                                    默认值 : FAIL

**表 5-96 Property 属性说明**
               参数名              是否必   参数类型          说明
                                选

               name             是     String        属性名称。

               value            是     String        属性值。

**表 5-97 Hive SQL 节点属性说明**
               参数名              是否必   参数类型          说明
                                选

               scriptName       是     String        脚本名称。

               database         否     String        数据库名称。
                                                    MRS Hive中的数据库，默认default。

               connectionNa     否     String        连接名称。
               me

               scriptArgs       否     String        脚本参数，key、value形式，多个参数间
                                                    用\n分隔，例如：
                                                    key1=value1\nkey2=value2。

<!-- PDF page 440 -->

**表 5-98 Spark SQL 节点属性说明**
               参数名            是否   参数类型     说明
                              必选

               scriptName     是    String   脚本名称。

               database       否    String   数据库名称。
                                            MRS Spark SQL中的数据库，默认
                                            default。

               connectionNa   否    String   连接名称。
               me

               scriptArgs     否    String   脚本参数，key、value形式，多个参数间
                                            用\n分隔，例如：
                                            key1=value1\nkey2=value2。

**表 5-99 DWS SQL 节点属性说明**
               参数名            是否   参数类型     说明
                              必选

               scriptName     是    String   脚本名称

               database       否    String   数据库名称
                                            DWS服务中的数据库，默认postgres。

               connectionNa   否    String   连接名称
               me

               scriptArgs     否    String   脚本参数，key、value形式，多个参数间用
                                            \n分隔，例如key1=value1\nkey2=value2

**表 5-100 DLI SQL 节点属性说明**
               参数名            是否   参数类型     说明
                              必选

               scriptName     是    String   脚本名称

               database       否    String   数据库名称
                                            DLI服务中数据库。

               connectionNa   否    String   连接名称
               me

               scriptArgs     否    String   脚本参数，key、value形式，多个参数间用
                                            \n分隔，例如key1=value1\nkey2=value2

<!-- PDF page 441 -->

**表 5-101 Shell 节点属性说明**
               参数名               是否   参数类型     说明
                                 必选

               scriptName        是    String   脚本名称

               connectionNa      是    String   连接名称
               me

               arguments         否    String   Shell脚本参数

**表 5-102 CDM Job 节点属性说明**
               参数名               是否   参数类型     说明
                                 必选

               clusterName       是    String   集群名称。
                                               通过DataArts Studio管理控制台 > 数据集
                                               成，在批量数据迁移集群列表可以获取到
                                               集群名称。

               jobName           是    String   作业名称。
                                               通过DataArts Studio管理控制台 > 数据集
                                               成，在批量数据迁移集群列表单击对应的
                                               集群管理，进入后在作业管理中获取作业
                                               名称。

**表 5-103 DISTransferTask 节点属性说明**
               参数名               是否   参数类型     说明
                                 必选

               streamName        是    String   DIS通道名称。
                                               通过DIS管理控制台获取通道名称：
                                               1. 登录管理控制台。
                                               2. 单击“数据接入服务”，左侧列表选择
                                                  “通道管理”。
                                               3. 通道管理中列出了用户拥有的通道。

               destinationTyp    是    String   转储目标：
               e                               ● CloudTable
                                               ● OBS

               duplicatePolicy   是    String   转储任务重名处理策略：
                                               ● OVERWRITE：覆盖
                                               ● IGNORE：忽略

<!-- PDF page 442 -->

参数名             是否   参数类型     说明
                               必选

               configuration   是    数据结构     转储配置，参考添加转储任务的
                                             obs_destination_descriptor参数说明和
                                             cloudtable_destination_descriptor参数说
                                             明。

**表 5-104 CloudTableManager 节点属性说明**
               参数名             是否   参数类型     说明
                               必选

               namespace       否    String   命名空间。
                                             默认值：default

               action          是    String   动作类型：
                                             ● CREATE_TABLE：创建表
                                             ● DELETE_TABLE：删除表

               table           否    String   表名。

               columnFamily    否    String   列族。

**表 5-105 OBSManager 节点属性说明**
               参数名             是否   参数类型     说明
                               必选

               action          是    String   动作类型：
                                             ● CREATE_PATH：创建OBS路径
                                             ● DELETE_PATH：删除OBS路径

               path            是    String   OBS路径

**表 5-106 RESTAPI 节点属性说明**
               参数名             是否   参数类型     说明
                               必选

               url             是    String   URL地址。
                                             云服务提供的URL地址。

<!-- PDF page 443 -->

参数名           是否   参数类型     说明
                             必选

               method        是    String   HTTP方法：
                                           ● GET
                                           ● POST
                                           ● PUT
                                           ● DELETE

               headers       否    String   HTTP消息头，每个消息头的格式为<消息
                                           头名称>=<值>，多个消息头之间使用换行
                                           符分割。

               body          否    String   消息体。

**表 5-107 SMN 节点属性说明**
               参数名           是否   参数类型     说明
                             必选

               topic         是    String   SMN主题URN。
                                           通过SMN管理控制台获取SMN主题URN：
                                           1. 登录管理控制台。
                                           2. 单击“消息通知服务”，左侧列表选择
                                              “主题管理 > 主题”。
                                           在主题列表中可以获取到SMN主题URN。

               subject       是    String   消息标题，给邮箱订阅者发送邮件时作为邮
                                           件主题。

               messageType   是    String   消息类型：
                                           ● NORMAL
                                           ● STRUCTURE
                                           ● TEMPLATE

               message       是    String   发送的消息。

<!-- PDF page 444 -->

**表 5-108 MRS Spark 节点属性说明**
               参数名            是否必   参数类型     说明
                              选

               clusterName    是     String   MRS集群名称。
                                             通过MRS管理控制台获取集群名称：
                                             1. 登录管理控制台。
                                             2. 单击“MapReduce服务”，左侧列表单
                                                击“集群列表 > 现有集群”。
                                             在现有列表中可以获取到集群名称。

               jobName        是     String   MRS作业名称。
                                             用户自定义。

               resourcePath   是     String   自定义Spark Jar包OBS资源路径。

               parameters     是     String   Spark Jar包自定义参数。
                                             对于开发的自定义Jar包，可以在此处对参
                                             数进行输入替换。

               input          否     String   输入路径。
                                             MRS Spark作业输入数据路径，可以为
                                             HDFS或者是OBS路径。

               output         否     String   输出路径。
                                             MRS Spark作业输出数据路径，可以为
                                             HDFS或者是OBS路径。

               programParam   否     String   运行程序参数。
               eter                          允许多个key:value，多个参数要用竖线隔
                                             开。

**表 5-109 MapReduce 节点属性说明**
               参数名            是否    参数类型     说明
                              必选

               clusterName    是     String   MRS集群名称
                                             通过MRS管理控制台获取集群名称：
                                             1. 登录管理控制台。
                                             2. 单击“MapReduce服务”，左侧列表单
                                                击“集群列表 > 现有集群”。
                                             在现有列表中可以获取到集群名称。

               jobName        是     String   MRS作业名称
                                             用户自定义。

               resourcePath   是     String   资源路径

<!-- PDF page 445 -->

参数名            是否   参数类型     说明
                              必选

               parameters     是    String   MapReduce作业参数

               input          是    String   输入路径
                                            MapReduce作业输入数据路径，可以为
                                            HDFS或者是OBS路径。

               output         是    String   输出路径
                                            MapReduce作业输出数据路径，可以为
                                            HDFS或者是OBS路径。

**表 5-110 DLI Spark 节点属性说明**
               参数名            是否   参数类型     说明
                              必选

               clusterName    是    String   DLI队列名称
                                            通过DLI管理控制台获取队列名称：
                                            1. 登录管理控制台。
                                            2. 单击“数据湖探索服务”，单击“队列
                                               管理”。
                                            在队列管理列表中可以获取到队列名称。

               jobName        是    String   DLI作业名称
                                            通过DLI管理控制台获取作业名称：
                                            1. 登录管理控制台。
                                            2. 单击“数据湖探索服务”，单击Spark
                                               作业。
                                            3. 选择“作业管理”。
                                            在作业管理列表中可以获取到作业名称。

               resourceType   否    String   DLI作业运行资源类型，可选
                                            1. OBS路径： OBS
                                            2. DLI程序包： DLIResources

               jobClass       否    String   主类名称。当应用程序类型为“.jar”时，
                                            主类名称不能为空。

               resourcePath   是    String   JAR包资源路径

               jarArgs        否    String   主类入口参数

               sparkConfig    否    String   Spark作业运行参数

<!-- PDF page 446 -->

**表 5-111 BasicConfig 作业基本信息说明**
               参数名              是否      参数类型        说明
                                必选

               owner            否       String      作业责任人，长度不能超过128个字符。

               priority         否       int         作业优先级，取值范围[0, 2]，默认值是
                                                    0。0代表高优先级，1代表中优先级，2代
                                                    表低优先级。

               executeUser      否       String      作业执行用户，必须是已存在的用户名。

               instanceTimeo    否       int         实例超时时间，单位是分钟，取值范围 [5,
               ut                                   1440]，默认值是60

               customFields     否       Map<Strin   用户自定义字段，长度不能超过2048个字
                                        g,String>   符。

**表 5-112 MRS Flink 节点属性说明**
               参数名                  是否必选             参数类型      说明

               clusterName          是                String    MRS集群名称
                                                               通过MRS管理控制
                                                               台获取集群名称：
                                                               1. 登录管理控制
                                                                  台。
                                                               2. 单击
                                                                  “MapReduce
                                                                  服务”，左侧列
                                                                  表单击“集群列
                                                                  表 > 现有集
                                                                  群”。
                                                               在现有列表中可以
                                                               获取到集群名称。

               jobName              是                String    MRS作业名称
                                                               用户自定义。

               flinkJobType         是                String    客户选择是Flink
                                                               SQL作业或Flink
                                                               JAR作业。

               flinkJobProcessTyp   是                String    客户选择批处理模
               e                                               式或流处理模式。

               scriptName           否                String    客户选择Flink SQL
                                                               关联的SQL脚本。

               resourcePath         否                String    自定义Flink Jar包
                                                               OBS资源路径

<!-- PDF page 447 -->

参数名                 是否必选       参数类型      说明

               input               否          String    输入路径
                                                        MRS Flink作业输
                                                        入数据路径，可以
                                                        为HDFS或者是
                                                        OBS路径。

               output              否          String    输出路径
                                                        MRS Flink作业输
                                                        出数据路径，可以
                                                        为HDFS或者是
                                                        OBS路径。

               programParamete     否          String    运行程序参数
               r                                        允许多个
                                                        key:value，多个参
                                                        数要用竖线隔开。

**表 5-113 MRS HetuEngine 节点属性说明**
               参数名                 是否必选       参数类型      说明

               clusterName         是          String    MRS集群名称
                                                        通过MRS管理控制
                                                        台获取集群名称：
                                                        1. 登录管理控制
                                                           台。
                                                        2. 单击
                                                           “MapReduce
                                                           服务”，左侧列
                                                           表单击“集群列
                                                           表 > 现有集
                                                           群”。
                                                        在现有列表中可以
                                                        获取到集群名称。

               jobName             是          String    MRS作业名称
                                                        用户自定义。

               statementOrScript   是          String    选择使用SQL语句
                                                        和关联SQL脚本。

               scriptName          否          String    选择关联的SQL脚
                                                        本。

               statement           否          String    自定义的SQL内
                                                        容。

<!-- PDF page 448 -->

参数名                 是否必选        参数类型     说明

               Data Warehouse      是           String   指定HetuEngine服
                                                        务所需数据连接。

               Schema              是           String   使用HetuEngine服
                                                        务所要访问的数据
                                                        源schema名称。

               Database            是           String   使用HetuEngine服
                                                        务所要访问的数据
                                                        源database名称。

               Queue               否           String   使用HetuEngine服
                                                        务所需资源队列名
                                                        称。

**表 5-114 ModelArts Train 节点属性说明**
               参数名                 是否必选        参数类型     说明

               clusterName         是           String   MRS集群名称。
                                                        通过MRS管理控制
                                                        台获取集群名称：
                                                        1. 登录管理控制
                                                           台。
                                                        2. 单击
                                                           “MapReduce
                                                           服务”，在左侧
                                                           列表单击“MRS
                                                           集群 > 现有集
                                                           群”。
                                                        在现有列表中可以
                                                        获取到集群名称。

               jobName             是           String   MRS作业名称。
                                                        用户可自定义。

               statementOrScript   是           String   选择使用SQL语句
                                                        和关联SQL脚本。

               scriptName          否           String   选择关联的SQL脚
                                                        本。

**表 5-115 审批人属性说明**
               参数名                 是否必选        参数类型     说明

               approverName        是           String   审批人名称。

<!-- PDF page 449 -->

## 请求示例
              修改作业名称为myJob的作业属性，作业id为608627，作业最后修改人为test_user，
              作业类型为BATCH，作业调度配置为CRON，作业在目录树上的路径为/myDir，作业
              运行日志存放的OBS路径为obs://dlf-test-log。
              PUT /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/myJob
              {
                "basicConfig": {
                   "customFields": {},
                   "executeUser": "",
                   "instanceTimeout": 0,
                   "owner": "test_user",
                   "priority": 0
                },
                "directory": "/myDir",
                "id": 608627,
                "lastUpdateUser": "test_user",
                "logPath": "obs://dlf-test-log",
                "name": "myJob",
                "nodes": [
                   {
                      "failPolicy": "FAIL_CHILD",
                      "location": {
                         "x": "-45.5",
                         "y": "-134.5"
                      },
                      "maxExecutionTime": 360,
                      "name": "MRS_Hive_SQL",
                      "pollingInterval": 20,
                      "preNodeName": [],
                      "properties": [
                         {
                            "name": "scriptName",
                            "value": "test_hive_sql"
                         },
                         {
                            "name": "connectionName",
                            "value": "mrs_hive_test"
                         },
                         {
                            "name": "database",
                            "value": "default"
                         },
                         {
                            "name": "scriptArgs",
                            "value": "test_var=111"
                         }
                      ],
                      "retryInterval": 120,
                      "retryTimes": 0,
                      "type": "HiveSQL"
                   }
                ],
                "processType": "BATCH",
                "schedule": {
                   "type": "CRON"
                }
              }

              开启审批开关的情况下，修改作业myJob的属性。
              PUT /v1/b384b9e9ab9b4ee8994c8633aabc9505/jobs/myJob
              {
                "basicConfig": {
                   "customFields": {},
                   "executeUser": "",
                   "instanceTimeout": 0,
                   "owner": "test_user",
                   "priority": 0

<!-- PDF page 450 -->

},
                      "directory": "/myDir",
                      "id": 608627,
                      "lastUpdateUser": "test_user",
                      "logPath": "obs://dlf-test-log",
                      "name": "myJob",
                      "nodes": [
                         {
                            "failPolicy": "FAIL_CHILD",
                            "location": {
                               "x": "-45.5",
                               "y": "-134.5"
                            },
                            "maxExecutionTime": 360,
                            "name": "MRS_Hive_SQL",
                            "pollingInterval": 20,
                            "preNodeName": [],
                            "properties": [
                               {
                                  "name": "scriptName",
                                  "value": "test_hive_sql"
                               },
                               {
                                  "name": "connectionName",
                                  "value": "mrs_hive_test"
                               },
                               {
                                  "name": "database",
                                  "value": "default"
                               },
                               {
                                  "name": "scriptArgs",
                                  "value": "test_var=111"
                               }
                            ],
                            "retryInterval": 120,
                            "retryTimes": 0,
                            "type": "HiveSQL"
                         }
                      ],
                      "processType": "BATCH",
                      "schedule": {
                         "type": "CRON"
                      },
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
                        HTTP状态码 204
              ●         失败响应
                        HTTP状态码 400
                        {
                            "error_code":"DLF.30100",
                            "error_msg":"The job does not exists."
                        }
