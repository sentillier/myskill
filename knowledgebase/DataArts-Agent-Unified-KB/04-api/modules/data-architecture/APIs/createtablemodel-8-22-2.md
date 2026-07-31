---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "关系建模接口"
operation_id: "CreateTableModel"
method: "POST"
path: "/v2/{project_id}/design/table-model"
risk_level: "write"
deprecated: false
source_pages: [2507, 2508, 2509, 2510, 2511, 2512, 2513, 2514, 2515, 2516, 2517, 2518, 2519, 2520, 2521, 2522, 2523, 2524, 2525, 2526, 2527, 2528, 2529, 2530, 2531, 2532, 2533, 2534, 2535, 2536, 2537, 2538, 2539, 2540, 2541, 2542, 2543, 2544, 2545, 2546, 2547, 2548, 2549, 2550, 2551, 2552, 2553, 2554, 2555, 2556, 2557]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.22.2 创建表模型 - CreateTableModel

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2507 -->

## 功能介绍
              在关系建模中创建一个表模型，包括逻辑实体和物理表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/table-model

<!-- PDF page 2508 -->

**表 8-1391 路径参数**

               参数               是否必选       参数类型         描述

               project_id       是          String       项目ID，获取方法请参见项目ID
                                                        和账号ID。

## 请求参数

**表 8-1392 请求 Header 参数**

               参数               是否必选       参数类型         描述

               X-Auth-Token     是          String       IAM Token，通过调用IAM服务
                                                        获取用户Token接口获取（响应
                                                        消息头中X-Subject-Token的
                                                        值）
                                                        使用Token认证时必选。

               workspace        是          String       工作空间ID，获取方法请参见实
                                                        例ID和工作空间ID。

               X-Project-Id     否          String       项目ID，获取方法请参见项目ID
                                                        和账号ID。
                                                        多project场景采用AK/SK认证的
                                                        接口请求，则该字段必选。

               Content-Type     否          String       默认值：application/
                                                        json;charset=UTF-8
                                                        可选，有Body体的情况下必
                                                        选，没有Body体则无需填写和
                                                        校验。

**表 8-1393 请求 Body 参数**

               参数               是否必选       参数类型         描述

               id               否          String       编码，ID字符串。

               model_id         是          String       所属关系建模的模型ID，ID字符
                                                        串。

               parent_table_i   否          String       父表ID，ID字符串。
               d

               related_logic_   否          String       关联逻辑实体的ID，ID字符串。
               table_id

               model            否          WorkspaceV   模型信息。
                                           O object

<!-- PDF page 2509 -->

参数               是否必选       参数类型         描述

               data_format      否          String       数据格式。

               obs_bucket       否          String       obs桶。

               obs_location     否          String       外表路径

               configs          否          String       其他配置。

               owner            否          String       负责人。

               tb_name          是          String       表名。

               dw_id            否          String       数据连接ID。

               db_name          否          String       数据库名。

               queue_name       否          String       dli数据连接执行sql所需的队
                                                        列，数据连接类型为DLI时必
                                                        须。

               schema           否          String       DWS类型需要。

               extend_info      否          String       扩展信息。

               logic_tb_nam     是          String       逻辑实体名。
               e

               description      是          String       描述。

               status           否          String       实体的发布状态，只读，创建和
                                                        更新时无需填写。
                                                        枚举值：
                                                        ● DRAFT: 草稿
                                                        ● PUBLISH_DEVELOPING: 发
                                                          布待审核
                                                        ● PUBLISHED: 已发布
                                                        ● OFFLINE_DEVELOPING: 下
                                                          线待审核
                                                        ● OFFLINE: 已下线
                                                        ● REJECT: 已驳回

               logic_tb_id      否          String       逻辑实体的ID，ID字符串。

               biz_catalog_id   否          String       归属的业务分类的id，ID字符
                                                        串。

               catalog_path     否          String       归属的业务分类的路径
                                                        {"l1Id":"","l2Id":"","l3Id":""}。

               approval_info    否          ApprovalVO   审批信息,只读参数。业务对象
                                           object       最近一次的审批信息，包括审批
                                                        的业务详情、审核人信息、审核
                                                        时间等。

<!-- PDF page 2510 -->

参数                是否必选       参数类型          描述

               attributes        是          Array of      表属性信息。
                                            TableModelA
                                            ttributeVO
                                            objects

               mappings          否          Array of      表映射信息。
                                            TableMappin
                                            gVO objects

               relations         否          Array of      关系。
                                            RelationVO
                                            objects

               dw_type           是          String        数据连接类型，对应表所在的数
                                                          仓类型，取值可以为DWS、
                                                          MRS_HIVE、POSTGRESQL、
                                                          MRS_SPARK、CLICKHOUSE、
                                                          MYSQL、ORACLE和DORIS等。

               dw_name           否          String        数据连接名称，只读，创建和更
                                                          新时无需填写。

               l2_id             否          String        主题域ID。

               partition_conf    否          String        分区表达式。

               dlf_task_id       否          String        DLF作业ID。

               use_recently_     否          Boolean       是否使用最新分区。
               partition

               reversed          否          Boolean       是否是逆向的。

               dirty_out_swit    否          Boolean       异常数据输出开关。
               ch

               dirty_out_dat     否          String        异常数据输出库。
               abase

               dirty_out_pref    否          String        异常表前缀。
               ix

               dirty_out_suffi   否          String        异常表后缀。
               x

               quality_owner     否          String        质量责任人。

               quality_id        否          String        质量ID，ID字符串。

<!-- PDF page 2511 -->

参数                是否必选       参数类型            描述

               distribute        否          String          DISTRIBUTE BY
                                                            [HASH(column)|
                                                            REPLICATION]。
                                                            枚举值：
                                                            ● HASH: 对指定的列进行
                                                              Hash，通过映射，把数据分
                                                              布到指定DN
                                                            ● REPLICATION: 表的每一行存
                                                              在所有数据节点（DN）中，
                                                              即每个数据节点都有完整的
                                                              表数据

               distribute_col    否          String          DISTRIBUTE BY HASH column.
               umn

               alias             否          String          别名。

               self_defined_fi   否          Array of        自定义项。
               elds                         SelfDefinedFi
                                            eldVO objects

               code              否          String          编码

**表 8-1394 WorkspaceVO**
               参数                是否必选       参数类型            描述

               id                否          String          编号，ID字符串。

               name              是          String          工作区名字。

               description       否          String          描述。

               is_physical       否          Boolean         是否为物理表。

               frequent          否          Boolean         是否为常用。

               top               否          Boolean         分层治理。

               level             否          String          数据治理分层。
                                                            枚举值：
                                                            ● SDI: 贴源数据层
                                                            ● DWI: 数据整合层
                                                            ● DWR: 数据报告层
                                                            ● DM: 数据集市层

<!-- PDF page 2512 -->

参数               是否必选       参数类型       描述

               dw_type          否          String     数据连接类型，对应表所在的数
                                                      仓类型，取值可以为DWS、
                                                      MRS_HIVE、POSTGRESQL、
                                                      MRS_SPARK、CLICKHOUSE、
                                                      MYSQL、ORACLE和DORIS等。

               create_by        否          String     创建人。

               update_by        否          String     更新人。

               type             是          String     工作区类型枚举。
                                                      枚举值：
                                                      ● THIRD_NF: 关系建模
                                                      ● DIMENSION: 维度建模

               biz_catalog_id   否          String     关联的业务分层的ID列表
               s                                      {"l1Ids":[],"l2Ids":[],"l3Ids":
                                                      []}。

               databases        否          Array of   数据库名称数组。
                                           strings

               table_model_     否          String     模型校验前缀，长度不超过
               prefix                                 100，数字字母下划线组成，字
                                                      母开头

**表 8-1395 ApprovalVO**
               参数               是否必选       参数类型       描述

               id               否          String     审批单ID，ID字符串。

               tenant_id        否          String     项目ID，获取方式参考接口路径
                                                      参数“project_id”。

               name_ch          否          String     业务中文名。

               name_en          否          String     业务英文名。

               biz_id           否          String     业务ID，ID字符串。

<!-- PDF page 2513 -->

参数         是否必选       参数类型     描述

               biz_type   否          String   业务实体类型。
                                              枚举值：
                                              ● AGGREGATION_LOGIC_TAB
                                                LE: 汇总表
                                              ● ATOMIC_INDEX: 原子指标
                                              ● ATOMIC_METRIC: 原子指标
                                                （新）
                                              ● BIZ_CATALOG: 流程架构目
                                                录
                                              ● BIZ_METRIC: 业务指标
                                              ● CODE_TABLE: 码表
                                              ● COMMON_CONDITION: 通
                                                用限定
                                              ● COMPOSITE_METRIC: 复合
                                                指标（新）
                                              ● COMPOUND_METRIC: 复合
                                                指标
                                              ● CONDITION_GROUP: 限定
                                                分组
                                              ● DEGENERATE_DIMENSION:
                                                退化维度
                                              ● DERIVATIVE_INDEX: 衍生指
                                                标
                                              ● DERIVED_METRIC: 衍生指标
                                                （新）
                                              ● DIMENSION: 维度
                                              ● DIMENSION_ATTRIBUTE:
                                                维度属性
                                              ● DIMENSION_HIERARCHIES:
                                                维度层级
                                              ● DIMENSION_LOGIC_TABLE:
                                                维度表
                                              ● DIMENSION_TABLE_ATTRIB
                                                UTE: 维度属性
                                              ● DIRECTORY: 目录
                                              ● FACT_ATTRIBUTE: 事实表属
                                                性
                                              ● FACT_DIMENSION: 事实表
                                                维度
                                              ● FACT_LOGIC_TABLE: 事实表
                                              ● FACT_MEASURE: 事实表度
                                                量

