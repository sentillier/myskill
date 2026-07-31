---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "汇总表接口"
operation_id: "CreateDesignAggregationLogicTable"
method: "POST"
path: "/v2/{project_id}/design/aggregation-logic-tables"
risk_level: "write"
deprecated: false
source_pages: [2221, 2222, 2223, 2224, 2225, 2226, 2227, 2228, 2229, 2230, 2231, 2232, 2233, 2234, 2235, 2236, 2237, 2238, 2239, 2240, 2241, 2242, 2243, 2244, 2245, 2246, 2247, 2248, 2249, 2250, 2251, 2252, 2253, 2254, 2255, 2256, 2257, 2258, 2259, 2260, 2261, 2262, 2263, 2264]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.19.2 新建汇总表 - CreateDesignAggregationLogicTable

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2221 -->

## 功能介绍
              根据入参，手动创建汇总表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。

<!-- PDF page 2222 -->

●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/aggregation-logic-tables

**表 8-1202 路径参数**

               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 8-1203 请求 Header 参数**

               参数              是否必选            参数类型             描述

               X-Auth-Token    是               String           IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值）
                                                                使用Token认证时必选。

               workspace       是               String           工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               X-Project-Id    否               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。
                                                                多project场景采用AK/SK认证的
                                                                接口请求，则该字段必选。

               Content-Type    否               String           默认值：application/
                                                                json;charset=UTF-8
                                                                可选，有Body体的情况下必
                                                                选，没有Body体则无需填写和
                                                                校验。

**表 8-1204 请求 Body 参数**

               参数              是否必选            参数类型             描述

               id              否               String           汇总表的唯一系统ID，更新时必
                                                                填，创建时不须填写，ID字符
                                                                串。

               tb_name         是               String           汇总表英文名称，对应实际的物
                                                                理表名。

<!-- PDF page 2223 -->

参数             是否必选       参数类型     描述

               tb_logic_nam   是          String   汇总表的中文名，用于展示使
               e                                  用。

               l2_id          否          String   主题域ID，只读，创建和更新时
                                                  无需填写。

               l3_id          是          String   汇总表所属主题的ID，必填，ID
                                                  字符串。

               description    否          String   汇总表描述信息。

               owner          是          String   汇总表的资产责任人。

               secret_type    否          String   密级类型。
                                                  枚举值：
                                                  ● PUBLIC: 公开
                                                  ● SECRET: 秘密
                                                  ● CONFIDENTIAL: 机密
                                                  ● SUPER_SECRET: 绝密

               apply_bg       否          String   适用bg。

               queue_name     否          String   dli数据连接执行sql所需的队
                                                  列，数据连接类型为DLI时必须
                                                  填写。

               dw_id          是          String   汇总表所在的数据连接ID，为
                                                  32位十六进制数字。

               db_name        是          String   汇总表所在的数据库名。

               schema         否          String   汇总表所在的Schema名，DWS
                                                  类型必须填写。

               dw_name        否          String   数据连接名称，只读，创建和更
                                                  新时无需填写。

               status         否          String   实体的发布状态，只读，创建和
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

<!-- PDF page 2224 -->

参数               是否必选       参数类型            描述

               tb_guid          否          String          表发布后，创建的数据目录技术
                                                           资产guid，只读，创建和更新时
                                                           无需填写。

               tb_logic_guid    否          String          表发布后，创建的数据目录业务
                                                           资产guid，只读，创建和更新时
                                                           无需填写。

               dw_type          是          String          数据连接类型，对应表所在的数
                                                           仓类型，取值可以为DWS、
                                                           MRS_HIVE、POSTGRESQL、
                                                           MRS_SPARK、CLICKHOUSE、
                                                           MYSQL、ORACLE和DORIS等。

               l1               否          String          主题域分组中文名，只读，创建
                                                           和更新时无需填写。

               l2               否          String          主题域中文名，只读，创建和更
                                                           新时无需填写。

               l3               否          String          业务对象中文名，只读，创建和
                                                           更新时无需填写。

               approval_info    否          ApprovalVO      审批信息,只读参数。业务对象
                                           object          最近一次的审批信息，包括审批
                                                           的业务详情、审核人信息、审核
                                                           时间等。

               new_biz          否          BizVersionMa    业务版本管理，只读。
                                           nageVO
                                           object

               dimension_gr     否          String          颗粒度ID。
               oup

               time_period      否          AggregationL    汇总表时间周期属性信息。
                                           ogicTableAttr
                                           ibuteVO
                                           object

               table_attribut   否          Array of        汇总表属性信息，依据
               es                          AggregationL    attribute_type判断类型。
                                           ogicTableAttr
                                           ibuteVO
                                           objects

<!-- PDF page 2225 -->

