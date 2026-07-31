---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "维度接口"
operation_id: "CreateDesignDimension"
method: "POST"
path: "/v2/{project_id}/design/dimensions"
risk_level: "write"
deprecated: false
source_pages: [1821, 1822, 1823, 1824, 1825, 1826, 1827, 1828, 1829, 1830, 1831, 1832, 1833, 1834, 1835, 1836, 1837, 1838, 1839, 1840, 1841, 1842, 1843, 1844, 1845, 1846, 1847, 1848, 1849, 1850, 1851, 1852, 1853, 1854, 1855, 1856, 1857, 1858, 1859, 1860, 1861, 1862, 1863, 1864, 1865, 1866]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.15.2 新建维度 - CreateDesignDimension

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1821 -->

## 功能介绍
              根据参数新建维度。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/dimensions

**表 8-884 路径参数**

               参数              是否必选           参数类型      描述

               project_id      是              String    项目ID，获取方法请参见项目ID
                                                        和账号ID。

<!-- PDF page 1822 -->

## 请求参数

**表 8-885 请求 Header 参数**
               参数             是否必选       参数类型     描述

               X-Auth-Token   是          String   IAM Token，通过调用IAM服务
                                                  获取用户Token接口获取（响应
                                                  消息头中X-Subject-Token的
                                                  值）
                                                  使用Token认证时必选。

               workspace      是          String   工作空间ID，获取方法请参见实
                                                  例ID和工作空间ID。

               X-Project-Id   否          String   项目ID，获取方法请参见项目ID
                                                  和账号ID。
                                                  多project场景采用AK/SK认证的
                                                  接口请求，则该字段必选。

               Content-Type   否          String   默认值：application/
                                                  json;charset=UTF-8
                                                  可选，有Body体的情况下必
                                                  选，没有Body体则无需填写和
                                                  校验。

**表 8-886 请求 Body 参数**
               参数             是否必选       参数类型     描述

               id             否          String   编码（新建时只读，更新时必
                                                  填），ID字符串。

               name_en        是          String   维度英文名称。

               dimension_ty   是          String   维度类型（更新时只能由普通维
               pe                                 度改为层级维度，其余场景都不
                                                  允许修改）。
                                                  枚举值：
                                                  ● COMMON: 普通维度
                                                  ● LOOKUP: 码表维度
                                                  ● HIERARCHIES: 层级维度

               name_ch        是          String   维度名称。

               description    是          String   描述。

               create_by      否          String   创建人。

               update_by      否          String   更新人。

<!-- PDF page 1823 -->

参数              是否必选       参数类型           描述

               code_table_id   否          String         引用码表ID（新建/更新“码表
                                                         维度”时必填），ID字符串。

               l2_id           否          String         主题域ID。

               l3_id           是          String         业务对象ID，ID字符串。

               hierarchies     否          Array of       层级属性。
                                          DimensionHi
                                          erarchiesVO
                                          objects

               status          否          String         实体的发布状态，只读，创建和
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

               approval_info   否          ApprovalVO     审批信息,只读参数。业务对象
                                          object         最近一次的审批信息，包括审批
                                                         的业务详情、审核人信息、审核
                                                         时间等。

               l1              否          String         主题域分组中文名，只读，创建
                                                         和更新时无需填写。

               l2              否          String         主题域中文名，只读，创建和更
                                                         新时无需填写。

               l3              否          String         业务对象中文名，只读，创建和
                                                         更新时无需填写。

               attributes      是          Array of       维度属性信息。
                                          DimensionAt
                                          tributeVO
                                          objects

               mappings        否          Array of       表映射信息。
                                          TableMappin
                                          gVO objects

               datasource      是          BizDatasourc   数据源信息，新建/更新时必
                                          eRelationVO    填。
                                          object

<!-- PDF page 1824 -->

参数                是否必选          参数类型            描述

               owner             是             String          资产责任人，新建/更新时必
                                                               填。

               obs_location      否             String          外表路径

               table_type        否             String          表类型。
                                                               枚举值：
                                                               ● TABLE_MODEL: 关系模型
                                                                 （逻辑模型/物理模型）
                                                               ● AGGREGATION_LOGIC_TAB
                                                                 LE: 汇总表
                                                               ● FACT_LOGIC_TABLE: 事实表
                                                               ● DIMENSION_LOGIC_TABLE:
                                                                 维度表

               distribute        否             String          DISTRIBUTE BY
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

               distribute_col    否             String          DISTRIBUTE BY HASH column.
               umn

               alias             否             String          别名。

               self_defined_fi   否             Array of        自定义项。
               elds                            SelfDefinedFi
                                               eldVO objects

               configs           否             String          其他配置

               model_id          否             String          所属模型ID，ID字符串。

               model             否             WorkspaceV      模型信息。
                                               O object

**表 8-887 DimensionHierarchiesVO**
               参数                是否必选          参数类型            描述

               id                否             String          编码，ID字符串。

<!-- PDF page 1825 -->

参数                是否必选       参数类型            描述

               name              否          String          层级名称。

               attrs             否          Array of        层级包含的属性。
                                            HierarchiesAt
                                            trVO objects

               create_by         否          String          创建人。

               update_by         否          String          更新人。

**表 8-888 HierarchiesAttrVO**
               参数                是否必选       参数类型            描述

               id                否          String          编码，ID字符串。

               hierarchies_id    否          String          层级ID，ID字符串。

               attr_id           否          String          属性ID，ID字符串。

               level             否          Integer         层次。

               attr_name_en      否          String          引用属性编码。

               detail_attr_ids   否          Array of        详情属性ID，ID字符串。
                                            strings

               detail_attr_na    否          Array of        详情属性英文。
               me_ens                       strings