<!-- PDF page 2514 -->

参数             是否必选       参数类型      描述

                                                   ● FUNCTION: 函数
                                                   ● INFO_ARCH: 信息架构（批
                                                     量修改主题使用）
                                                   ● MODEL: 模型
                                                   ● QUALITY_RULE: 质量规则
                                                   ● SECRECY_LEVEL: 密级
                                                   ● STANDARD_ELEMENT: 数据
                                                     标准
                                                   ● STANDARD_ELEMENT_TEM
                                                     PLATE: 数据标准模板
                                                   ● SUBJECT: 主题
                                                   ● SUMMARY_DIMENSION_AT
                                                     TRIBUTE: 汇总表维度属性
                                                   ● SUMMARY_INDEX: 汇总表
                                                     指标属性
                                                   ● SUMMARY_TIME: 汇总表时
                                                     间周期属性
                                                   ● TABLE_MODEL: 关系模型
                                                     （逻辑模型/物理模型）
                                                   ● TABLE_MODEL_ATTRIBUTE:
                                                     关系模型属性（逻辑模型/物
                                                     理模型）
                                                   ● TABLE_MODEL_LOGIC: 逻辑
                                                     实体
                                                   ● TABLE_TYPE: 表类型
                                                   ● TAG: 标签
                                                   ● TIME_CONDITION: 时间限
                                                     定

               biz_info       否          String    序列化之后的业务详情，类型是
                                                   string。

               biz_info_obj   否          Object    业务详情，类型是object。

               biz_version    否          Integer   业务版本。

<!-- PDF page 2515 -->

参数               是否必选       参数类型     描述

               biz_status       否          String   实体的发布状态，只读，创建和
                                                    更新时无需填写。
                                                    枚举值：
                                                    ● DRAFT: 草稿
                                                    ● PUBLISH_DEVELOPING: 发
                                                      布待审核
                                                    ● PUBLISHED: 已发布
                                                    ● OFFLINE_DEVELOPING: 下
                                                      线待审核
                                                    ● OFFLINE: 已下线
                                                    ● REJECT: 已驳回

               approval_stat    否          String   业务审批状态，只读。
               us                                   枚举值：
                                                    ● DEVELOPING: 审核中
                                                    ● APPROVED: 审核通过
                                                    ● REJECT: 审核驳回
                                                    ● WITHDREW: 审核撤销

               approval_type    否          String   业务审核类型。
                                                    枚举值：
                                                    ● PUBLISH: 发布
                                                    ● OFFLINE: 下线

               submit_time      否          String   提交时间。

               create_by        否          String   创建者。

               l1               否          String   主题域分组中文名，只读，创建
                                                    和更新时无需填写。

               l2               否          String   主题域中文名，只读，创建和更
                                                    新时无需填写。

               l3               否          String   业务对象中文名，只读，创建和
                                                    更新时无需填写。

               approval_time    否          String   审核时间。

               approver         否          String   审核人。

               email            否          String   审核人邮箱。

               msg              否          String   审核信息。

               directory_path   否          String   目录树。

<!-- PDF page 2516 -->

**表 8-1396 TableModelAttributeVO**
               参数                是否必选          参数类型            描述

               id                否             String          编码，ID字符串。

               name_en           是             String          字段名。

               name_ch           是             String          业务属性。

               description       否             String          描述。

               obs_location      否             String          obs路径，子路径。

               create_by         否             String          创建人。

               update_by         否             String          更新人。

               data_type         是             String          字段类型。
                                                               枚举值：
                                                               ● BIGINT: 长整型
                                                               ● STRING: 字符类型
                                                               ● DATE: 日期类型

               data_type_ext     否             String          数据类型扩展字段。
               end

               is_primary_ke     是             Boolean         是否主键。
               y

               is_partition_k    否             Boolean         是否分区键。
               ey

               is_foreign_key    否             Boolean         是否外键。

               extend_field      否             Boolean         是否继承的属性。

               not_null          否             Boolean         是否不为空。

               ordinal           否             Integer         序号。

               table_model_i     否             String          所属关系建模的模型ID，ID字符
               d                                               串。

               stand_row_id      否             String          关联的数据标准的ID，ID字符
                                                               串。

               alias             否             String          别名。

               self_defined_fi   否             Array of        自定义项。
               elds                            SelfDefinedFi
                                               eldVO objects

               code              否             String          逻辑属性编码

               related_logic_    否             String          关联逻辑属性ID，ID字符串。
               attr_id

<!-- PDF page 2517 -->

**表 8-1397 TableMappingVO**
               参数               是否必选       参数类型          描述

               id               否          String        编码，ID字符串。

               name             是          String        名称。

               description      否          String        描述。

               target_table_i   否          String        目的表ID，ID字符串。
               d

               src_model_id     否          String        来源表在关系建模中的模型ID，
                                                         ID字符串。

               src_model_na     否          String        来源模型名称。
               me

               view_text        否          String        采集的视图来源，dws视图逆向
                                                         使用。

               target_table_    否          String        目的表名称。
               name

               details          否          Array of      详情。
                                           TableMappin
                                           gDetailVO
                                           objects

               source_tables    否          Array of      映射的表信息。
                                           MappingSour
                                           ceTableVO
                                           objects

               source_fields    否          Array of      映射的字段信息。
                                           MappingSour
                                           ceFieldVO
                                           objects

               create_time      否          String        创建时间，格式遵循RFC3339，
                                                         精确到秒，UTC时区，即yyyy-
                                                         mm-ddTHH:MM:SSZ，如
                                                         1970-01-01T00:00:00Z。

               update_time      否          String        更新时间，格式遵循RFC3339，
                                                         精确到秒，UTC时区，即yyyy-
                                                         mm-ddTHH:MM:SSZ，如
                                                         1970-01-01T00:00:00Z。

               create_by        否          String        创建人。

               update_by        否          String        更新人。

<!-- PDF page 2518 -->

**表 8-1398 TableMappingDetailVO**
               参数               是否必选          参数类型     描述

               id               否             String   编码，ID字符串。

               mapping_id       否             String   名称。

               target_attr_id   否             String   目的字段ID，ID字符串。

               target_attr_na   是             String   目的字段排序。
               me

               src_table_ids    否             String   源表ID。

               src_attr_ids     否             String   源表字段ID。

               remark           否             String   备注。

               create_time      否             String   创建时间，只读，格式遵循
                                                       RFC3339，精确到秒，UTC时
                                                       区，即yyyy-mm-
                                                       ddTHH:MM:SSZ，如
                                                       1970-01-01T00:00:00Z。

               update_time      否             String   更新时间，只读，格式遵循
                                                       RFC3339，精确到秒，UTC时
                                                       区，即yyyy-mm-
                                                       ddTHH:MM:SSZ，如
                                                       1970-01-01T00:00:00Z。

               create_by        否             String   创建人。

               update_by        否             String   更新人。

               target_attr      否             Object   目标属性。

**表 8-1399 MappingSourceTableVO**
               参数               是否必选          参数类型     描述

               table1_id        是             String   表1ID，ID字符串。

               table2_id        否             String   表2ID，ID字符串。

               table1_name      是             String   表1名称。

               table2_name      否             String   表2名称。

<!-- PDF page 2519 -->

参数                是否必选         参数类型          描述

               join_type         是            String        关联类型。
                                                            枚举值：
                                                            ● LEFT: 左外连接
                                                            ● RIGHT: 右外连接
                                                            ● INNER: 内连接
                                                            ● FULL: 全连接

               join_fields       是            Array of      on条件。
                                              MappingJoin
                                              FieldVO
                                              objects

**表 8-1400 MappingJoinFieldVO**
               参数                是否必选         参数类型          描述

               field1_id         是            String        属性1ID，ID字符串。

               field2_id         是            String        属性2ID，ID字符串。

               field1_name       是            String        属性1名称。

               field2_name       是            String        属性2名称。

**表 8-1401 MappingSourceFieldVO**
               参数                是否必选         参数类型          描述

               target_field_id   否            String        目标字段ID，当前表的某个字
                                                            段，ID字符串。

               target_field_n    是            String        目标字段编码。
               ame

               field_ids         否            String        来源字段ID，多个ID以逗号分
                                                            隔。

               transform_exp     否            String        转换表达式。
               ression

               field_names       否            Array of      来源字段名称列表。
                                              strings

               changed           否            Boolean       字段是否发生变化。

<!-- PDF page 2520 -->

**表 8-1402 RelationVO**
               参数               是否必选       参数类型     描述

               id               否          String   编码，ID字符串。

               source_table_i   否          String   源表ID，ID字符串。
               d

               target_table_i   否          String   目标表ID，ID字符串。
               d

               name             是          String   关系名称。

               source_table_    否          String   源表名称。
               name

               target_table_    否          String   目的表名称。
               name

               role             否          String   角色。

               tenant_id        否          String   租户ID。

               source_type      否          String   关系类型，只读。
                                                    枚举值：
                                                    ● ONE: 表示每条子（父）逻辑
                                                      实体数据在父（子）逻辑实
                                                      体中有且只有一条数据与之
                                                      对应。
                                                    ● ZERO_OR_ONE: 表示每条子
                                                      （父）逻辑实体数据在父
                                                      （子）逻辑实体中最多有一
                                                      条数据与之对应。
                                                    ● ZERO_OR_N: 表示每条子
                                                      （父）逻辑实体数据在父
                                                      （子）逻辑实体中可能有多
                                                      条数据与之对应。
                                                    ● ONE_OR_N: 表示每条子
                                                      （父）逻辑实体数据在父
                                                      （子）逻辑实体中至少有一
                                                      条数据与之对应。

<!-- PDF page 2521 -->