参数               是否必选       参数类型      描述

               distribute       否          String    DISTRIBUTE BY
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

               distribute_col   否          String    DISTRIBUTE BY HASH column.
               umn

               compression      否          String    DWS数据压缩等级，列压缩等
                                                     级为no/low/middle/high，行压
                                                     缩等级为no/yes。
                                                     枚举值：
                                                     ● "NO": 不压缩
                                                     ● "YES": 压缩
                                                     ● "LOW": 低等级压缩
                                                     ● "MIDDLE": 中等级压缩
                                                     ● "HIGH": 高等级压缩

               obs_location     否          String    外表路径。

               pre_combine_f 否             String    版本字段。
               ield

               table_type       否          String    表类型。
                                                     枚举值：
                                                     ● TABLE_MODEL: 关系模型
                                                       （逻辑模型/物理模型）
                                                     ● AGGREGATION_LOGIC_TAB
                                                       LE: 汇总表
                                                     ● FACT_LOGIC_TABLE: 事实表
                                                     ● DIMENSION_LOGIC_TABLE:
                                                       维度表

               dlf_task_id      否          String    DLF作业ID。

               quality_id       否          String    质量ID，ID字符串。

               partition_conf   否          String    分区表达式。

               dirty_out_swit   否          Boolean   异常数据输出开关。
               ch

<!-- PDF page 2226 -->

参数                是否必选       参数类型            描述

               dirty_out_dat     否          String          异常数据输出库。
               abase

               dirty_out_pref    否          String          异常表前缀。
               ix

               dirty_out_suffi   否          String          异常表后缀。
               x

               alias             否          String          别名。

               configs           否          String          其他配置。

               self_defined_fi   否          Array of        自定义项。
               elds                         SelfDefinedFi
                                            eldVO objects

               api_id            否          String          API ID。

               sql               否          String          汇总表绑定的SQL。

               model_id          否          String          所属模型ID，ID字符串。

               model             否          WorkspaceV      模型信息。
                                            O object

**表 8-1205 ApprovalVO**
               参数                是否必选       参数类型            描述

               id                否          String          审批单ID，ID字符串。

               tenant_id         否          String          项目ID，获取方式参考接口路径
                                                            参数“project_id”。

               name_ch           否          String          业务中文名。

               name_en           否          String          业务英文名。

               biz_id            否          String          业务ID，ID字符串。

<!-- PDF page 2227 -->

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

<!-- PDF page 2228 -->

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

<!-- PDF page 2229 -->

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

<!-- PDF page 2230 -->

**表 8-1206 BizVersionManageVO**
               参数           是否必选            参数类型     描述

               id           否               String   ID信息，ID字符串。

<!-- PDF page 2231 -->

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

<!-- PDF page 2232 -->

参数         是否必选       参数类型     描述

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

               biz_id     否          String   业务ID，ID字符串。

               biz_info   否          String   业务对象信息。

<!-- PDF page 2233 -->

参数              是否必选         参数类型          描述

               status          否            String        实体的发布状态，只读，创建和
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

**表 8-1207 AggregationLogicTableAttributeVO**
               参数              是否必选         参数类型          描述

               id              否            String        编码，ID字符串。

               aggregation_l   否            String        所属汇总表ID，ID字符串。
               ogic_table_id

               ordinal         否            Integer       序号。

               name_en         是            String        字段名。

               name_ch         是            String        业务属性。

<!-- PDF page 2234 -->

参数               是否必选       参数类型     描述

               attribute_type   否          String   业务实体类型。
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

<!-- PDF page 2235 -->

参数               是否必选       参数类型      描述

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

               is_primary_ke    是          Boolean   是否主键。
               y

               is_partition_k   是          Boolean   是否分区键。
               ey

               not_null         否          Boolean   是否不为空。

               description      否          String    描述。

               data_type        是          String    字段类型。
                                                     枚举值：
                                                     ● BIGINT: 长整型
                                                     ● STRING: 字符类型
                                                     ● DATE: 日期类型

<!-- PDF page 2236 -->

参数              是否必选         参数类型      描述

               data_type_ext   否            String    数据类型扩展字段。
               end

               ref_id          否            String    属性关联对象的id

               stand_row_id    否            String    关联的数据标准的ID，ID字符
                                                      串。

               alias           否            String    别名。

**表 8-1208 SelfDefinedFieldVO**
               参数              是否必选         参数类型      描述

               fd_name_ch      否            String    自定义项中文名。

               fd_name_en      否            String    自定义项英文名。

               not_null        否            Boolean   是否必填。

               fd_value        否            String    属性值。

**表 8-1209 WorkspaceVO**
               参数              是否必选         参数类型      描述

               id              否            String    编号，ID字符串。

               name            是            String    工作区名字。

               description     否            String    描述。

               is_physical     否            Boolean   是否为物理表。

               frequent        否            Boolean   是否为常用。

               top             否            Boolean   分层治理。

               level           否            String    数据治理分层。
                                                      枚举值：
                                                      ● SDI: 贴源数据层
                                                      ● DWI: 数据整合层
                                                      ● DWR: 数据报告层
                                                      ● DM: 数据集市层