**表 8-889 ApprovalVO**
               参数                是否必选       参数类型            描述

               id                否          String          审批单ID，ID字符串。

               tenant_id         否          String          项目ID，获取方式参考接口路径
                                                            参数“project_id”。

               name_ch           否          String          业务中文名。

               name_en           否          String          业务英文名。

               biz_id            否          String          业务ID，ID字符串。

<!-- PDF page 1826 -->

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

<!-- PDF page 1827 -->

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

<!-- PDF page 1828 -->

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

<!-- PDF page 1829 -->

**表 8-890 DimensionAttributeVO**
               参数               是否必选         参数类型      描述

               id               否            String    编码，ID字符串。

               code_table_fie   否            String    码表属性ID，ID字符串。
               ld_id

               name_en          是            String    字段名。

               name_ch          是            String    业务属性。

               description      否            String    描述。

               create_by        否            String    创建人。

               data_type        是            String    字段类型。
                                                       枚举值：
                                                       ● BIGINT: 长整型
                                                       ● STRING: 字符类型
                                                       ● DATE: 日期类型

               data_type_ext    否            String    数据类型扩展字段。
               end

               is_primary_ke    是            Boolean   是否主键。
               y

               is_biz_primary   否            Boolean   是否业务主键。

               is_partition_k   否            Boolean   是否分区。
               ey

               ordinal          是            Integer   序号。

               not_null         否            Boolean   是否不为空。

               stand_row_id     否            String    关联的数据标准的ID，ID字符
                                                       串。

               status           否            String    实体的发布状态，只读，创建和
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

               alias            否            String    别名

<!-- PDF page 1830 -->

参数                是否必选       参数类型            描述

               self_defined_fi   否          Array of        自定义项。
               elds                         SelfDefinedFi
                                            eldVO objects

**表 8-891 TableMappingVO**
               参数                是否必选       参数类型            描述

               id                否          String          编码，ID字符串。

               name              是          String          名称。

               description       否          String          描述。

               target_table_i    否          String          目的表ID，ID字符串。
               d

               src_model_id      否          String          来源表在关系建模中的模型ID，
                                                            ID字符串。

               src_model_na      否          String          来源模型名称。
               me

               view_text         否          String          采集的视图来源，dws视图逆向
                                                            使用。

               target_table_     否          String          目的表名称。
               name

               details           否          Array of        详情。
                                            TableMappin
                                            gDetailVO
                                            objects

               source_tables     否          Array of        映射的表信息。
                                            MappingSour
                                            ceTableVO
                                            objects

               source_fields     否          Array of        映射的字段信息。
                                            MappingSour
                                            ceFieldVO
                                            objects

               create_time       否          String          创建时间，格式遵循RFC3339，
                                                            精确到秒，UTC时区，即yyyy-
                                                            mm-ddTHH:MM:SSZ，如
                                                            1970-01-01T00:00:00Z。

<!-- PDF page 1831 -->

参数               是否必选         参数类型     描述

               update_time      否            String   更新时间，格式遵循RFC3339，
                                                      精确到秒，UTC时区，即yyyy-
                                                      mm-ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               create_by        否            String   创建人。

               update_by        否            String   更新人。

**表 8-892 TableMappingDetailVO**
               参数               是否必选         参数类型     描述

               id               否            String   编码，ID字符串。

               mapping_id       否            String   名称。

               target_attr_id   否            String   目的字段ID，ID字符串。

               target_attr_na   是            String   目的字段排序。
               me

               src_table_ids    否            String   源表ID。

               src_attr_ids     否            String   源表字段ID。

               remark           否            String   备注。

               create_time      否            String   创建时间，只读，格式遵循
                                                      RFC3339，精确到秒，UTC时
                                                      区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               update_time      否            String   更新时间，只读，格式遵循
                                                      RFC3339，精确到秒，UTC时
                                                      区，即yyyy-mm-
                                                      ddTHH:MM:SSZ，如
                                                      1970-01-01T00:00:00Z。

               create_by        否            String   创建人。

               update_by        否            String   更新人。

               target_attr      否            Object   目标属性。

**表 8-893 MappingSourceTableVO**
               参数               是否必选         参数类型     描述

               table1_id        是            String   表1ID，ID字符串。

<!-- PDF page 1832 -->

参数                是否必选        参数类型          描述

               table2_id         否           String        表2ID，ID字符串。

               table1_name       是           String        表1名称。

               table2_name       否           String        表2名称。

               join_type         是           String        关联类型。
                                                           枚举值：
                                                           ● LEFT: 左外连接
                                                           ● RIGHT: 右外连接
                                                           ● INNER: 内连接
                                                           ● FULL: 全连接

               join_fields       是           Array of      on条件。
                                             MappingJoin
                                             FieldVO
                                             objects

**表 8-894 MappingJoinFieldVO**
               参数                是否必选        参数类型          描述

               field1_id         是           String        属性1ID，ID字符串。

               field2_id         是           String        属性2ID，ID字符串。

               field1_name       是           String        属性1名称。

               field2_name       是           String        属性2名称。

**表 8-895 MappingSourceFieldVO**
               参数                是否必选        参数类型          描述

               target_field_id   否           String        目标字段ID，当前表的某个字
                                                           段，ID字符串。

               target_field_n    是           String        目标字段编码。
               ame

               field_ids         否           String        来源字段ID，多个ID以逗号分
                                                           隔。

               transform_exp     否           String        转换表达式。
               ression

               field_names       否           Array of      来源字段名称列表。
                                             strings