参数            是否必选              参数类型           描述

               target_type   否                 String         关系类型，只读。
                                                              枚举值：
                                                              ● ONE: 表示每条子（父）逻辑
                                                                实体数据在父（子）逻辑实
                                                                体中有且只有一条数据与之
                                                                对应。
                                                              ● ZERO_OR_ONE: 表示每条子
                                                                （父）逻辑实体数据在父
                                                                （子）逻辑实体中最多有一
                                                                条数据与之对应。
                                                              ● ZERO_OR_N: 表示每条子
                                                                （父）逻辑实体数据在父
                                                                （子）逻辑实体中可能有多
                                                                条数据与之对应。
                                                              ● ONE_OR_N: 表示每条子
                                                                （父）逻辑实体数据在父
                                                                （子）逻辑实体中至少有一
                                                                条数据与之对应。

               create_by     否                 String         创建人。

               update_by     否                 String         更新人。

**表 8-1403 SelfDefinedFieldVO**

               参数            是否必选              参数类型           描述

               fd_name_ch    否                 String         自定义项中文名。

               fd_name_en    否                 String         自定义项英文名。

               not_null      否                 Boolean        是否必填。

               fd_value      否                 String         属性值。

## 响应参数
              状态码：200

**表 8-1404 响应 Body 参数**

               参数                参数类型                    描述

               data              data object             data，统一的返回结果的最外层数据结
                                                         构。

<!-- PDF page 2522 -->

**表 8-1405 data**
               参数                   参数类型           描述

               value                TableModelVO   value，统一的返回结果的外层数据结
                                    object         构。

**表 8-1406 TableModelVO**
               参数                   参数类型           描述

               id                   String         编码，ID字符串。

               model_id             String         所属关系建模的模型ID，ID字符串。

               parent_table_id      String         父表ID，ID字符串。

               parent_table_nam     String         父表名称，只读。
               e

               parent_table_code    String         父表编码，只读。

               related_logic_tabl   String         关联逻辑实体的ID，ID字符串。
               e_id

               related_logic_tabl   String         关联逻辑实体的名称。
               e_name

               related_logic_tabl   String         关联逻辑实体的模型ID，ID字符串。
               e_model_id

               related_logic_tabl   String         关联逻辑实体的模型名称。
               e_model_name

               model                WorkspaceVO    模型信息。
                                    object

               data_format          String         数据格式。

               obs_bucket           String         obs桶。

               obs_location         String         外表路径

               configs              String         其他配置。

               table_type           String         表类型。
                                                   枚举值：
                                                   ● TABLE_MODEL: 关系模型（逻辑模
                                                     型/物理模型）
                                                   ● AGGREGATION_LOGIC_TABLE: 汇总
                                                     表
                                                   ● FACT_LOGIC_TABLE: 事实表
                                                   ● DIMENSION_LOGIC_TABLE: 维度表

<!-- PDF page 2523 -->

参数               参数类型       描述

               owner            String     负责人。

               tb_name          String     表名。

               dw_id            String     数据连接ID。

               db_name          String     数据库名。

               queue_name       String     dli数据连接执行sql所需的队列，数据连
                                           接类型为DLI时必须。

               schema           String     DWS类型需要。

               extend_info      String     扩展信息。

               tb_guid          String     表物化后的guid，只读。

               tb_id            String     数据表ID，只读。

               logic_tb_name    String     逻辑实体名。

               logic_tb_guid    String     逻辑实体的guid，只读。

               description      String     描述。

               status           String     实体的发布状态，只读，创建和更新时
                                           无需填写。
                                           枚举值：
                                           ● DRAFT: 草稿
                                           ● PUBLISH_DEVELOPING: 发布待审核
                                           ● PUBLISHED: 已发布
                                           ● OFFLINE_DEVELOPING: 下线待审核
                                           ● OFFLINE: 已下线
                                           ● REJECT: 已驳回

               logic_tb_id      String     逻辑实体的ID，ID字符串。

               biz_catalog_id   String     归属的业务分类的id，ID字符串。

               catalog_path     String     归属的业务分类的路径
                                           {"l1Id":"","l2Id":"","l3Id":""}。

               create_by        String     创建人，只读。

               update_by        String     更新人，只读。

               create_time      String     创建时间，只读，格式遵循RFC3339，
                                           精确到秒，UTC时区，即yyyy-mm-
                                           ddTHH:MM:SSZ，如
                                           1970-01-01T00:00:00Z。

<!-- PDF page 2524 -->

参数               参数类型               描述

               update_time      String             更新时间，只读，格式遵循RFC3339，
                                                   精确到秒，UTC时区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               tags             Array of           表标签，只读。
                                TagRecordVO
                                objects

               approval_info    ApprovalVO         审批信息,只读参数。业务对象最近一次
                                object             的审批信息，包括审批的业务详情、审
                                                   核人信息、审核时间等。

               new_biz          BizVersionManag    业务版本管理，只读。
                                eVO object

               attributes       Array of           表属性信息。
                                TableModelAttrib
                                uteVO objects

               mappings         Array of           表映射信息。
                                TableMappingVO
                                objects

               relations        Array of           关系。
                                RelationVO
                                objects

               dw_type          String             数据连接类型，对应表所在的数仓类
                                                   型，取值可以为DWS、MRS_HIVE、
                                                   POSTGRESQL、MRS_SPARK、
                                                   CLICKHOUSE、MYSQL、ORACLE和
                                                   DORIS等。

               dw_name          String             数据连接名称，只读，创建和更新时无
                                                   需填写。

               l1               String             主题域分组中文名，只读，创建和更新
                                                   时无需填写。

               l2               String             主题域中文名，只读，创建和更新时无
                                                   需填写。

               l3               String             业务对象中文名，只读，创建和更新时
                                                   无需填写。

               l1_id            String             主题域分组ID，只读，ID字符串。

               l2_id            String             主题域ID。

               l3_id            String             业务对象ID，只读，ID字符串。

               partition_conf   String             分区表达式。

               dlf_task_id      String             DLF作业ID。

<!-- PDF page 2525 -->

参数                   参数类型       描述

               use_recently_parti   Boolean    是否使用最新分区。
               tion

               reversed             Boolean    是否是逆向的。

               dirty_out_switch     Boolean    异常数据输出开关。

               dirty_out_databas    String     异常数据输出库。
               e

               dirty_out_prefix     String     异常表前缀。

               dirty_out_suffix     String     异常表后缀。

               quality_owner        String     质量责任人。

               quality_id           String     质量ID，ID字符串。

               quality_id_extend    String     质量id，扩展字段。

               distribute           String     DISTRIBUTE BY [HASH(column)|
                                               REPLICATION]。
                                               枚举值：
                                               ● HASH: 对指定的列进行Hash，通过
                                                 映射，把数据分布到指定DN
                                               ● REPLICATION: 表的每一行存在所有
                                                 数据节点（DN）中，即每个数据节点
                                                 都有完整的表数据

               distribute_column    String     DISTRIBUTE BY HASH column.

               is_partition         Boolean    是否分区表，只读。

               physical_table       String     生产环境创建表状态。

               dev_physical_tabl    String     开发环境创建表状态。
               e

               technical_asset      String     技术资产同步状态，只读。

               business_asset       String     业务资产同步状态，只读。

               meta_data_link       String     资产关联状态，只读。

               data_quality         String     质量作业状态，只读。

               dlf_task             String     数据开发作业状态，只读。

               summary_status       String     同步整体状态，只读。

               dev_version          String     开发环境版本，只读，ID字符串。

               prod_version         String     生产环境版本，只读，ID字符串。

               dev_version_name     String     开发环境版本名称，只读。

<!-- PDF page 2526 -->

参数                    参数类型               描述

               prod_version_nam      String             生产环境版本名称，只读。
               e

               env_type              String             开发生产环境类型。
                                                        枚举值：
                                                        ● INVALID_TYPE: 无效环境
                                                        ● DEV_TYPE: 开发环境
                                                        ● PROD_TYPE: 生产环境
                                                        ● DEV_PROD_TYPE: 开发生产环境

               alias                 String             别名。

               self_defined_fields   Array of           自定义项。
                                     SelfDefinedField
                                     VO objects

               code                  String             编码

               has_related_physi     Boolean            是否存在关联物理表。
               cal_table

               has_related_logic_    Boolean            是否存在关联逻辑实体。
               table

**表 8-1407 WorkspaceVO**
               参数                    参数类型               描述

               id                    String             编号，ID字符串。

               name                  String             工作区名字。

               description           String             描述。

               is_physical           Boolean            是否为物理表。

               frequent              Boolean            是否为常用。

               top                   Boolean            分层治理。

               level                 String             数据治理分层。
                                                        枚举值：
                                                        ● SDI: 贴源数据层
                                                        ● DWI: 数据整合层
                                                        ● DWR: 数据报告层
                                                        ● DM: 数据集市层

<!-- PDF page 2527 -->

参数                  参数类型               描述

               dw_type             String             数据连接类型，对应表所在的数仓类
                                                      型，取值可以为DWS、MRS_HIVE、
                                                      POSTGRESQL、MRS_SPARK、
                                                      CLICKHOUSE、MYSQL、ORACLE和
                                                      DORIS等。

               create_time         String             创建时间，只读，格式遵循RFC3339，
                                                      精确到秒，UTC时区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               update_time         String             更新时间，只读，格式遵循RFC3339，
                                                      精确到秒，UTC时区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               create_by           String             创建人。

               update_by           String             更新人。

               type                String             工作区类型枚举。
                                                      枚举值：
                                                      ● THIRD_NF: 关系建模
                                                      ● DIMENSION: 维度建模

               biz_catalog_ids     String             关联的业务分层的ID列表 {"l1Ids":
                                                      [],"l2Ids":[],"l3Ids":[]}。

               databases           Array of strings   数据库名称数组。

               table_model_prefi   String             模型校验前缀，长度不超过100，数字字
               x                                      母下划线组成，字母开头