<!-- PDF page 2237 -->

参数               是否必选              参数类型            描述

               dw_type          否                 String          数据连接类型，对应表所在的数
                                                                  仓类型，取值可以为DWS、
                                                                  MRS_HIVE、POSTGRESQL、
                                                                  MRS_SPARK、CLICKHOUSE、
                                                                  MYSQL、ORACLE和DORIS等。

               create_by        否                 String          创建人。

               update_by        否                 String          更新人。

               type             是                 String          工作区类型枚举。
                                                                  枚举值：
                                                                  ● THIRD_NF: 关系建模
                                                                  ● DIMENSION: 维度建模

               biz_catalog_id   否                 String          关联的业务分层的ID列表
               s                                                  {"l1Ids":[],"l2Ids":[],"l3Ids":
                                                                  []}。

               databases        否                 Array of        数据库名称数组。
                                                  strings

               table_model_     否                 String          模型校验前缀，长度不超过
               prefix                                             100，数字字母下划线组成，字
                                                                  母开头

## 响应参数
              状态码：200

**表 8-1210 响应 Body 参数**
               参数                   参数类型                     描述

               data                 data object              返回数据。

**表 8-1211 data**
               参数                   参数类型                     描述

               value                AggregationLogi          返回的数据信息。
                                    cTableVO object

<!-- PDF page 2238 -->

**表 8-1212 AggregationLogicTableVO**
               参数                参数类型            描述

               id                String          汇总表的唯一系统ID，更新时必填，创
                                                 建时不须填写，ID字符串。

               tb_name           String          汇总表英文名称，对应实际的物理表
                                                 名。

               tb_logic_name     String          汇总表的中文名，用于展示使用。

               l1_id             String          主题域分组ID，只读，创建和更新时无
                                                 需填写，ID字符串。

               l2_id             String          主题域ID，只读，创建和更新时无需填
                                                 写。

               l3_id             String          汇总表所属主题的ID，必填，ID字符
                                                 串。

               description       String          汇总表描述信息。

               owner             String          汇总表的资产责任人。

               secret_type       String          密级类型。
                                                 枚举值：
                                                 ● PUBLIC: 公开
                                                 ● SECRET: 秘密
                                                 ● CONFIDENTIAL: 机密
                                                 ● SUPER_SECRET: 绝密

               apply_bg          String          适用bg。

               create_by         String          汇总表的创建人，只读，创建和更新时
                                                 无需填写。

               queue_name        String          dli数据连接执行sql所需的队列，数据连
                                                 接类型为DLI时必须填写。

               dw_id             String          汇总表所在的数据连接ID，为32位十六
                                                 进制数字。

               db_name           String          汇总表所在的数据库名。

               tb_id             String          汇总表创建的表ID，是服务内部ID，只
                                                 读，创建和更新时无需填写

               schema            String          汇总表所在的Schema名，DWS类型必须
                                                 填写。

               dw_name           String          数据连接名称，只读，创建和更新时无
                                                 需填写。

<!-- PDF page 2239 -->

参数                参数类型              描述

               status            String            实体的发布状态，只读，创建和更新时
                                                   无需填写。
                                                   枚举值：
                                                   ● DRAFT: 草稿
                                                   ● PUBLISH_DEVELOPING: 发布待审核
                                                   ● PUBLISHED: 已发布
                                                   ● OFFLINE_DEVELOPING: 下线待审核
                                                   ● OFFLINE: 已下线
                                                   ● REJECT: 已驳回

               tb_guid           String            表发布后，创建的数据目录技术资产
                                                   guid，只读，创建和更新时无需填写。

               tb_logic_guid     String            表发布后，创建的数据目录业务资产
                                                   guid，只读，创建和更新时无需填写。

               dw_type           String            数据连接类型，对应表所在的数仓类
                                                   型，取值可以为DWS、MRS_HIVE、
                                                   POSTGRESQL、MRS_SPARK、
                                                   CLICKHOUSE、MYSQL、ORACLE和
                                                   DORIS等。

               l1                String            主题域分组中文名，只读，创建和更新
                                                   时无需填写。

               l2                String            主题域中文名，只读，创建和更新时无
                                                   需填写。

               l3                String            业务对象中文名，只读，创建和更新时
                                                   无需填写。

               create_time       String            创建时间，只读，创建和更新时无需填
                                                   写。

               update_time       String            更新时间，只读，创建和更新时无需填
                                                   写。

               approval_info     ApprovalVO        审批信息,只读参数。业务对象最近一次
                                 object            的审批信息，包括审批的业务详情、审
                                                   核人信息、审核时间等。

               new_biz           BizVersionManag   业务版本管理，只读。
                                 eVO object

               dimension_group   String            颗粒度ID。

               group_name        String            颗粒度名称，只读。

               group_code        String            颗粒度编码，只读。