<!-- PDF page 1833 -->

参数             是否必选          参数类型      描述

               changed        否             Boolean   字段是否发生变化。

**表 8-896 BizDatasourceRelationVO**

               参数             是否必选          参数类型      描述

               id             否             String    编码，ID字符串。

               biz_id         否             String    业务对象信息，ID字符串。

               biz_type       否             String    业务对象类型。

               dw_type        是             String    数据连接类型，对应表所在的数
                                                      仓类型，取值可以为DWS、
                                                      MRS_HIVE、POSTGRESQL、
                                                      MRS_SPARK、CLICKHOUSE、
                                                      MYSQL、ORACLE和DORIS等。

               dw_id          是             String    数据连接ID。

               db_name        否             String    数据库名。

               queue_name     否             String    dli数据连接执行sql所需的队
                                                      列，数据连接类型为DLI时必
                                                      须。

               schema         否             String    DWS类型需要。

**表 8-897 SelfDefinedFieldVO**

               参数             是否必选          参数类型      描述

               fd_name_ch     否             String    自定义项中文名。

               fd_name_en     否             String    自定义项英文名。

               not_null       否             Boolean   是否必填。

               fd_value       否             String    属性值。

**表 8-898 WorkspaceVO**

               参数             是否必选          参数类型      描述

               id             否             String    编号，ID字符串。

               name           是             String    工作区名字。

               description    否             String    描述。

<!-- PDF page 1834 -->

参数               是否必选              参数类型            描述

               is_physical      否                 Boolean         是否为物理表。

               frequent         否                 Boolean         是否为常用。

               top              否                 Boolean         分层治理。

               level            否                 String          数据治理分层。
                                                                  枚举值：
                                                                  ● SDI: 贴源数据层
                                                                  ● DWI: 数据整合层
                                                                  ● DWR: 数据报告层
                                                                  ● DM: 数据集市层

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

**表 8-899 响应 Body 参数**
               参数                   参数类型                     描述

               data                 data object              data，统一的返回结果的最外层数据结
                                                             构。

<!-- PDF page 1835 -->

**表 8-900 data**
               参数               参数类型              描述

               value            DimensionVO       value，统一的返回结果的外层数据结
                                object            构。

**表 8-901 DimensionVO**
               参数               参数类型              描述

               id               String            编码（新建时只读，更新时必填），ID
                                                  字符串。

               name_en          String            维度英文名称。

               dimension_type   String            维度类型（更新时只能由普通维度改为
                                                  层级维度，其余场景都不允许修改）。
                                                  枚举值：
                                                  ● COMMON: 普通维度
                                                  ● LOOKUP: 码表维度
                                                  ● HIERARCHIES: 层级维度

               name_ch          String            维度名称。

               description      String            描述。

               create_by        String            创建人。

               update_by        String            更新人。

               code_table_id    String            引用码表ID（新建/更新“码表维度”时
                                                  必填），ID字符串。

               code_table       CodeTableVO       引用码表，只读。
                                object

               l1_id            String            主题域分组ID，只读，ID字符串。

               l2_id            String            主题域ID。

               l3_id            String            业务对象ID，ID字符串。

               hierarchies      Array of          层级属性。
                                DimensionHierar
                                chiesVO objects

<!-- PDF page 1836 -->

参数              参数类型               描述

               status          String             实体的发布状态，只读，创建和更新时
                                                  无需填写。
                                                  枚举值：
                                                  ● DRAFT: 草稿
                                                  ● PUBLISH_DEVELOPING: 发布待审核
                                                  ● PUBLISHED: 已发布
                                                  ● OFFLINE_DEVELOPING: 下线待审核
                                                  ● OFFLINE: 已下线
                                                  ● REJECT: 已驳回

               create_time     String             创建时间，只读，格式遵循RFC3339，
                                                  精确到秒，UTC时区，即yyyy-mm-
                                                  ddTHH:MM:SSZ，如
                                                  1970-01-01T00:00:00Z。

               update_time     String             更新时间，只读，格式遵循RFC3339，
                                                  精确到秒，UTC时区，即yyyy-mm-
                                                  ddTHH:MM:SSZ，如
                                                  1970-01-01T00:00:00Z。

               approval_info   ApprovalVO         审批信息,只读参数。业务对象最近一次
                               object             的审批信息，包括审批的业务详情、审
                                                  核人信息、审核时间等。

               new_biz         BizVersionManag    业务版本管理，只读。
                               eVO object

               l1              String             主题域分组中文名，只读，创建和更新
                                                  时无需填写。

               l2              String             主题域中文名，只读，创建和更新时无
                                                  需填写。

               l3              String             业务对象中文名，只读，创建和更新时
                                                  无需填写。

               attributes      Array of           维度属性信息。
                               DimensionAttrib
                               uteVO objects

               mappings        Array of           表映射信息。
                               TableMappingVO
                               objects

               datasource      BizDatasourceRel   数据源信息，新建/更新时必填。
                               ationVO object

               owner           String             资产责任人，新建/更新时必填。

               obs_location    String             外表路径

<!-- PDF page 1837 -->