**表 8-1408 TagRecordVO**
               参数                  参数类型               描述

               id                  String             编码，ID字符串。

               tag_id              String             标签ID，ID字符串。

               tag_name            String             标签名称。

               biz_id              String             实体ID，ID字符串。

<!-- PDF page 2528 -->

参数         参数类型       描述

               biz_type   String     业务实体类型。
                                     枚举值：
                                     ● AGGREGATION_LOGIC_TABLE: 汇总
                                       表
                                     ● ATOMIC_INDEX: 原子指标
                                     ● ATOMIC_METRIC: 原子指标（新）
                                     ● BIZ_CATALOG: 流程架构目录
                                     ● BIZ_METRIC: 业务指标
                                     ● CODE_TABLE: 码表
                                     ● COMMON_CONDITION: 通用限定
                                     ● COMPOSITE_METRIC: 复合指标
                                       （新）
                                     ● COMPOUND_METRIC: 复合指标
                                     ● CONDITION_GROUP: 限定分组
                                     ● DEGENERATE_DIMENSION: 退化维
                                       度
                                     ● DERIVATIVE_INDEX: 衍生指标
                                     ● DERIVED_METRIC: 衍生指标（新）
                                     ● DIMENSION: 维度
                                     ● DIMENSION_ATTRIBUTE: 维度属性
                                     ● DIMENSION_HIERARCHIES: 维度层
                                       级
                                     ● DIMENSION_LOGIC_TABLE: 维度表
                                     ● DIMENSION_TABLE_ATTRIBUTE: 维
                                       度属性
                                     ● DIRECTORY: 目录
                                     ● FACT_ATTRIBUTE: 事实表属性
                                     ● FACT_DIMENSION: 事实表维度
                                     ● FACT_LOGIC_TABLE: 事实表
                                     ● FACT_MEASURE: 事实表度量
                                     ● FUNCTION: 函数
                                     ● INFO_ARCH: 信息架构（批量修改主
                                       题使用）
                                     ● MODEL: 模型
                                     ● QUALITY_RULE: 质量规则
                                     ● SECRECY_LEVEL: 密级
                                     ● STANDARD_ELEMENT: 数据标准
                                     ● STANDARD_ELEMENT_TEMPLATE:
                                       数据标准模板

<!-- PDF page 2529 -->

参数               参数类型      描述

                                          ● SUBJECT: 主题
                                          ● SUMMARY_DIMENSION_ATTRIBUT
                                            E: 汇总表维度属性
                                          ● SUMMARY_INDEX: 汇总表指标属性
                                          ● SUMMARY_TIME: 汇总表时间周期属
                                            性
                                          ● TABLE_MODEL: 关系模型（逻辑模
                                            型/物理模型）
                                          ● TABLE_MODEL_ATTRIBUTE: 关系模
                                            型属性（逻辑模型/物理模型）
                                          ● TABLE_MODEL_LOGIC: 逻辑实体
                                          ● TABLE_TYPE: 表类型
                                          ● TAG: 标签
                                          ● TIME_CONDITION: 时间限定

               create_by        String    创建人。

               update_by        String    更新人。

               create_time      String    创建时间，只读，格式遵循RFC3339，
                                          精确到秒，UTC时区，即yyyy-mm-
                                          ddTHH:MM:SSZ，如
                                          1970-01-01T00:00:00Z。

               update_time      String    更新时间，只读，格式遵循RFC3339，
                                          精确到秒，UTC时区，即yyyy-mm-
                                          ddTHH:MM:SSZ，如
                                          1970-01-01T00:00:00Z。

**表 8-1409 ApprovalVO**
               参数               参数类型      描述

               id               String    审批单ID，ID字符串。

               tenant_id        String    项目ID，获取方式参考接口路径参数
                                          “project_id”。

               name_ch          String    业务中文名。

               name_en          String    业务英文名。

               biz_id           String    业务ID，ID字符串。

<!-- PDF page 2530 -->

参数         参数类型       描述

               biz_type   String     业务实体类型。
                                     枚举值：
                                     ● AGGREGATION_LOGIC_TABLE: 汇总
                                       表
                                     ● ATOMIC_INDEX: 原子指标
                                     ● ATOMIC_METRIC: 原子指标（新）
                                     ● BIZ_CATALOG: 流程架构目录
                                     ● BIZ_METRIC: 业务指标
                                     ● CODE_TABLE: 码表
                                     ● COMMON_CONDITION: 通用限定
                                     ● COMPOSITE_METRIC: 复合指标
                                       （新）
                                     ● COMPOUND_METRIC: 复合指标
                                     ● CONDITION_GROUP: 限定分组
                                     ● DEGENERATE_DIMENSION: 退化维
                                       度
                                     ● DERIVATIVE_INDEX: 衍生指标
                                     ● DERIVED_METRIC: 衍生指标（新）
                                     ● DIMENSION: 维度
                                     ● DIMENSION_ATTRIBUTE: 维度属性
                                     ● DIMENSION_HIERARCHIES: 维度层
                                       级
                                     ● DIMENSION_LOGIC_TABLE: 维度表
                                     ● DIMENSION_TABLE_ATTRIBUTE: 维
                                       度属性
                                     ● DIRECTORY: 目录
                                     ● FACT_ATTRIBUTE: 事实表属性
                                     ● FACT_DIMENSION: 事实表维度
                                     ● FACT_LOGIC_TABLE: 事实表
                                     ● FACT_MEASURE: 事实表度量
                                     ● FUNCTION: 函数
                                     ● INFO_ARCH: 信息架构（批量修改主
                                       题使用）
                                     ● MODEL: 模型
                                     ● QUALITY_RULE: 质量规则
                                     ● SECRECY_LEVEL: 密级
                                     ● STANDARD_ELEMENT: 数据标准
                                     ● STANDARD_ELEMENT_TEMPLATE:
                                       数据标准模板

<!-- PDF page 2531 -->

参数                参数类型       描述

                                            ● SUBJECT: 主题
                                            ● SUMMARY_DIMENSION_ATTRIBUT
                                              E: 汇总表维度属性
                                            ● SUMMARY_INDEX: 汇总表指标属性
                                            ● SUMMARY_TIME: 汇总表时间周期属
                                              性
                                            ● TABLE_MODEL: 关系模型（逻辑模
                                              型/物理模型）
                                            ● TABLE_MODEL_ATTRIBUTE: 关系模
                                              型属性（逻辑模型/物理模型）
                                            ● TABLE_MODEL_LOGIC: 逻辑实体
                                            ● TABLE_TYPE: 表类型
                                            ● TAG: 标签
                                            ● TIME_CONDITION: 时间限定

               biz_info          String     序列化之后的业务详情，类型是string。

               biz_info_obj      Object     业务详情，类型是object。

               biz_version       Integer    业务版本。

               biz_status        String     实体的发布状态，只读，创建和更新时
                                            无需填写。
                                            枚举值：
                                            ● DRAFT: 草稿
                                            ● PUBLISH_DEVELOPING: 发布待审核
                                            ● PUBLISHED: 已发布
                                            ● OFFLINE_DEVELOPING: 下线待审核
                                            ● OFFLINE: 已下线
                                            ● REJECT: 已驳回

               approval_status   String     业务审批状态，只读。
                                            枚举值：
                                            ● DEVELOPING: 审核中
                                            ● APPROVED: 审核通过
                                            ● REJECT: 审核驳回
                                            ● WITHDREW: 审核撤销

               approval_type     String     业务审核类型。
                                            枚举值：
                                            ● PUBLISH: 发布
                                            ● OFFLINE: 下线

               submit_time       String     提交时间。

<!-- PDF page 2532 -->

参数                参数类型          描述

               create_by         String        创建者。

               l1                String        主题域分组中文名，只读，创建和更新
                                               时无需填写。

               l2                String        主题域中文名，只读，创建和更新时无
                                               需填写。

               l3                String        业务对象中文名，只读，创建和更新时
                                               无需填写。

               approval_time     String        审核时间。

               approver          String        审核人。

               email             String        审核人邮箱。

               msg               String        审核信息。

               directory_path    String        目录树。

**表 8-1410 TableModelAttributeVO**
               参数                参数类型          描述

               id                String        编码，ID字符串。

               name_en           String        字段名。

               name_ch           String        业务属性。

               description       String        描述。

               obs_location      String        obs路径，子路径。

               create_by         String        创建人。

               update_by         String        更新人。

               data_type         String        字段类型。
                                               枚举值：
                                               ● BIGINT: 长整型
                                               ● STRING: 字符类型
                                               ● DATE: 日期类型

<!-- PDF page 2533 -->

参数                 参数类型             描述

               domain_type        String           字段类型所属域。
                                                   枚举值：
                                                   ● NUMBER: 数字类型
                                                   ● STRING: 字符类型
                                                   ● DATETIME: 日期类型
                                                   ● BLOB: 大对象(BLOB)
                                                   ● OTHER: 其它类型

               data_type_extend   String           数据类型扩展字段。

               is_primary_key     Boolean          是否主键。

               is_partition_key   Boolean          是否分区键。

               is_foreign_key     Boolean          是否外键。

               extend_field       Boolean          是否继承的属性。

               not_null           Boolean          是否不为空。

               ordinal            Integer          序号。

               table_model_id     String           所属关系建模的模型ID，ID字符串。

               create_time        String           创建时间，只读，格式遵循RFC3339，
                                                   精确到秒，UTC时区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               update_time        String           更新时间，只读，格式遵循RFC3339，
                                                   精确到秒，UTC时区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               tags               Array of TagVO   表标签，只读。
                                  objects

               secrecy_levels     Array of         密级
                                  SecrecyLevelVO
                                  objects

               stand_row_id       String           关联的数据标准的ID，ID字符串。

               stand_row_name     String           关联的数据标准名称，只读。

               quality_infos      Array of         质量信息，只读。
                                  QualityInfoVO
                                  objects

               alias              String           别名。