<!-- PDF page 2240 -->

参数                  参数类型               描述

               time_period         AggregationLogi    汇总表时间周期属性信息。
                                   cTableAttributeV
                                   O object

               table_attributes    Array of           汇总表属性信息，依据attribute_type判
                                   AggregationLogi    断类型。
                                   cTableAttributeV
                                   O objects

               physical_table      String             生产环境创建表状态，只读。

               dev_physical_tabl   String             开发环境创建表状态，只读。
               e

               technical_asset     String             技术资产同步状态，只读。

               business_asset      String             业务资产同步状态，只读。

               meta_data_link      String             资产关联状态，只读。

               data_quality        String             质量作业状态，只读。

               dlf_task            String             数据开发作业状态，只读。

               publish_to_dlm      String             DLM API生成状态，只读。

               summary_status      String             同步整体状态，只读。

               distribute          String             DISTRIBUTE BY [HASH(column)|
                                                      REPLICATION]。
                                                      枚举值：
                                                      ● HASH: 对指定的列进行Hash，通过
                                                        映射，把数据分布到指定DN
                                                      ● REPLICATION: 表的每一行存在所有
                                                        数据节点（DN）中，即每个数据节点
                                                        都有完整的表数据

               distribute_column   String             DISTRIBUTE BY HASH column.

               compression         String             DWS数据压缩等级，列压缩等级为
                                                      no/low/middle/high，行压缩等级为no/
                                                      yes。
                                                      枚举值：
                                                      ● "NO": 不压缩
                                                      ● "YES": 压缩
                                                      ● "LOW": 低等级压缩
                                                      ● "MIDDLE": 中等级压缩
                                                      ● "HIGH": 高等级压缩

               obs_location        String             外表路径。

               pre_combine_field   String             版本字段。

<!-- PDF page 2241 -->

参数                    参数类型               描述

               table_type            String             表类型。
                                                        枚举值：
                                                        ● TABLE_MODEL: 关系模型（逻辑模
                                                          型/物理模型）
                                                        ● AGGREGATION_LOGIC_TABLE: 汇总
                                                          表
                                                        ● FACT_LOGIC_TABLE: 事实表
                                                        ● DIMENSION_LOGIC_TABLE: 维度表

               dlf_task_id           String             DLF作业ID。

               quality_id            String             质量ID，ID字符串。

               quality_id_extend     String             质量id，扩展字段。

               reversed              Boolean            是否是逆向的，只读。

               table_version         Integer            为2时，表示汇总表是汇总生成的，只
                                                        读。

               partition_conf        String             分区表达式。

               dirty_out_switch      Boolean            异常数据输出开关。

               dirty_out_databas     String             异常数据输出库。
               e

               dirty_out_prefix      String             异常表前缀。

               dirty_out_suffix      String             异常表后缀。

               alias                 String             别名。

               configs               String             其他配置。

               self_defined_fields   Array of           自定义项。
                                     SelfDefinedField
                                     VO objects

               api_id                String             API ID。

               sql                   String             汇总表绑定的SQL。

               dev_version           String             开发环境版本，只读，ID字符串。

               prod_version          String             生产环境版本，只读，ID字符串。

               dev_version_name      String             开发环境版本名称，只读。

               prod_version_nam      String             生产环境版本名称，只读。
               e

<!-- PDF page 2242 -->

参数               参数类型          描述

               env_type         String        开发生产环境类型。
                                              枚举值：
                                              ● INVALID_TYPE: 无效环境
                                              ● DEV_TYPE: 开发环境
                                              ● PROD_TYPE: 生产环境
                                              ● DEV_PROD_TYPE: 开发生产环境

               model_id         String        所属模型ID，ID字符串。

               model            WorkspaceVO   模型信息。
                                object

**表 8-1213 ApprovalVO**
               参数               参数类型          描述

               id               String        审批单ID，ID字符串。

               tenant_id        String        项目ID，获取方式参考接口路径参数
                                              “project_id”。

               name_ch          String        业务中文名。

               name_en          String        业务英文名。

               biz_id           String        业务ID，ID字符串。

<!-- PDF page 2243 -->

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

<!-- PDF page 2244 -->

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

<!-- PDF page 2245 -->

参数                  参数类型             描述

               create_by           String           创建者。

               l1                  String           主题域分组中文名，只读，创建和更新
                                                    时无需填写。

               l2                  String           主题域中文名，只读，创建和更新时无
                                                    需填写。

               l3                  String           业务对象中文名，只读，创建和更新时
                                                    无需填写。

               approval_time       String           审核时间。

               approver            String           审核人。

               email               String           审核人邮箱。

               msg                 String           审核信息。

               directory_path      String           目录树。

**表 8-1214 AggregationLogicTableAttributeVO**
               参数                  参数类型             描述

               id                  String           编码，ID字符串。

               aggregation_logic   String           所属汇总表ID，ID字符串。
               _table_id

               ordinal             Integer          序号。

               name_en             String           字段名。

               name_ch             String           业务属性。