参数                    参数类型               描述

               table_type            String             表类型。
                                                        枚举值：
                                                        ● TABLE_MODEL: 关系模型（逻辑模
                                                          型/物理模型）
                                                        ● AGGREGATION_LOGIC_TABLE: 汇总
                                                          表
                                                        ● FACT_LOGIC_TABLE: 事实表
                                                        ● DIMENSION_LOGIC_TABLE: 维度表

               distribute            String             DISTRIBUTE BY [HASH(column)|
                                                        REPLICATION]。
                                                        枚举值：
                                                        ● HASH: 对指定的列进行Hash，通过
                                                          映射，把数据分布到指定DN
                                                        ● REPLICATION: 表的每一行存在所有
                                                          数据节点（DN）中，即每个数据节点
                                                          都有完整的表数据

               distribute_column     String             DISTRIBUTE BY HASH column.

               alias                 String             别名。

               self_defined_fields   Array of           自定义项。
                                     SelfDefinedField
                                     VO objects

               configs               String             其他配置

               dev_version           String             开发环境版本，只读，ID字符串。

               prod_version          String             生产环境版本，只读，ID字符串。

               dev_version_name      String             开发环境版本名称，只读。

               prod_version_nam      String             生产环境版本名称，只读。
               e

               env_type              String             开发生产环境类型。
                                                        枚举值：
                                                        ● INVALID_TYPE: 无效环境
                                                        ● DEV_TYPE: 开发环境
                                                        ● PROD_TYPE: 生产环境
                                                        ● DEV_PROD_TYPE: 开发生产环境

               model_id              String             所属模型ID，ID字符串。

               model                 WorkspaceVO        模型信息。
                                     object

<!-- PDF page 1838 -->

**表 8-902 CodeTableVO**
               参数                  参数类型              描述

               id                  String            码表ID，ID字符串。

               name_en             String            表名称，英文名。

               name_ch             String            表名称，中文名。

               tb_version          Integer           表版本。

               directory_id        String            目录ID，ID字符串。

               directory_path      String            目录树。

               description         String            描述。

               create_by           String            创建人。

               status              String            实体的发布状态，只读，创建和更新时
                                                     无需填写。
                                                     枚举值：
                                                     ● DRAFT: 草稿
                                                     ● PUBLISH_DEVELOPING: 发布待审核
                                                     ● PUBLISHED: 已发布
                                                     ● OFFLINE_DEVELOPING: 下线待审核
                                                     ● OFFLINE: 已下线
                                                     ● REJECT: 已驳回

               create_time         String            创建时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               update_time         String            更新时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               approval_info       ApprovalVO        审批信息,只读参数。业务对象最近一次
                                   object            的审批信息，包括审批的业务详情、审
                                                     核人信息、审核时间等。

               new_biz             BizVersionManag   业务版本管理，只读。
                                   eVO object

               code_table_fields   Array of          码表属性信息。
                                   CodeTableFieldV
                                   O objects

<!-- PDF page 1839 -->

**表 8-903 CodeTableFieldVO**
               参数                   参数类型              描述

               id                   String            码表字段ID，ID字符串。

               code_table_id        String            所属码表ID（更新时必填），ID字符
                                                      串。

               ordinal              Integer           序号。

               name_en              String            字段名，英文。

               name_ch              String            字段名，中文。

               description          String            描述。

               data_type            String            字段类型。
                                                      枚举值：
                                                      ● BIGINT: 长整型
                                                      ● STRING: 字符类型
                                                      ● DATE: 日期类型

               domain_type          String            字段类型所属域。
                                                      枚举值：
                                                      ● NUMBER: 数字类型
                                                      ● STRING: 字符类型
                                                      ● DATETIME: 日期类型
                                                      ● BLOB: 大对象(BLOB)
                                                      ● OTHER: 其它类型

               data_type_extend     String            数据类型扩展字段。

               is_unique_key        Boolean           是否唯一。

               code_table_field_v   Array of          码表属性值。
               alues                CodeTableFieldV
                                    alueVO objects

               count_field_values   Integer           码表属性值总数。

**表 8-904 CodeTableFieldValueVO**
               参数                   参数类型              描述

               id                   String            码表字段ID，ID字符串。

               fd_id                String            所属码表属性ID，ID字符串。

               fd_value             String            码表属性值。

               ordinal              Integer           序号。

<!-- PDF page 1840 -->

参数                  参数类型               描述

               description         String             描述。

**表 8-905 DimensionHierarchiesVO**
               参数                  参数类型               描述

               id                  String             编码，ID字符串。

               name                String             层级名称。

               attrs               Array of           层级包含的属性。
                                   HierarchiesAttrV
                                   O objects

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

**表 8-906 HierarchiesAttrVO**
               参数                  参数类型               描述

               id                  String             编码，ID字符串。

               hierarchies_id      String             层级ID，ID字符串。

               attr_id             String             属性ID，ID字符串。

               level               Integer            层次。

               attr_name_en        String             引用属性编码。

               attr_name_ch        String             引用属性名称，只读。

               detail_attr_ids     Array of strings   详情属性ID，ID字符串。

               detail_attr_name_   Array of strings   详情属性英文。
               ens

               detail_attr_name_   Array of strings   详情属性中文，只读。
               chs

<!-- PDF page 1841 -->

参数                   参数类型              描述

               attr                 DimensionAttrib   引用属性字段，只读。
                                    uteVO object

               detail_attrs         Array of          详情字段，只读。
                                    DimensionAttrib
                                    uteVO objects

**表 8-907 DimensionAttributeVO**
               参数                   参数类型              描述

               id                   String            编码，ID字符串。

               dimension_id         String            维度ID，只读，ID字符串。

               code_table_field_i   String            码表属性ID，ID字符串。
               d

               name_en              String            字段名。

               name_ch              String            业务属性。

               description          String            描述。

               create_by            String            创建人。

               data_type            String            字段类型。
                                                      枚举值：
                                                      ● BIGINT: 长整型
                                                      ● STRING: 字符类型
                                                      ● DATE: 日期类型

               domain_type          String            字段类型所属域。
                                                      枚举值：
                                                      ● NUMBER: 数字类型
                                                      ● STRING: 字符类型
                                                      ● DATETIME: 日期类型
                                                      ● BLOB: 大对象(BLOB)
                                                      ● OTHER: 其它类型

               data_type_extend     String            数据类型扩展字段。

               is_primary_key       Boolean           是否主键。

               is_biz_primary       Boolean           是否业务主键。

               is_partition_key     Boolean           是否分区。

               ordinal              Integer           序号。