<!-- PDF page 2534 -->

参数                    参数类型               描述

               self_defined_fields   Array of           自定义项。
                                     SelfDefinedField
                                     VO objects

               code                  String             逻辑属性编码

               related_logic_attr_   String             关联逻辑属性ID，ID字符串。
               id

               related_logic_attr_   String             关联逻辑实体属性中文名称。
               name

               related_logic_attr_   String             关联逻辑实体属性英文名称。
               name_en

**表 8-1411 TagVO**
               参数                    参数类型               描述

               id                    String             编码，ID字符串。

               name                  String             标签名。

               description           String             描述。

               create_by             String             创建人。

               update_by             String             更新人。

               create_time           String             创建时间，只读，格式遵循RFC3339，
                                                        精确到秒，UTC时区，即yyyy-mm-
                                                        ddTHH:MM:SSZ，如
                                                        1970-01-01T00:00:00Z。

               update_time           String             更新时间，只读，格式遵循RFC3339，
                                                        精确到秒，UTC时区，即yyyy-mm-
                                                        ddTHH:MM:SSZ，如
                                                        1970-01-01T00:00:00Z。

               new_biz               BizVersionManag    业务版本管理，只读。
                                     eVO object

**表 8-1412 SecrecyLevelVO**
               参数                    参数类型               描述

               id                    String             密级ID，ID字符串。

               uuid                  String             数据安全主键。

               name                  String             密级名。

<!-- PDF page 2535 -->

参数               参数类型              描述

               slevel           Integer           密级等级。

               description      String            密级描述。

               create_by        String            创建人。

               update_by        String            更新人。

               create_time      String            创建时间，只读，格式遵循RFC3339，
                                                  精确到秒，UTC时区，即yyyy-mm-
                                                  ddTHH:MM:SSZ，如
                                                  1970-01-01T00:00:00Z。

               update_time      String            更新时间，只读，格式遵循RFC3339，
                                                  精确到秒，UTC时区，即yyyy-mm-
                                                  ddTHH:MM:SSZ，如
                                                  1970-01-01T00:00:00Z。

               new_biz          BizVersionManag   业务版本管理，只读。
                                eVO object

**表 8-1413 BizVersionManageVO**
               参数               参数类型              描述

               id               String            ID信息，ID字符串。

<!-- PDF page 2536 -->

参数         参数类型       描述

               biz_type   String     业务实体类型。
                                     枚举值：
                                     ● AGGREGATION_LOGIC_TABLE: 汇总
                                       表
                                     ● ATOMIC_INDEX: 原子指标
                                     ● ATOMIC_METRIC: 原子指标（新）
                                     ● BIZ_CATALOG: 流程架构目录
                                     ● BIZ_METRIC: 业务指标
                                     ● CODE_TABLE: 码表
                                     ● COMMON_CONDITION: 通用限定
                                     ● COMPOSITE_METRIC: 复合指标
                                       （新）
                                     ● COMPOUND_METRIC: 复合指标
                                     ● CONDITION_GROUP: 限定分组
                                     ● DEGENERATE_DIMENSION: 退化维
                                       度
                                     ● DERIVATIVE_INDEX: 衍生指标
                                     ● DERIVED_METRIC: 衍生指标（新）
                                     ● DIMENSION: 维度
                                     ● DIMENSION_ATTRIBUTE: 维度属性
                                     ● DIMENSION_HIERARCHIES: 维度层
                                       级
                                     ● DIMENSION_LOGIC_TABLE: 维度表
                                     ● DIMENSION_TABLE_ATTRIBUTE: 维
                                       度属性
                                     ● DIRECTORY: 目录
                                     ● FACT_ATTRIBUTE: 事实表属性
                                     ● FACT_DIMENSION: 事实表维度
                                     ● FACT_LOGIC_TABLE: 事实表
                                     ● FACT_MEASURE: 事实表度量
                                     ● FUNCTION: 函数
                                     ● INFO_ARCH: 信息架构（批量修改主
                                       题使用）
                                     ● MODEL: 模型
                                     ● QUALITY_RULE: 质量规则
                                     ● SECRECY_LEVEL: 密级
                                     ● STANDARD_ELEMENT: 数据标准
                                     ● STANDARD_ELEMENT_TEMPLATE:
                                       数据标准模板

<!-- PDF page 2537 -->

参数            参数类型       描述

                                        ● SUBJECT: 主题
                                        ● SUMMARY_DIMENSION_ATTRIBUT
                                          E: 汇总表维度属性
                                        ● SUMMARY_INDEX: 汇总表指标属性
                                        ● SUMMARY_TIME: 汇总表时间周期属
                                          性
                                        ● TABLE_MODEL: 关系模型（逻辑模
                                          型/物理模型）
                                        ● TABLE_MODEL_ATTRIBUTE: 关系模
                                          型属性（逻辑模型/物理模型）
                                        ● TABLE_MODEL_LOGIC: 逻辑实体
                                        ● TABLE_TYPE: 表类型
                                        ● TAG: 标签
                                        ● TIME_CONDITION: 时间限定

               biz_id        String     业务ID，ID字符串。

               biz_info      String     业务对象信息。

               status        String     实体的发布状态，只读，创建和更新时
                                        无需填写。
                                        枚举值：
                                        ● DRAFT: 草稿
                                        ● PUBLISH_DEVELOPING: 发布待审核
                                        ● PUBLISHED: 已发布
                                        ● OFFLINE_DEVELOPING: 下线待审核
                                        ● OFFLINE: 已下线
                                        ● REJECT: 已驳回

               biz_version   Integer    业务版本，只读。

               create_time   String     创建时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

               update_time   String     更新时间，只读，格式遵循RFC3339，
                                        精确到秒，UTC时区，即yyyy-mm-
                                        ddTHH:MM:SSZ，如
                                        1970-01-01T00:00:00Z。

<!-- PDF page 2538 -->

**表 8-1414 QualityInfoVO**
               参数                参数类型      描述

               id                String    编码ID，ID字符串。

               table_id          String    表ID，只读，ID字符串。

               attr_id           String    属性ID，只读，ID字符串。

<!-- PDF page 2539 -->

参数         参数类型       描述

               biz_type   String     业务实体类型。
                                     枚举值：
                                     ● AGGREGATION_LOGIC_TABLE: 汇总
                                       表
                                     ● ATOMIC_INDEX: 原子指标
                                     ● ATOMIC_METRIC: 原子指标（新）
                                     ● BIZ_CATALOG: 流程架构目录
                                     ● BIZ_METRIC: 业务指标
                                     ● CODE_TABLE: 码表
                                     ● COMMON_CONDITION: 通用限定
                                     ● COMPOSITE_METRIC: 复合指标
                                       （新）
                                     ● COMPOUND_METRIC: 复合指标
                                     ● CONDITION_GROUP: 限定分组
                                     ● DEGENERATE_DIMENSION: 退化维
                                       度
                                     ● DERIVATIVE_INDEX: 衍生指标
                                     ● DERIVED_METRIC: 衍生指标（新）
                                     ● DIMENSION: 维度
                                     ● DIMENSION_ATTRIBUTE: 维度属性
                                     ● DIMENSION_HIERARCHIES: 维度层
                                       级
                                     ● DIMENSION_LOGIC_TABLE: 维度表
                                     ● DIMENSION_TABLE_ATTRIBUTE: 维
                                       度属性
                                     ● DIRECTORY: 目录
                                     ● FACT_ATTRIBUTE: 事实表属性
                                     ● FACT_DIMENSION: 事实表维度
                                     ● FACT_LOGIC_TABLE: 事实表
                                     ● FACT_MEASURE: 事实表度量
                                     ● FUNCTION: 函数
                                     ● INFO_ARCH: 信息架构（批量修改主
                                       题使用）
                                     ● MODEL: 模型
                                     ● QUALITY_RULE: 质量规则
                                     ● SECRECY_LEVEL: 密级
                                     ● STANDARD_ELEMENT: 数据标准
                                     ● STANDARD_ELEMENT_TEMPLATE:
                                       数据标准模板

<!-- PDF page 2540 -->

参数                   参数类型       描述

                                               ● SUBJECT: 主题
                                               ● SUMMARY_DIMENSION_ATTRIBUT
                                                 E: 汇总表维度属性
                                               ● SUMMARY_INDEX: 汇总表指标属性
                                               ● SUMMARY_TIME: 汇总表时间周期属
                                                 性
                                               ● TABLE_MODEL: 关系模型（逻辑模
                                                 型/物理模型）
                                               ● TABLE_MODEL_ATTRIBUTE: 关系模
                                                 型属性（逻辑模型/物理模型）
                                               ● TABLE_MODEL_LOGIC: 逻辑实体
                                               ● TABLE_TYPE: 表类型
                                               ● TAG: 标签
                                               ● TIME_CONDITION: 时间限定

               data_quality_id      String     质量ID，ID字符串。

               show_control         Integer    是否要显示正则表达式。

               data_quality_nam     String     质量名称。
               e

               alert_conf           String     告警配置。

               expression           String     正则相关校验规则中正则配置。

               extend_info          String     扩展信息。

               from_standard        Boolean    是否来源于数据标准质量配置，只读。

               result_description   String     结果说明。

               create_by            String     创建人，只读。

               update_by            String     更新人，只读。

               create_time          String     创建时间，只读，格式遵循RFC3339，
                                               精确到秒，UTC时区，即yyyy-mm-
                                               ddTHH:MM:SSZ，如
                                               1970-01-01T00:00:00Z。

               update_time          String     更新时间，只读，格式遵循RFC3339，
                                               精确到秒，UTC时区，即yyyy-mm-
                                               ddTHH:MM:SSZ，如
                                               1970-01-01T00:00:00Z。