<!-- PDF page 2246 -->

参数               参数类型       描述

               attribute_type   String     业务实体类型。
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

<!-- PDF page 2247 -->

参数                 参数类型             描述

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

               is_primary_key     Boolean          是否主键。

               is_partition_key   Boolean          是否分区键。

               secrecy_levels     Array of         密级
                                  SecrecyLevelVO
                                  objects

               not_null           Boolean          是否不为空。

               description        String           描述。

               data_type          String           字段类型。
                                                   枚举值：
                                                   ● BIGINT: 长整型
                                                   ● STRING: 字符类型
                                                   ● DATE: 日期类型

               domain_type        String           字段类型所属域。
                                                   枚举值：
                                                   ● NUMBER: 数字类型
                                                   ● STRING: 字符类型
                                                   ● DATETIME: 日期类型
                                                   ● BLOB: 大对象(BLOB)
                                                   ● OTHER: 其它类型

               data_type_extend   String           数据类型扩展字段。

               ref_id             String           属性关联对象的id

               ref_name_ch        String           属性关联对象的中文名

<!-- PDF page 2248 -->

参数                参数类型              描述

               ref_name_en       String            属性关联对象的英文名

               stand_row_id      String            关联的数据标准的ID，ID字符串。

               stand_row_name    String            关联的数据标准名称，只读。

               quality_infos     Array of          质量信息，只读。
                                 QualityInfoVO
                                 objects

               alias             String            别名。

**表 8-1215 SecrecyLevelVO**
               参数                参数类型              描述

               id                String            密级ID，ID字符串。

               uuid              String            数据安全主键。

               name              String            密级名。

               slevel            Integer           密级等级。

               description       String            密级描述。

               create_by         String            创建人。

               update_by         String            更新人。

               create_time       String            创建时间，只读，格式遵循RFC3339，
                                                   精确到秒，UTC时区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               update_time       String            更新时间，只读，格式遵循RFC3339，
                                                   精确到秒，UTC时区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               new_biz           BizVersionManag   业务版本管理，只读。
                                 eVO object

**表 8-1216 BizVersionManageVO**
               参数                参数类型              描述

               id                String            ID信息，ID字符串。

<!-- PDF page 2249 -->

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

<!-- PDF page 2250 -->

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

<!-- PDF page 2251 -->

**表 8-1217 QualityInfoVO**
               参数                参数类型      描述

               id                String    编码ID，ID字符串。

               table_id          String    表ID，只读，ID字符串。

               attr_id           String    属性ID，只读，ID字符串。

<!-- PDF page 2252 -->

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

<!-- PDF page 2253 -->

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

<!-- PDF page 2254 -->

**表 8-1218 SelfDefinedFieldVO**

               参数                参数类型       描述

               fd_name_ch        String     自定义项中文名。

               fd_name_en        String     自定义项英文名。

               not_null          Boolean    是否必填。

               fd_value          String     属性值。

**表 8-1219 WorkspaceVO**

               参数                参数类型       描述

               id                String     编号，ID字符串。

               name              String     工作区名字。

               description       String     描述。

               is_physical       Boolean    是否为物理表。

               frequent          Boolean    是否为常用。

               top               Boolean    分层治理。

               level             String     数据治理分层。
                                            枚举值：
                                            ● SDI: 贴源数据层
                                            ● DWI: 数据整合层
                                            ● DWR: 数据报告层
                                            ● DM: 数据集市层

               dw_type           String     数据连接类型，对应表所在的数仓类
                                            型，取值可以为DWS、MRS_HIVE、
                                            POSTGRESQL、MRS_SPARK、
                                            CLICKHOUSE、MYSQL、ORACLE和
                                            DORIS等。

               create_time       String     创建时间，只读，格式遵循RFC3339，
                                            精确到秒，UTC时区，即yyyy-mm-
                                            ddTHH:MM:SSZ，如
                                            1970-01-01T00:00:00Z。

               update_time       String     更新时间，只读，格式遵循RFC3339，
                                            精确到秒，UTC时区，即yyyy-mm-
                                            ddTHH:MM:SSZ，如
                                            1970-01-01T00:00:00Z。

               create_by         String     创建人。

               update_by         String     更新人。

<!-- PDF page 2255 -->

参数                  参数类型               描述

               type                String             工作区类型枚举。
                                                      枚举值：
                                                      ● THIRD_NF: 关系建模
                                                      ● DIMENSION: 维度建模

               biz_catalog_ids     String             关联的业务分层的ID列表 {"l1Ids":
                                                      [],"l2Ids":[],"l3Ids":[]}。

               databases           Array of strings   数据库名称数组。

               table_model_prefi   String             模型校验前缀，长度不超过100，数字字
               x                                      母下划线组成，字母开头

              状态码：400