<!-- PDF page 1842 -->

参数                    参数类型               描述

               not_null              Boolean            是否不为空。

               stand_row_id          String             关联的数据标准的ID，ID字符串。

               stand_row_name        String             关联的数据标准名称，只读。

               quality_infos         Array of           质量信息，只读。
                                     QualityInfoVO
                                     objects

               secrecy_levels        Array of           密级
                                     SecrecyLevelVO
                                     objects

               status                String             实体的发布状态，只读，创建和更新时
                                                        无需填写。
                                                        枚举值：
                                                        ● DRAFT: 草稿
                                                        ● PUBLISH_DEVELOPING: 发布待审核
                                                        ● PUBLISHED: 已发布
                                                        ● OFFLINE_DEVELOPING: 下线待审核
                                                        ● OFFLINE: 已下线
                                                        ● REJECT: 已驳回

               create_time           String             创建时间，只读，格式遵循RFC3339，
                                                        精确到秒，UTC时区，即yyyy-mm-
                                                        ddTHH:MM:SSZ，如
                                                        1970-01-01T00:00:00Z。

               update_time           String             更新时间，只读，格式遵循RFC3339，
                                                        精确到秒，UTC时区，即yyyy-mm-
                                                        ddTHH:MM:SSZ，如
                                                        1970-01-01T00:00:00Z。

               alias                 String             别名

               self_defined_fields   Array of           自定义项。
                                     SelfDefinedField
                                     VO objects

**表 8-908 ApprovalVO**

               参数                    参数类型               描述

               id                    String             审批单ID，ID字符串。

               tenant_id             String             项目ID，获取方式参考接口路径参数
                                                        “project_id”。

               name_ch               String             业务中文名。

<!-- PDF page 1843 -->

参数        参数类型       描述

               name_en   String     业务英文名。

               biz_id    String     业务ID，ID字符串。

<!-- PDF page 1844 -->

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

<!-- PDF page 1845 -->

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

<!-- PDF page 1846 -->

参数                参数类型      描述

               create_by         String    创建者。

               l1                String    主题域分组中文名，只读，创建和更新
                                           时无需填写。

               l2                String    主题域中文名，只读，创建和更新时无
                                           需填写。

               l3                String    业务对象中文名，只读，创建和更新时
                                           无需填写。

               approval_time     String    审核时间。

               approver          String    审核人。

               email             String    审核人邮箱。

               msg               String    审核信息。

               directory_path    String    目录树。

**表 8-909 QualityInfoVO**
               参数                参数类型      描述

               id                String    编码ID，ID字符串。

               table_id          String    表ID，只读，ID字符串。

               attr_id           String    属性ID，只读，ID字符串。

<!-- PDF page 1847 -->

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

<!-- PDF page 1848 -->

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

<!-- PDF page 1849 -->

**表 8-910 SecrecyLevelVO**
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

**表 8-911 BizVersionManageVO**
               参数                参数类型              描述

               id                String            ID信息，ID字符串。

<!-- PDF page 1850 -->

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

<!-- PDF page 1851 -->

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

<!-- PDF page 1852 -->

**表 8-912 TableMappingVO**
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

**表 8-913 TableMappingDetailVO**
               参数                 参数类型              描述

               id                 String            编码，ID字符串。

               mapping_id         String            名称。

<!-- PDF page 1853 -->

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

**表 8-914 MappingSourceTableVO**
               参数                  参数类型               描述

               table1_id           String             表1ID，ID字符串。

               table2_id           String             表2ID，ID字符串。

               table1_name         String             表1名称。

               table2_name         String             表2名称。

<!-- PDF page 1854 -->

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

**表 8-915 MappingJoinFieldVO**
               参数                  参数类型               描述

               field1_id           String             属性1ID，ID字符串。

               field2_id           String             属性2ID，ID字符串。

               field1_name         String             属性1名称。

               field2_name         String             属性2名称。

**表 8-916 MappingSourceFieldVO**
               参数                  参数类型               描述

               target_field_id     String             目标字段ID，当前表的某个字段，ID字
                                                      符串。

               target_field_name   String             目标字段编码。

               field_ids           String             来源字段ID，多个ID以逗号分隔。

               transform_express   String             转换表达式。
               ion

               field_names         Array of strings   来源字段名称列表。

               changed             Boolean            字段是否发生变化。

**表 8-917 BizDatasourceRelationVO**
               参数                  参数类型               描述

               id                  String             编码，ID字符串。

<!-- PDF page 1855 -->

参数                参数类型      描述

               biz_id            String    业务对象信息，ID字符串。

               biz_type          String    业务对象类型。

               dw_type           String    数据连接类型，对应表所在的数仓类
                                           型，取值可以为DWS、MRS_HIVE、
                                           POSTGRESQL、MRS_SPARK、
                                           CLICKHOUSE、MYSQL、ORACLE和
                                           DORIS等。

               dw_id             String    数据连接ID。

               dw_name           String    数据连接名，只读。

               db_name           String    数据库名。

               queue_name        String    dli数据连接执行sql所需的队列，数据连
                                           接类型为DLI时必须。

               schema            String    DWS类型需要。