<!-- PDF page 2541 -->

**表 8-1415 TableMappingVO**
               参数                 参数类型              描述

               id                 String            编码，ID字符串。

               name               String            名称。

               description        String            描述。

               target_table_id    String            目的表ID，ID字符串。

               src_model_id       String            来源表在关系建模中的模型ID，ID字符
                                                    串。

               src_model_name     String            来源模型名称。

               view_text          String            采集的视图来源，dws视图逆向使用。

               target_table_nam   String            目的表名称。
               e

               details            Array of          详情。
                                  TableMappingDe
                                  tailVO objects

               source_tables      Array of          映射的表信息。
                                  MappingSourceT
                                  ableVO objects

               source_fields      Array of          映射的字段信息。
                                  MappingSourceFi
                                  eldVO objects

               create_time        String            创建时间，格式遵循RFC3339，精确到
                                                    秒，UTC时区，即yyyy-mm-
                                                    ddTHH:MM:SSZ，如
                                                    1970-01-01T00:00:00Z。

               update_time        String            更新时间，格式遵循RFC3339，精确到
                                                    秒，UTC时区，即yyyy-mm-
                                                    ddTHH:MM:SSZ，如
                                                    1970-01-01T00:00:00Z。

               create_by          String            创建人。

               update_by          String            更新人。

**表 8-1416 TableMappingDetailVO**
               参数                 参数类型              描述

               id                 String            编码，ID字符串。

               mapping_id         String            名称。

<!-- PDF page 2542 -->

参数                  参数类型               描述

               target_attr_id      String             目的字段ID，ID字符串。

               target_attr_name    String             目的字段排序。

               src_table_ids       String             源表ID。

               src_table_names     Array of strings   源表名称数组，只读。

               src_table_db_nam    Array of strings   源表db名称数组，只读。
               es

               src_table_model_i   Array of strings   源表在关系建模中的模型ID数组，只
               ds                                     读，ID字符串。

               src_table_id_list   Array of strings   源表ID数组，只读，ID字符串。

               src_attr_ids        String             源表字段ID。

               src_attr_names      Array of strings   源表字段名称数组，只读。

               src_attr_id_list    Array of strings   源表字段ID数组，只读，ID字符串。

               remark              String             备注。

               create_time         String             创建时间，只读，格式遵循RFC3339，
                                                      精确到秒，UTC时区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               update_time         String             更新时间，只读，格式遵循RFC3339，
                                                      精确到秒，UTC时区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               create_by           String             创建人。

               update_by           String             更新人。

               target_attr         Object             目标属性。

**表 8-1417 MappingSourceTableVO**
               参数                  参数类型               描述

               table1_id           String             表1ID，ID字符串。

               table2_id           String             表2ID，ID字符串。

               table1_name         String             表1名称。

               table2_name         String             表2名称。

<!-- PDF page 2543 -->

参数                  参数类型               描述

               join_type           String             关联类型。
                                                      枚举值：
                                                      ● LEFT: 左外连接
                                                      ● RIGHT: 右外连接
                                                      ● INNER: 内连接
                                                      ● FULL: 全连接

               join_fields         Array of           on条件。
                                   MappingJoinFiel
                                   dVO objects

**表 8-1418 MappingJoinFieldVO**
               参数                  参数类型               描述

               field1_id           String             属性1ID，ID字符串。

               field2_id           String             属性2ID，ID字符串。

               field1_name         String             属性1名称。

               field2_name         String             属性2名称。

**表 8-1419 MappingSourceFieldVO**
               参数                  参数类型               描述

               target_field_id     String             目标字段ID，当前表的某个字段，ID字
                                                      符串。

               target_field_name   String             目标字段编码。

               field_ids           String             来源字段ID，多个ID以逗号分隔。

               transform_express   String             转换表达式。
               ion

               field_names         Array of strings   来源字段名称列表。

               changed             Boolean            字段是否发生变化。

**表 8-1420 RelationVO**
               参数                  参数类型               描述

               id                  String             编码，ID字符串。

<!-- PDF page 2544 -->

参数                 参数类型       描述

               source_table_id    String     源表ID，ID字符串。

               target_table_id    String     目标表ID，ID字符串。

               name               String     关系名称。

               source_table_nam   String     源表名称。
               e

               target_table_nam   String     目的表名称。
               e

               role               String     角色。

               tenant_id          String     租户ID。

               source_type        String     关系类型，只读。
                                             枚举值：
                                             ● ONE: 表示每条子（父）逻辑实体数
                                               据在父（子）逻辑实体中有且只有一
                                               条数据与之对应。
                                             ● ZERO_OR_ONE: 表示每条子（父）逻
                                               辑实体数据在父（子）逻辑实体中最
                                               多有一条数据与之对应。
                                             ● ZERO_OR_N: 表示每条子（父）逻辑
                                               实体数据在父（子）逻辑实体中可能
                                               有多条数据与之对应。
                                             ● ONE_OR_N: 表示每条子（父）逻辑
                                               实体数据在父（子）逻辑实体中至少
                                               有一条数据与之对应。

               target_type        String     关系类型，只读。
                                             枚举值：
                                             ● ONE: 表示每条子（父）逻辑实体数
                                               据在父（子）逻辑实体中有且只有一
                                               条数据与之对应。
                                             ● ZERO_OR_ONE: 表示每条子（父）逻
                                               辑实体数据在父（子）逻辑实体中最
                                               多有一条数据与之对应。
                                             ● ZERO_OR_N: 表示每条子（父）逻辑
                                               实体数据在父（子）逻辑实体中可能
                                               有多条数据与之对应。
                                             ● ONE_OR_N: 表示每条子（父）逻辑
                                               实体数据在父（子）逻辑实体中至少
                                               有一条数据与之对应。

               create_by          String     创建人。

               update_by          String     更新人。

<!-- PDF page 2545 -->

参数                  参数类型              描述

               create_time         String            创建时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               update_time         String            更新时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               mappings            Array of          表属性信息，只读。
                                   RelationMapping
                                   VO objects

**表 8-1421 RelationMappingVO**

               参数                  参数类型              描述

               id                  String            编码，ID字符串。

               relation_id         String            关系ID，ID字符串。

               source_field_id     String            源字段ID，ID字符串。

               target_field_id     String            目标字段ID，ID字符串。

               source_field_name   String            源表名称。

               target_field_name   String            目的表名称。

               create_by           String            创建人。

               update_by           String            更新人。

               create_time         String            创建时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               update_time         String            更新时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

**表 8-1422 SelfDefinedFieldVO**

               参数                  参数类型              描述

               fd_name_ch          String            自定义项中文名。

               fd_name_en          String            自定义项英文名。

<!-- PDF page 2546 -->

参数                     参数类型                       描述

                  not_null               Boolean                    是否必填。

                  fd_value               String                     属性值。

              状态码：400

**表 8-1423 响应 Body 参数**
                  参数                     参数类型                       描述

                  error_code             String                     错误码，如DS.6000，请求处理失败。

                  error_msg              String                     错误信息。

                  data                   Object                     返回的数据信息。

              状态码：401

**表 8-1424 响应 Body 参数**
                  参数                     参数类型                       描述

                  error_code             String                     错误码，如DS.6000，请求处理失败。

                  error_msg              String                     错误信息。

                  data                   Object                     返回的数据信息。

              状态码：403

**表 8-1425 响应 Body 参数**
                  参数                     参数类型                       描述

                  error_code             String                     错误码，如DS.6000，请求处理失败。

                  error_msg              String                     错误信息。

                  data                   Object                     返回的数据信息。

## 请求示例
              根据请求参数，创建物理表。
              POST https://{endpoint}/v2/{project_id}/design/table-model

              {

<!-- PDF page 2547 -->

"attributes" : [ {
                 "id" : 0,
                 "code" : "",
                 "name_ch" : "col_a",
                 "name_en" : "col_a",
                 "alias" : "",
                 "description" : "",
                 "is_partition_key" : false,
                 "is_primary_key" : false,
                 "not_null" : false,
                 "ordinal" : 1,
                 "tags" : [ {
                   "name" : "tag1"
                 } ],
                 "secrecy_levels" : [ {
                   "name" : "secrecy_level_name"
                 } ],
                 "data_type" : "STRING",
                 "data_type_extend" : "",
                 "stand_row_id" : null,
                 "stand_row_name" : null,
                 "self_defined_fields" : [ ]
               }, {
                 "id" : 0,
                 "code" : "",
                 "name_ch" : "col_b",
                 "name_en" : "col_b",
                 "alias" : "",
                 "description" : "",
                 "is_partition_key" : false,
                 "is_primary_key" : false,
                 "not_null" : false,
                 "ordinal" : 2,
                 "tags" : [ ],
                 "secrecy_levels" : null,
                 "data_type" : "STRING",
                 "data_type_extend" : "",
                 "stand_row_id" : null,
                 "stand_row_name" : null,
                 "self_defined_fields" : [ ]
               } ],
               "mappings" : [ {
                 "name" : "mapping_name"
               } ],
               "relations" : [ {
                 "name" : "relation_name"
               } ],
               "model_id" : "1208730797675311104",
               "logic_tb_name" : "test_create_table_model",
               "tb_name" : "test_create_table_model",
               "code" : null,
               "alias" : null,
               "parent_table_id" : null,
               "related_logic_table_id" : null,
               "related_logic_table_model_id" : null,
               "configs" : "{}",
               "table_type" : "HIVE_TABLE",
               "data_format" : "Parquet",
               "obs_location" : null,
               "tags" : [ {
                 "biz_id" : "1208730797675311105",
                 "biz_type" : "TABLE_MODEL",
                 "tag_id" : "1208730797675311105"
               } ],
               "biz_catalog_id" : "958408897973161984",
               "l1" : "tesy",
               "l2" : "",
               "l3" : "",
               "l1_id" : "958408897973161984",

<!-- PDF page 2548 -->

"l2_id" : "",
                "l3_id" : "",
                "catalog_path" : "{\"l1Id\":\"958408897973161984\",\"l2Id\":\"\",\"l3Id\":\"\",\"l4Id\":\"\",\"l5Id\":\"\",\"l6Id
              \":\"\",\"l7Id\":\"\"}",
                "dw_type" : "MRS_HIVE",
                "dw_id" : "0fafdd43a342436e87e42d7217d26679",
                "db_name" : null,
                "queue_name" : null,
                "schema" : null,
                "owner" : "",
                "description" : "无"
              }