**表 8-1220 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：401

**表 8-1221 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

               data                Object             返回的数据信息。

              状态码：403

**表 8-1222 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

<!-- PDF page 2256 -->

参数                         参数类型                       描述

                  data                       Object                     返回的数据信息。

## 请求示例
              根据入参，手动创建汇总表。
              POST https://{endpoint}/v2/{project_id}/design/aggregation-logic-tables

              {
                  "tb_name" : "test_create_aggregation_logic_table",
                  "tb_logic_name" : "test_create_aggregation_logic_table",
                  "alias" : "",
                  "dimension_group" : "0",
                  "secret_type" : "PUBLIC",
                  "apply_bg" : "",
                  "l3_id" : "1105525024175058944",
                  "description" : "无",
                  "owner" : "autotest_tics",
                  "dw_type" : "DWS",
                  "dw_id" : "8259af52bd294f98920ebce75a426391",
                  "db_name" : "bi",
                  "schema" : "",
                  "queue_name" : "default",
                  "self_defined_fields" : [ {
                    "fd_name_ch" : "aaa",
                    "fd_name_en" : "aaa",
                    "not_null" : false,
                    "fd_value" : ""
                  } ],
                  "configs" : "{}",
                  "table_type" : "MANAGED",
                  "obs_location" : "",
                  "table_attributes" : [ {
                    "id" : null,
                    "name_ch" : "col_aa",
                    "name_en" : "col_aa",
                    "ordinal" : 1,
                    "is_primary_key" : false,
                    "is_partition_key" : false,
                    "not_null" : false,
                    "description" : "",
                    "data_type" : "BIGINT",
                    "data_type_extend" : "",
                    "stand_row_id" : null,
                    "stand_row_name" : null,
                    "ref_id" : null,
                    "ref_name_ch" : null,
                    "secrecy_levels" : [ {
                      "name" : "secrecy_level_name"
                    }]
                  } ],
                  "id" : 0,
                  "sql" : ""
              }