**表 8-918 SelfDefinedFieldVO**
               参数                参数类型      描述

               fd_name_ch        String    自定义项中文名。

               fd_name_en        String    自定义项英文名。

               not_null          Boolean   是否必填。

               fd_value          String    属性值。

**表 8-919 WorkspaceVO**
               参数                参数类型      描述

               id                String    编号，ID字符串。

               name              String    工作区名字。

               description       String    描述。

               is_physical       Boolean   是否为物理表。

               frequent          Boolean   是否为常用。

               top               Boolean   分层治理。

<!-- PDF page 1856 -->

参数                  参数类型               描述

               level               String             数据治理分层。
                                                      枚举值：
                                                      ● SDI: 贴源数据层
                                                      ● DWI: 数据整合层
                                                      ● DWR: 数据报告层
                                                      ● DM: 数据集市层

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

              状态码：400

**表 8-920 响应 Body 参数**

               参数                  参数类型               描述

               error_code          String             错误码，如DS.6000，请求处理失败。

               error_msg           String             错误信息。

<!-- PDF page 1857 -->

参数                      参数类型                      描述

                  data                    Object                    返回的数据信息。

              状态码：401

**表 8-921 响应 Body 参数**
                  参数                      参数类型                      描述

                  error_code              String                    错误码，如DS.6000，请求处理失败。

                  error_msg               String                    错误信息。

                  data                    Object                    返回的数据信息。

              状态码：403

**表 8-922 响应 Body 参数**
                  参数                      参数类型                      描述

                  error_code              String                    错误码，如DS.6000，请求处理失败。

                  error_msg               String                    错误信息。

                  data                    Object                    返回的数据信息。

## 请求示例
              根据下列参数，新建维度。
              POST https://{endpoint}/v2/{project_id}/design/dimensions

              {
                  "id" : 0,
                  "model_id" : "1255482244563357696",
                  "name_ch" : "测试维度",
                  "name_en" : "dim_test_dimension",
                  "alias" : "",
                  "owner" : "test_user",
                  "dimension_type" : "COMMON",
                  "description" : "无",
                  "l3_id" : "1169309252771299328",
                  "attributes" : [ {
                    "id" : 0,
                    "name_ch" : "测试维度_代理键",
                    "name_en" : "dim_key",
                    "alias" : "",
                    "description" : "",
                    "data_type" : "BIGINT",
                    "data_type_extend" : null,
                    "is_biz_primary" : false,
                    "is_primary_key" : true,
                    "is_partition_key" : false,

<!-- PDF page 1858 -->

"not_null" : false,
                    "ordinal" : 1,
                    "dimension_id" : 0,
                    "create_by" : "string",
                    "stand_row_id" : null,
                    "stand_row_name" : null,
                    "secrecy_levels" : null,
                    "self_defined_fields" : [ ]
                  }, {
                    "id" : 0,
                    "name_ch" : "测试维度_属性",
                    "name_en" : "test_field",
                    "alias" : "",
                    "description" : "",
                    "data_type" : "BIGINT",
                    "data_type_extend" : null,
                    "is_biz_primary" : false,
                    "is_primary_key" : false,
                    "is_partition_key" : false,
                    "not_null" : false,
                    "ordinal" : 2,
                    "dimension_id" : 0,
                    "create_by" : "string",
                    "stand_row_id" : null,
                    "stand_row_name" : null,
                    "secrecy_levels" : null,
                    "self_defined_fields" : [ ]
                  } ],
                  "datasource" : {
                    "id" : 0,
                    "biz_type" : "DIMENSION",
                    "dw_type" : "DWS",
                    "dw_id" : "8259af52bd294f98920ebce75a426391",
                    "db_name" : "bi",
                    "schema" : ""
                  },
                  "obs_location" : "",
                  "configs" : "{}",
                  "table_type" : "MANAGED",
                  "mappings" : [ ]
              }