## 响应示例
              状态码：200
              Success，返回data数据是TableModelVO。
              {
                "data" : {
                  "value" : {
                   "id" : "1231921671028518912",
                   "model_id" : "1208730797675311104",
                   "parent_table_id" : null,
                   "parent_table_name" : null,
                   "parent_table_code" : null,
                   "related_logic_table_id" : null,
                   "related_logic_table_name" : null,
                   "related_logic_table_model_id" : null,
                   "related_logic_table_model_name" : null,
                   "model" : null,
                   "data_format" : "Parquet",
                   "obs_bucket" : null,
                   "obs_location" : null,
                   "configs" : "{}",
                   "table_type" : "HIVE_TABLE",
                   "owner" : "",
                   "tb_name" : "test_create_table_model",
                   "dw_id" : "0fafdd43a342436e87e42d7217d26679",
                   "db_name" : null,
                   "queue_name" : null,
                   "schema" : null,
                   "extend_info" : "{\"dirtyOutDatabase\":\"\",\"dirtyOutPrefix\":\"\",\"dirtyOutSuffix\":\"\",\"dirtyOutSwitch
              \":\"false\"}",
                   "tb_guid" : null,
                   "tb_id" : null,
                   "logic_tb_name" : "test_create_table_model",
                   "logic_tb_guid" : null,
                   "description" : "无",
                   "status" : "DRAFT",
                   "logic_tb_id" : null,
                   "biz_catalog_id" : "958408897973161984",
                   "catalog_path" : "{\"l1Id\":\"958408897973161984\",\"l2Id\":\"\",\"l3Id\":\"\",\"l4Id\":\"\",\"l5Id
              \":\"\",\"l6Id\":\"\",\"l7Id\":\"\"}",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-04-22T10:56:54.371+08:00",
                   "update_time" : "2024-04-22T10:56:54.371+08:00",
                   "tags" : [ ],
                   "approval_info" : null,
                   "new_biz" : null,
                   "attributes" : [ {
                     "id" : "0",
                     "name_en" : "col_a",
                     "name_ch" : "col_a",
                     "description" : "",
                     "obs_location" : null,
                     "create_by" : null,

<!-- PDF page 2549 -->

"update_by" : null,
                  "data_type" : "STRING",
                  "domain_type" : "STRING",
                  "data_type_extend" : "",
                  "is_primary_key" : false,
                  "is_partition_key" : false,
                  "is_foreign_key" : false,
                  "extend_field" : false,
                  "not_null" : false,
                  "ordinal" : 1,
                  "table_model_id" : null,
                  "create_time" : "2024-04-22T10:56:54.371+08:00",
                  "update_time" : "2024-04-22T10:56:54.371+08:00",
                  "tags" : [ ],
                  "secrecy_levels" : null,
                  "stand_row_id" : null,
                  "stand_row_name" : null,
                  "quality_infos" : null,
                  "alias" : "",
                  "self_defined_fields" : [ ],
                  "code" : "",
                  "related_logic_attr_id" : null,
                  "related_logic_attr_name" : null,
                  "related_logic_attr_name_en" : null
                }, {
                  "id" : "0",
                  "name_en" : "col_b",
                  "name_ch" : "col_b",
                  "description" : "",
                  "obs_location" : null,
                  "create_by" : null,
                  "update_by" : null,
                  "data_type" : "STRING",
                  "domain_type" : "STRING",
                  "data_type_extend" : "",
                  "is_primary_key" : false,
                  "is_partition_key" : false,
                  "is_foreign_key" : false,
                  "extend_field" : false,
                  "not_null" : false,
                  "ordinal" : 2,
                  "table_model_id" : null,
                  "create_time" : "2024-04-22T10:56:54.371+08:00",
                  "update_time" : "2024-04-22T10:56:54.371+08:00",
                  "tags" : [ ],
                  "secrecy_levels" : null,
                  "stand_row_id" : null,
                  "stand_row_name" : null,
                  "quality_infos" : null,
                  "alias" : "",
                  "self_defined_fields" : [ ],
                  "code" : "",
                  "related_logic_attr_id" : null,
                  "related_logic_attr_name" : null,
                  "related_logic_attr_name_en" : null
                } ],
                "mappings" : [ ],
                "relations" : [ ],
                "dw_type" : "MRS_HIVE",
                "dw_name" : null,
                "l1" : null,
                "l2" : null,
                "l3" : null,
                "l1_id" : null,
                "l2_id" : "",
                "l3_id" : "958408897973161984",
                "partition_conf" : null,
                "dlf_task_id" : null,
                "use_recently_partition" : false,

<!-- PDF page 2550 -->

"reversed" : false,
                          "dirty_out_switch" : false,
                          "dirty_out_database" : "",
                          "dirty_out_prefix" : "",
                          "dirty_out_suffix" : "",
                          "quality_owner" : null,
                          "quality_id" : null,
                          "distribute" : null,
                          "distribute_column" : null,
                          "is_partition" : false,
                          "physical_table" : null,
                          "dev_physical_table" : null,
                          "technical_asset" : null,
                          "business_asset" : null,
                          "meta_data_link" : null,
                          "data_quality" : null,
                          "summary_status" : null,
                          "dev_version" : null,
                          "prod_version" : null,
                          "dev_version_name" : null,
                          "prod_version_name" : null,
                          "env_type" : null,
                          "alias" : null,
                          "self_defined_fields" : null,
                          "code" : null,
                          "has_related_physical_table" : false,
                          "has_related_logic_table" : false
                      }
                  }
              }

              状态码：400
              BadRequest
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user request is illegal."
              }

              状态码：401
              Unauthorized
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "User authentication failed."
              }

              状态码：403
              Forbidden
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              根据请求参数，创建物理表。
              package com.huaweicloud.sdk.test;

<!-- PDF page 2551 -->

import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class CreateTableModelSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");
                    String projectId = "{project_id}";

                   ICredential auth = new BasicCredentials()
                        .withProjectId(projectId)
                        .withAk(ak)
                        .withSk(sk);

                   DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                         .withCredential(auth)
                         .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                         .build();
                   CreateTableModelRequest request = new CreateTableModelRequest();
                   TableModelVO body = new TableModelVO();
                   List<RelationVO> listbodyRelations = new ArrayList<>();
                   listbodyRelations.add(
                       new RelationVO()
                         .withName("relation_name")
                   );
                   List<TableMappingVO> listbodyMappings = new ArrayList<>();
                   listbodyMappings.add(
                       new TableMappingVO()
                         .withName("mapping_name")
                   );
                   List<SecrecyLevelVO> listAttributesSecrecyLevels = new ArrayList<>();
                   listAttributesSecrecyLevels.add(
                       new SecrecyLevelVO()
                         .withName("secrecy_level_name")
                   );
                   List<TagVO> listAttributesTags = new ArrayList<>();
                   listAttributesTags.add(
                       new TagVO()
                         .withName("tag1")
                   );
                   List<TableModelAttributeVO> listbodyAttributes = new ArrayList<>();
                   listbodyAttributes.add(
                       new TableModelAttributeVO()
                         .withId("0")
                         .withNameEn("col_a")
                         .withNameCh("col_a")
                         .withDescription("")
                         .withDataType("STRING")
                         .withDataTypeExtend("")
                         .withIsPrimaryKey(false)
                         .withIsPartitionKey(false)
                         .withNotNull(false)
                         .withOrdinal(1)
                         .withTags(listAttributesTags)

<!-- PDF page 2552 -->

.withSecrecyLevels(listAttributesSecrecyLevels)
                         .withAlias("")
                         .withSelfDefinedFields()
                         .withCode("")
                   );
                   listbodyAttributes.add(
                       new TableModelAttributeVO()
                         .withId("0")
                         .withNameEn("col_b")
                         .withNameCh("col_b")
                         .withDescription("")
                         .withDataType("STRING")
                         .withDataTypeExtend("")
                         .withIsPrimaryKey(false)
                         .withIsPartitionKey(false)
                         .withNotNull(false)
                         .withOrdinal(2)
                         .withTags()
                         .withAlias("")
                         .withSelfDefinedFields()
                         .withCode("")
                   );
                   List<TagRecordVO> listbodyTags = new ArrayList<>();
                   listbodyTags.add(
                       new TagRecordVO()
                         .withTagId("1208730797675311105")
                         .withBizId("1208730797675311105")
                         .withBizType(TagRecordVO.BizTypeEnum.fromValue("TABLE_MODEL"))
                   );
                   body.withL3Id("");
                   body.withL2Id("");
                   body.withL1Id("958408897973161984");
                   body.withL3("");
                   body.withL2("");
                   body.withL1("tesy");
                   body.withDwType("MRS_HIVE");
                   body.withRelations(listbodyRelations);
                   body.withMappings(listbodyMappings);
                   body.withAttributes(listbodyAttributes);
                   body.withTags(listbodyTags);

              body.withCatalogPath("{"l1Id":"958408897973161984","l2Id":"","l3Id":"","l4Id":"","l5Id":"","l6Id":"","l7Id":""}"
              );
                   body.withBizCatalogId("958408897973161984");
                   body.withDescription("无");
                   body.withLogicTbName("test_create_table_model");
                   body.withDwId("0fafdd43a342436e87e42d7217d26679");
                   body.withTbName("test_create_table_model");
                   body.withOwner("");
                   body.withTableType("HIVE_TABLE");
                   body.withConfigs("{}");
                   body.withDataFormat("Parquet");
                   body.withModelId("1208730797675311104");
                   request.withBody(body);
                   try {
                      CreateTableModelResponse response = client.createTableModel(request);
                      System.out.println(response.toString());
                   } catch (ConnectionException e) {
                      e.printStackTrace();
                   } catch (RequestTimeoutException e) {
                      e.printStackTrace();
                   } catch (ServiceResponseException e) {
                      e.printStackTrace();
                      System.out.println(e.getHttpStatusCode());
                      System.out.println(e.getRequestId());
                      System.out.println(e.getErrorCode());
                      System.out.println(e.getErrorMsg());
                   }