## 响应示例
              状态码：200
              Success，返回data数据是AggregationLogicTableVO
              {
                  "data" : {

<!-- PDF page 2257 -->

"value" : {
                 "id" : "1227937502401331200",
                 "tb_name" : "test_create_aggregation_logic_table",
                 "tb_logic_name" : "test_create_aggregation_logic_table",
                 "l1_id" : null,
                 "l2_id" : null,
                 "l3_id" : "1105525024175058944",
                 "description" : "无",
                 "owner" : "autotest_tics",
                 "create_by" : "test_user",
                 "queue_name" : "default",
                 "dw_id" : "8259af52bd294f98920ebce75a426391",
                 "db_name" : "bi",
                 "tb_id" : null,
                 "schema" : "",
                 "dw_name" : null,
                 "status" : "DRAFT",
                 "tb_guid" : null,
                 "tb_logic_guid" : null,
                 "dw_type" : "DWS",
                 "l1" : null,
                 "l2" : null,
                 "l3" : null,
                 "create_time" : "2024-04-11T11:05:14.548+08:00",
                 "update_time" : "2024-04-11T11:05:14.548+08:00",
                 "approval_info" : null,
                 "new_biz" : null,
                 "dimension_group" : "0",
                 "group_name" : null,
                 "group_code" : null,
                 "time_period" : null,
                 "table_attributes" : [ {
                   "id" : null,
                   "aggregation_logic_table_id" : null,
                   "ordinal" : 1,
                   "name_en" : "col_aa",
                   "name_ch" : "col_aa",
                   "attribute_type" : null,
                   "is_primary_key" : false,
                   "is_partition_key" : false,
                   "not_null" : false,
                   "secrecy_levels" : null,
                   "description" : "",
                   "data_type" : "BIGINT",
                   "domain_type" : "NUMBER",
                   "data_type_extend" : "",
                   "ref_id" : null,
                   "ref_name_ch" : null,
                   "ref_name_en" : null,
                   "stand_row_id" : null,
                   "stand_row_name" : null,
                   "quality_infos" : null,
                   "alias" : null
                 }, {
                   "id" : null,
                   "aggregation_logic_table_id" : null,
                   "ordinal" : 2,
                   "name_en" : "col_bb",
                   "name_ch" : "col_bb",
                   "attribute_type" : null,
                   "is_primary_key" : false,
                   "is_partition_key" : false,
                   "not_null" : false,
                   "secrecy_levels" : null,
                   "description" : "",
                   "data_type" : "BIGINT",
                   "domain_type" : "NUMBER",
                   "data_type_extend" : "",
                   "ref_id" : null,

<!-- PDF page 2258 -->

"ref_name_ch" : null,
                            "ref_name_en" : null,
                            "stand_row_id" : null,
                            "stand_row_name" : null,
                            "quality_infos" : null,
                            "alias" : null
                          } ],
                          "physical_table" : null,
                          "dev_physical_table" : null,
                          "technical_asset" : null,
                          "business_asset" : null,
                          "meta_data_link" : null,
                          "data_quality" : null,
                          "dlf_task" : null,
                          "publish_to_dlm" : null,
                          "summary_status" : null,
                          "distribute" : null,
                          "distribute_column" : null,
                          "compression" : null,
                          "obs_location" : null,
                          "pre_combine_field" : null,
                          "table_type" : "MANAGED",
                          "dlf_task_id" : null,
                          "quality_id" : null,
                          "reversed" : false,
                          "table_version" : 0,
                          "partition_conf" : null,
                          "dirty_out_switch" : false,
                          "dirty_out_database" : "",
                          "dirty_out_prefix" : "",
                          "dirty_out_suffix" : "",
                          "alias" : "",
                          "configs" : "{}",
                          "self_defined_fields" : [ {
                            "fd_name_ch" : "aaa",
                            "fd_name_en" : "aaa",
                            "not_null" : false,
                            "fd_value" : ""
                          } ],
                          "api_id" : null,
                          "dev_version" : null,
                          "prod_version" : null,
                          "dev_version_name" : null,
                          "prod_version_name" : null,
                          "env_type" : null,
                          "sql" : ""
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

<!-- PDF page 2259 -->

Forbidden
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              根据入参，手动创建汇总表。
              package com.huaweicloud.sdk.test;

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

              public class CreateDesignAggregationLogicTableSolution {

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
                   CreateDesignAggregationLogicTableRequest request = new
              CreateDesignAggregationLogicTableRequest();
                   AggregationLogicTableVO body = new AggregationLogicTableVO();
                   List<SelfDefinedFieldVO> listbodySelfDefinedFields = new ArrayList<>();
                   listbodySelfDefinedFields.add(
                       new SelfDefinedFieldVO()
                         .withFdNameCh("aaa")
                         .withFdNameEn("aaa")
                         .withNotNull(false)
                         .withFdValue("")
                   );
                   List<SecrecyLevelVO> listTableAttributesSecrecyLevels = new ArrayList<>();
                   listTableAttributesSecrecyLevels.add(
                       new SecrecyLevelVO()
                         .withName("secrecy_level_name")
                   );
                   List<AggregationLogicTableAttributeVO> listbodyTableAttributes = new ArrayList<>();

<!-- PDF page 2260 -->

listbodyTableAttributes.add(
                        new AggregationLogicTableAttributeVO()
                           .withOrdinal(1)
                           .withNameEn("col_aa")
                           .withNameCh("col_aa")
                           .withIsPrimaryKey(false)
                           .withIsPartitionKey(false)
                           .withSecrecyLevels(listTableAttributesSecrecyLevels)
                           .withNotNull(false)
                           .withDescription("")
                           .withDataType("BIGINT")
                           .withDataTypeExtend("")
                    );
                    body.withSql("");
                    body.withSelfDefinedFields(listbodySelfDefinedFields);
                    body.withConfigs("{}");
                    body.withAlias("");
                    body.withTableType("MANAGED");
                    body.withObsLocation("");
                    body.withTableAttributes(listbodyTableAttributes);
                    body.withDimensionGroup("0");
                    body.withDwType("DWS");
                    body.withSchema("");
                    body.withDbName("bi");
                    body.withDwId("8259af52bd294f98920ebce75a426391");
                    body.withQueueName("default");
                    body.withApplyBg(AggregationLogicTableVO.ApplyBgEnum.fromValue(""));
                    body.withSecretType(AggregationLogicTableVO.SecretTypeEnum.fromValue("PUBLIC"));
                    body.withOwner("autotest_tics");
                    body.withDescription("无");
                    body.withL3Id("1105525024175058944");
                    body.withTbLogicName("test_create_aggregation_logic_table");
                    body.withTbName("test_create_aggregation_logic_table");
                    body.withId("0");
                    request.withBody(body);
                    try {
                        CreateDesignAggregationLogicTableResponse response =
              client.createDesignAggregationLogicTable(request);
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
                 }
              }

## Python
              根据入参，手动创建汇总表。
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

<!-- PDF page 2261 -->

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
                   request = CreateDesignAggregationLogicTableRequest()
                   listSelfDefinedFieldsbody = [
                       SelfDefinedFieldVO(
                          fd_name_ch="aaa",
                          fd_name_en="aaa",
                          not_null=False,
                          fd_value=""
                       )
                   ]
                   listSecrecyLevelsTableAttributes = [
                       SecrecyLevelVO(
                          name="secrecy_level_name"
                       )
                   ]
                   listTableAttributesbody = [
                       AggregationLogicTableAttributeVO(
                          ordinal=1,
                          name_en="col_aa",
                          name_ch="col_aa",
                          is_primary_key=False,
                          is_partition_key=False,
                          secrecy_levels=listSecrecyLevelsTableAttributes,
                          not_null=False,
                          description="",
                          data_type="BIGINT",
                          data_type_extend=""
                       )
                   ]
                   request.body = AggregationLogicTableVO(
                       sql="",
                       self_defined_fields=listSelfDefinedFieldsbody,
                       configs="{}",
                       alias="",
                       table_type="MANAGED",
                       obs_location="",
                       table_attributes=listTableAttributesbody,
                       dimension_group="0",
                       dw_type="DWS",
                       schema="",
                       db_name="bi",
                       dw_id="8259af52bd294f98920ebce75a426391",
                       queue_name="default",
                       apply_bg="",
                       secret_type="PUBLIC",
                       owner="autotest_tics",
                       description="无",
                       l3_id="1105525024175058944",
                       tb_logic_name="test_create_aggregation_logic_table",
                       tb_name="test_create_aggregation_logic_table",
                       id="0"
                   )
                   response = client.create_design_aggregation_logic_table(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)

<!-- PDF page 2262 -->

print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据入参，手动创建汇总表。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/region"
              )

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

                request := &model.CreateDesignAggregationLogicTableRequest{}
                fdNameChSelfDefinedFields:= "aaa"
                fdNameEnSelfDefinedFields:= "aaa"
                notNullSelfDefinedFields:= false
                fdValueSelfDefinedFields:= ""
                var listSelfDefinedFieldsbody = []model.SelfDefinedFieldVo{
                   {
                       FdNameCh: &fdNameChSelfDefinedFields,
                       FdNameEn: &fdNameEnSelfDefinedFields,
                       NotNull: &notNullSelfDefinedFields,
                       FdValue: &fdValueSelfDefinedFields,
                   },
                }
                var listSecrecyLevelsTableAttributes = []model.SecrecyLevelVo{
                   {
                       Name: "secrecy_level_name",
                   },
                }
                ordinalTableAttributes:= int32(1)
                notNullTableAttributes:= false
                descriptionTableAttributes:= ""
                dataTypeExtendTableAttributes:= ""
                var listTableAttributesbody = []model.AggregationLogicTableAttributeVo{
                   {
                       Ordinal: &ordinalTableAttributes,
                       NameEn: "col_aa",
                       NameCh: "col_aa",
                       IsPrimaryKey: false,
                       IsPartitionKey: false,

<!-- PDF page 2263 -->

SecrecyLevels: &listSecrecyLevelsTableAttributes,
                        NotNull: &notNullTableAttributes,
                        Description: &descriptionTableAttributes,
                        DataType: "BIGINT",
                        DataTypeExtend: &dataTypeExtendTableAttributes,
                      },
                  }
                  sqlAggregationLogicTableVo:= ""
                  configsAggregationLogicTableVo:= "{}"
                  aliasAggregationLogicTableVo:= ""
                  tableTypeAggregationLogicTableVo:= "MANAGED"
                  obsLocationAggregationLogicTableVo:= ""
                  dimensionGroupAggregationLogicTableVo:= "0"
                  schemaAggregationLogicTableVo:= ""
                  queueNameAggregationLogicTableVo:= "default"
                  applyBgApplyBg:= model.GetApplyBgEnumApplyBgEnum().EMPTY
                  secretTypeSecretType:= model.GetSecretTypeEnumSecretTypeEnum().PUBLIC
                  descriptionAggregationLogicTableVo:= "无"
                  idAggregationLogicTableVo:= "0"
                  request.Body = &model.AggregationLogicTableVo{
                      Sql: &sqlAggregationLogicTableVo,
                      SelfDefinedFields: &listSelfDefinedFieldsbody,
                      Configs: &configsAggregationLogicTableVo,
                      Alias: &aliasAggregationLogicTableVo,
                      TableType: &tableTypeAggregationLogicTableVo,
                      ObsLocation: &obsLocationAggregationLogicTableVo,
                      TableAttributes: &listTableAttributesbody,
                      DimensionGroup: &dimensionGroupAggregationLogicTableVo,
                      DwType: "DWS",
                      Schema: &schemaAggregationLogicTableVo,
                      DbName: "bi",
                      DwId: "8259af52bd294f98920ebce75a426391",
                      QueueName: &queueNameAggregationLogicTableVo,
                      ApplyBg: &applyBgApplyBg,
                      SecretType: &secretTypeSecretType,
                      Owner: "autotest_tics",
                      Description: &descriptionAggregationLogicTableVo,
                      L3Id: "1105525024175058944",
                      TbLogicName: "test_create_aggregation_logic_table",
                      TbName: "test_create_aggregation_logic_table",
                      Id: &idAggregationLogicTableVo,
                  }
                  response, err := client.CreateDesignAggregationLogicTable(request)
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

                  200            Success，返回data数据是AggregationLogicTableVO

                  400            BadRequest

                  401            Unauthorized

<!-- PDF page 2264 -->

状态码          描述

               403          Forbidden