## 响应示例
              状态码：200
              Success，返回data数据是 DimensionVO。
              {
                  "data" : {
                   "value" : {
                    "id" : "1300473264673533952",
                    "name_en" : "dim_test_dimension",
                    "dimension_type" : "COMMON",
                    "name_ch" : "测试维度",
                    "description" : "无",
                    "create_by" : "test_user",
                    "update_by" : "test_user",
                    "code_table_id" : null,
                    "code_table" : null,
                    "l1_id" : null,
                    "l2_id" : null,
                    "l3_id" : "1169309252771299328",
                    "hierarchies" : null,
                    "status" : "DRAFT",
                    "create_time" : "2024-10-28T14:56:27.923+08:00",
                    "update_time" : "2024-10-28T14:56:27.923+08:00",
                    "approval_info" : null,
                    "new_biz" : null,

<!-- PDF page 1859 -->

"l1" : null,
                "l2" : null,
                "l3" : null,
                "attributes" : [ {
                  "id" : "0",
                  "dimension_id" : "0",
                  "code_table_field_id" : null,
                  "name_en" : "dim_key",
                  "name_ch" : "测试维度_代理键",
                  "description" : "",
                  "create_by" : "string",
                  "data_type" : "BIGINT",
                  "domain_type" : "NUMBER",
                  "data_type_extend" : null,
                  "is_primary_key" : true,
                  "is_biz_primary" : false,
                  "is_partition_key" : false,
                  "ordinal" : 1,
                  "not_null" : false,
                  "stand_row_id" : null,
                  "stand_row_name" : null,
                  "quality_infos" : null,
                  "secrecy_levels" : null,
                  "status" : null,
                  "create_time" : "2024-10-28T14:56:27.923+08:00",
                  "update_time" : "2024-10-28T14:56:27.923+08:00",
                  "alias" : "",
                  "self_defined_fields" : [ {
                    "fd_name_ch" : "aa",
                    "fd_name_en" : "aa",
                    "not_null" : false,
                    "fd_value" : ""
                  }, {
                    "fd_name_ch" : "bb",
                    "fd_name_en" : "bb",
                    "not_null" : false,
                    "fd_value" : ""
                  } ],
                  "associated_code_table_field" : null
                }, {
                  "id" : "0",
                  "dimension_id" : "0",
                  "code_table_field_id" : null,
                  "name_en" : "test_field",
                  "name_ch" : "测试维度_属性",
                  "description" : "",
                  "create_by" : "string",
                  "data_type" : "BIGINT",
                  "domain_type" : "NUMBER",
                  "data_type_extend" : null,
                  "is_primary_key" : false,
                  "is_biz_primary" : false,
                  "is_partition_key" : false,
                  "ordinal" : 2,
                  "not_null" : false,
                  "stand_row_id" : null,
                  "stand_row_name" : null,
                  "quality_infos" : null,
                  "secrecy_levels" : null,
                  "status" : null,
                  "create_time" : "2024-10-28T14:56:27.923+08:00",
                  "update_time" : "2024-10-28T14:56:27.923+08:00",
                  "alias" : "",
                  "self_defined_fields" : [ {
                    "fd_name_ch" : "aa",
                    "fd_name_en" : "aa",
                    "not_null" : false,
                    "fd_value" : ""
                  }, {

<!-- PDF page 1860 -->

"fd_name_ch" : "bb",
                              "fd_name_en" : "bb",
                              "not_null" : false,
                              "fd_value" : ""
                            } ],
                            "associated_code_table_field" : null
                          } ],
                          "mappings" : [ ],
                          "datasource" : {
                            "id" : "0",
                            "biz_id" : null,
                            "biz_type" : "DIMENSION",
                            "dw_type" : "DWS",
                            "dw_id" : "8259af52bd294f98920ebce75a426391",
                            "dw_name" : null,
                            "db_name" : "bi",
                            "queue_name" : "default",
                            "schema" : ""
                          },
                          "owner" : "test_user",
                          "table_type" : "MANAGED",
                          "distribute" : null,
                          "distribute_column" : null,
                          "compression" : null,
                          "obs_location" : "",
                          "pre_combine_field" : null,
                          "alias" : "",
                          "configs" : "{}",
                          "self_defined_fields" : null,
                          "dev_version" : null,
                          "prod_version" : null,
                          "dev_version_name" : null,
                          "prod_version_name" : null,
                          "env_type" : null,
                          "model_id" : "1255482244563357696",
                          "model" : null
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

<!-- PDF page 1861 -->

SDK 代码示例
              SDK代码示例如下。

## Java
              根据下列参数，新建维度。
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

              public class CreateDesignDimensionSolution {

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
                   CreateDesignDimensionRequest request = new CreateDesignDimensionRequest();
                   DimensionVO body = new DimensionVO();
                   BizDatasourceRelationVO datasourcebody = new BizDatasourceRelationVO();
                   datasourcebody.withId("0")
                       .withBizType(BizDatasourceRelationVO.BizTypeEnum.fromValue("DIMENSION"))
                       .withDwType("DWS")
                       .withDwId("8259af52bd294f98920ebce75a426391")
                       .withDbName("bi")
                       .withSchema("");
                   List<DimensionAttributeVO> listbodyAttributes = new ArrayList<>();
                   listbodyAttributes.add(
                       new DimensionAttributeVO()
                          .withId("0")
                          .withDimensionId("0")
                          .withNameEn("dim_key")
                          .withNameCh("测试维度_代理键")
                          .withDescription("")
                          .withCreateBy("string")
                          .withDataType("BIGINT")
                          .withIsPrimaryKey(true)
                          .withIsBizPrimary(false)
                          .withIsPartitionKey(false)
                          .withOrdinal(1)
                          .withNotNull(false)
                          .withAlias("")

<!-- PDF page 1862 -->

.withSelfDefinedFields()
                      );
                      listbodyAttributes.add(
                          new DimensionAttributeVO()
                             .withId("0")
                             .withDimensionId("0")
                             .withNameEn("test_field")
                             .withNameCh("测试维度_属性")
                             .withDescription("")
                             .withCreateBy("string")
                             .withDataType("BIGINT")
                             .withIsPrimaryKey(false)
                             .withIsBizPrimary(false)
                             .withIsPartitionKey(false)
                             .withOrdinal(2)
                             .withNotNull(false)
                             .withAlias("")
                             .withSelfDefinedFields()
                      );
                      body.withModelId("1255482244563357696");
                      body.withConfigs("{}");
                      body.withAlias("");
                      body.withTableType("MANAGED");
                      body.withObsLocation("");
                      body.withOwner("test_user");
                      body.withDatasource(datasourcebody);
                      body.withAttributes(listbodyAttributes);
                      body.withL3Id("1169309252771299328");
                      body.withDescription("无");
                      body.withNameCh("测试维度");
                      body.withDimensionType(DimensionVO.DimensionTypeEnum.fromValue("COMMON"));
                      body.withNameEn("dim_test_dimension");
                      body.withId("0");
                      request.withBody(body);
                      try {
                          CreateDesignDimensionResponse response = client.createDesignDimension(request);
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
              根据下列参数，新建维度。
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

<!-- PDF page 1863 -->

ak = os.environ["CLOUD_SDK_AK"]
                sk = os.environ["CLOUD_SDK_SK"]
                projectId = "{project_id}"

                credentials = BasicCredentials(ak, sk, projectId)

                client = DataArtsStudioClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = CreateDesignDimensionRequest()
                   datasourcebody = BizDatasourceRelationVO(
                       id="0",
                       biz_type="DIMENSION",
                       dw_type="DWS",
                       dw_id="8259af52bd294f98920ebce75a426391",
                       db_name="bi",
                       schema=""
                   )
                   listAttributesbody = [
                       DimensionAttributeVO(
                          id="0",
                          dimension_id="0",
                          name_en="dim_key",
                          name_ch="测试维度_代理键",
                          description="",
                          create_by="string",
                          data_type="BIGINT",
                          is_primary_key=True,
                          is_biz_primary=False,
                          is_partition_key=False,
                          ordinal=1,
                          not_null=False,
                          alias="",
                       ),
                       DimensionAttributeVO(
                          id="0",
                          dimension_id="0",
                          name_en="test_field",
                          name_ch="测试维度_属性",
                          description="",
                          create_by="string",
                          data_type="BIGINT",
                          is_primary_key=False,
                          is_biz_primary=False,
                          is_partition_key=False,
                          ordinal=2,
                          not_null=False,
                          alias="",
                       )
                   ]
                   request.body = DimensionVO(
                       model_id="1255482244563357696",
                       configs="{}",
                       alias="",
                       table_type="MANAGED",
                       obs_location="",
                       owner="test_user",
                       datasource=datasourcebody,
                       attributes=listAttributesbody,
                       l3_id="1169309252771299328",
                       description="无",
                       name_ch="测试维度",
                       dimension_type="COMMON",
                       name_en="dim_test_dimension",
                       id="0"
                   )

<!-- PDF page 1864 -->

response = client.create_design_dimension(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据下列参数，新建维度。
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

                request := &model.CreateDesignDimensionRequest{}
                idDatasource:= "0"
                bizTypeDatasource:= model.GetBizDatasourceRelationVoBizTypeEnum().DIMENSION
                dbNameDatasource:= "bi"
                schemaDatasource:= ""
                datasourcebody := &model.BizDatasourceRelationVo{
                   Id: &idDatasource,
                   BizType: &bizTypeDatasource,
                   DwType: "DWS",
                   DwId: "8259af52bd294f98920ebce75a426391",
                   DbName: &dbNameDatasource,
                   Schema: &schemaDatasource,
                }
                idAttributes:= "0"
                dimensionIdAttributes:= "0"
                descriptionAttributes:= ""
                createByAttributes:= "string"
                isBizPrimaryAttributes:= false
                isPartitionKeyAttributes:= false
                notNullAttributes:= false
                aliasAttributes:= ""
                idAttributes1:= "0"
                dimensionIdAttributes1:= "0"
                descriptionAttributes1:= ""
                createByAttributes1:= "string"

<!-- PDF page 1865 -->

isBizPrimaryAttributes1:= false
                  isPartitionKeyAttributes1:= false
                  notNullAttributes1:= false
                  aliasAttributes1:= ""
                  var listAttributesbody = []model.DimensionAttributeVo{
                      {
                          Id: &idAttributes,
                          DimensionId: &dimensionIdAttributes,
                          NameEn: "dim_key",
                          NameCh: "测试维度_代理键",
                          Description: &descriptionAttributes,
                          CreateBy: &createByAttributes,
                          DataType: "BIGINT",
                          IsPrimaryKey: true,
                          IsBizPrimary: &isBizPrimaryAttributes,
                          IsPartitionKey: &isPartitionKeyAttributes,
                          Ordinal: int32(1),
                          NotNull: &notNullAttributes,
                          Alias: &aliasAttributes,
                      },
                      {
                          Id: &idAttributes1,
                          DimensionId: &dimensionIdAttributes1,
                          NameEn: "test_field",
                          NameCh: "测试维度_属性",
                          Description: &descriptionAttributes1,
                          CreateBy: &createByAttributes1,
                          DataType: "BIGINT",
                          IsPrimaryKey: false,
                          IsBizPrimary: &isBizPrimaryAttributes1,
                          IsPartitionKey: &isPartitionKeyAttributes1,
                          Ordinal: int32(2),
                          NotNull: &notNullAttributes1,
                          Alias: &aliasAttributes1,
                      },
                  }
                  modelIdDimensionVo:= "1255482244563357696"
                  configsDimensionVo:= "{}"
                  aliasDimensionVo:= ""
                  tableTypeDimensionVo:= "MANAGED"
                  obsLocationDimensionVo:= ""
                  idDimensionVo:= "0"
                  request.Body = &model.DimensionVo{
                      ModelId: &modelIdDimensionVo,
                      Configs: &configsDimensionVo,
                      Alias: &aliasDimensionVo,
                      TableType: &tableTypeDimensionVo,
                      ObsLocation: &obsLocationDimensionVo,
                      Owner: "test_user",
                      Datasource: datasourcebody,
                      Attributes: listAttributesbody,
                      L3Id: "1169309252771299328",
                      Description: "无",
                      NameCh: "测试维度",
                      DimensionType: model.GetDimensionVoDimensionTypeEnum().COMMON,
                      NameEn: "dim_test_dimension",
                      Id: &idDimensionVo,
                  }
                  response, err := client.CreateDesignDimension(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

<!-- PDF page 1866 -->

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
               状态码          描述

               200          Success，返回data数据是 DimensionVO。

               400          BadRequest

               401          Unauthorized

               403          Forbidden