<!-- PDF page 2553 -->

}
              }

## Python
              根据请求参数，创建物理表。
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkdataartsstudio.v1 import *

              if __name__ == "__main__":
                  # The AK and SK used for authentication are hard-coded or stored in plaintext, which has great security
              risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or environment
              variables and decrypted during use to ensure security.
                  # In this example, AK and SK are stored in environment variables for authentication. Before running this
              example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                  ak = os.environ["CLOUD_SDK_AK"]
                  sk = os.environ["CLOUD_SDK_SK"]
                  projectId = "{project_id}"

                  credentials = BasicCredentials(ak, sk, projectId)

                  client = DataArtsStudioClient.new_builder() \
                     .with_credentials(credentials) \
                     .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = CreateTableModelRequest()
                     listRelationsbody = [
                         RelationVO(
                           name="relation_name"
                         )
                     ]
                     listMappingsbody = [
                         TableMappingVO(
                           name="mapping_name"
                         )
                     ]
                     listSecrecyLevelsAttributes = [
                         SecrecyLevelVO(
                           name="secrecy_level_name"
                         )
                     ]
                     listTagsAttributes = [
                         TagVO(
                           name="tag1"
                         )
                     ]
                     listAttributesbody = [
                         TableModelAttributeVO(
                           id="0",
                           name_en="col_a",
                           name_ch="col_a",
                           description="",
                           data_type="STRING",
                           data_type_extend="",
                           is_primary_key=False,
                           is_partition_key=False,
                           not_null=False,
                           ordinal=1,
                           tags=listTagsAttributes,
                           secrecy_levels=listSecrecyLevelsAttributes,
                           alias="",

<!-- PDF page 2554 -->

code=""
                     ),
                     TableModelAttributeVO(
                        id="0",
                        name_en="col_b",
                        name_ch="col_b",
                        description="",
                        data_type="STRING",
                        data_type_extend="",
                        is_primary_key=False,
                        is_partition_key=False,
                        not_null=False,
                        ordinal=2,
                        alias="",
                        code=""
                     )
                   ]
                   listTagsbody = [
                       TagRecordVO(
                          tag_id="1208730797675311105",
                          biz_id="1208730797675311105",
                          biz_type="TABLE_MODEL"
                       )
                   ]
                   request.body = TableModelVO(
                       l3_id="",
                       l2_id="",
                       l1_id="958408897973161984",
                       l3="",
                       l2="",
                       l1="tesy",
                       dw_type="MRS_HIVE",
                       relations=listRelationsbody,
                       mappings=listMappingsbody,
                       attributes=listAttributesbody,
                       tags=listTagsbody,
                       catalog_path="{"l1Id":"958408897973161984","l2Id":"","l3Id":"","l4Id":"","l5Id":"","l6Id":"","l7Id":""}",
                       biz_catalog_id="958408897973161984",
                       description="无",
                       logic_tb_name="test_create_table_model",
                       dw_id="0fafdd43a342436e87e42d7217d26679",
                       tb_name="test_create_table_model",
                       owner="",
                       table_type="HIVE_TABLE",
                       configs="{}",
                       data_format="Parquet",
                       model_id="1208730797675311104"
                   )
                   response = client.create_table_model(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据请求参数，创建物理表。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/region"
              )

<!-- PDF page 2555 -->

func main() {
                 // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great security
              risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or environment
              variables and decrypted during use to ensure security.
                 // In this example, AK and SK are stored in environment variables for authentication. Before running this
              example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                 ak := os.Getenv("CLOUD_SDK_AK")
                 sk := os.Getenv("CLOUD_SDK_SK")
                 projectId := "{project_id}"

                auth := basic.NewCredentialsBuilder().
                  WithAk(ak).
                  WithSk(sk).
                  WithProjectId(projectId).
                  Build()

                client := dataartsstudio.NewDataArtsStudioClient(
                   dataartsstudio.DataArtsStudioClientBuilder().
                      WithRegion(region.ValueOf("<YOUR REGION>")).
                      WithCredential(auth).
                      Build())

                request := &model.CreateTableModelRequest{}
                var listRelationsbody = []model.RelationVo{
                   {
                       Name: "relation_name",
                   },
                }
                var listMappingsbody = []model.TableMappingVo{
                   {
                       Name: "mapping_name",
                   },
                }
                var listSecrecyLevelsAttributes = []model.SecrecyLevelVo{
                   {
                       Name: "secrecy_level_name",
                   },
                }
                var listTagsAttributes = []model.TagVo{
                   {
                       Name: "tag1",
                   },
                }
                idAttributes:= "0"
                descriptionAttributes:= ""
                dataTypeExtendAttributes:= ""
                isPartitionKeyAttributes:= false
                notNullAttributes:= false
                ordinalAttributes:= int32(1)
                aliasAttributes:= ""
                codeAttributes:= ""
                idAttributes1:= "0"
                descriptionAttributes1:= ""
                dataTypeExtendAttributes1:= ""
                isPartitionKeyAttributes1:= false
                notNullAttributes1:= false
                ordinalAttributes1:= int32(2)
                aliasAttributes1:= ""
                codeAttributes1:= ""
                var listAttributesbody = []model.TableModelAttributeVo{
                   {
                       Id: &idAttributes,
                       NameEn: "col_a",
                       NameCh: "col_a",
                       Description: &descriptionAttributes,
                       DataType: "STRING",
                       DataTypeExtend: &dataTypeExtendAttributes,
                       IsPrimaryKey: false,

<!-- PDF page 2556 -->

IsPartitionKey: &isPartitionKeyAttributes,
                        NotNull: &notNullAttributes,
                        Ordinal: &ordinalAttributes,
                        Tags: &listTagsAttributes,
                        SecrecyLevels: &listSecrecyLevelsAttributes,
                        Alias: &aliasAttributes,
                        Code: &codeAttributes,
                   },
                   {
                        Id: &idAttributes1,
                        NameEn: "col_b",
                        NameCh: "col_b",
                        Description: &descriptionAttributes1,
                        DataType: "STRING",
                        DataTypeExtend: &dataTypeExtendAttributes1,
                        IsPrimaryKey: false,
                        IsPartitionKey: &isPartitionKeyAttributes1,
                        NotNull: &notNullAttributes1,
                        Ordinal: &ordinalAttributes1,
                        Alias: &aliasAttributes1,
                        Code: &codeAttributes1,
                    },
                 }
                 bizTypeTags:= model.GetTagRecordVoBizTypeEnum().TABLE_MODEL
                 var listTagsbody = []model.TagRecordVo{
                    {
                        TagId: "1208730797675311105",
                        BizId: "1208730797675311105",
                        BizType: &bizTypeTags,
                    },
                 }
                 l3IdTableModelVo:= ""
                 l2IdTableModelVo:= ""
                 l1IdTableModelVo:= "958408897973161984"
                 l3TableModelVo:= ""
                 l2TableModelVo:= ""
                 l1TableModelVo:= "tesy"
                 catalogPathTableModelVo:=
              "{"l1Id":"958408897973161984","l2Id":"","l3Id":"","l4Id":"","l5Id":"","l6Id":"","l7Id":""}"
                 bizCatalogIdTableModelVo:= "958408897973161984"
                 dwIdTableModelVo:= "0fafdd43a342436e87e42d7217d26679"
                 ownerTableModelVo:= ""
                 tableTypeTableModelVo:= "HIVE_TABLE"
                 configsTableModelVo:= "{}"
                 dataFormatTableModelVo:= "Parquet"
                 request.Body = &model.TableModelVo{
                    L3Id: &l3IdTableModelVo,
                    L2Id: &l2IdTableModelVo,
                    L1Id: &l1IdTableModelVo,
                    L3: &l3TableModelVo,
                    L2: &l2TableModelVo,
                    L1: &l1TableModelVo,
                    DwType: "MRS_HIVE",
                    Relations: &listRelationsbody,
                    Mappings: &listMappingsbody,
                    Attributes: listAttributesbody,
                    Tags: &listTagsbody,
                    CatalogPath: &catalogPathTableModelVo,
                    BizCatalogId: &bizCatalogIdTableModelVo,
                    Description: "无",
                    LogicTbName: "test_create_table_model",
                    DwId: &dwIdTableModelVo,
                    TbName: "test_create_table_model",
                    Owner: &ownerTableModelVo,
                    TableType: &tableTypeTableModelVo,
                    Configs: &configsTableModelVo,
                    DataFormat: &dataFormatTableModelVo,
                    ModelId: "1208730797675311104",
                 }

<!-- PDF page 2557 -->

response, err := client.CreateTableModel(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码            描述

                  200            Success，返回data数据是TableModelVO。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
