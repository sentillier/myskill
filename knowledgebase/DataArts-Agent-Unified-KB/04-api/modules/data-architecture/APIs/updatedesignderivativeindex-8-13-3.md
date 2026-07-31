---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "衍生指标接口"
operation_id: "UpdateDesignDerivativeIndex"
method: "PUT"
path: "/v2/{project_id}/design/derivative-indexs"
risk_level: "write"
deprecated: false
source_pages: [1627, 1628, 1629, 1630, 1631, 1632, 1633, 1634, 1635, 1636, 1637, 1638, 1639, 1640, 1641, 1642, 1643, 1644, 1645, 1646, 1647, 1648, 1649, 1650, 1651, 1652, 1653, 1654, 1655, 1656, 1657, 1658, 1659, 1660, 1661, 1662, 1663, 1664, 1665, 1666, 1667, 1668, 1669]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.13.3 更新衍生指标 - UpdateDesignDerivativeIndex

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1627 -->

## 功能介绍
              根据传入参数，更新衍生指标。

## 调用方法
              请参见如何调用API。

<!-- PDF page 1628 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/design/derivative-indexs

**表 8-738 路径参数**
               参数              是否必选             参数类型          描述

               project_id      是                String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

## 请求参数

**表 8-739 请求 Header 参数**
               参数              是否必选             参数类型          描述

               X-Auth-Token    是                String        IAM Token，通过调用IAM服务
                                                              获取用户Token接口获取（响应
                                                              消息头中X-Subject-Token的
                                                              值）
                                                              使用Token认证时必选。

               workspace       是                String        工作空间ID，获取方法请参见实
                                                              例ID和工作空间ID。

               X-Project-Id    否                String        项目ID，获取方法请参见项目ID
                                                              和账号ID。
                                                              多project场景采用AK/SK认证的
                                                              接口请求，则该字段必选。

               Content-Type    否                String        默认值：application/
                                                              json;charset=UTF-8
                                                              可选，有Body体的情况下必
                                                              选，没有Body体则无需填写和
                                                              校验。

<!-- PDF page 1629 -->

**表 8-740 请求 Body 参数**
               参数              是否必选       参数类型            描述

               id              否          String          衍生指标ID，ID字符串。更新时
                                                          必填。

               name_en         是          String          衍生指标英文名称。

               name_ch         是          String          衍生指标名称。

               create_by       否          String          创建人。

               data_type       否          String          字段类型。
                                                          枚举值：
                                                          ● BIGINT: 长整型
                                                          ● STRING: 字符类型
                                                          ● DATE: 日期类型

               l2_id           否          String          主题域ID。

               l3_id           是          String          业务对象guid，ID字符串。

               status          否          String          实体的发布状态，只读，创建和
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

               atomic_index_   是          String          原子指标ID，ID字符串。
               id

               time_conditio   否          String          时间限定ID，ID字符串。
               n_id

               time_field_id   否          String          时间限定关联字段ID，ID字符
                                                          串。

               common_con      否          Array of        通用限定信息。
               ditions                    CommonCon
                                          ditionVO
                                          objects

               dimension_gr    否          Array of        统计维度，更新时不可修改。
               oups                       DerivativeInd
                                          exDimension
                                          VO objects

<!-- PDF page 1630 -->

参数              是否必选         参数类型           描述

               monitor         否            MetricMonit    指标监控。
                                            orVO object

               l1              否            String         主题域分组中文名，只读，创建
                                                           和更新时无需填写。

               l2              否            String         主题域中文名，只读，创建和更
                                                           新时无需填写。

               l3              否            String         业务对象中文名，只读，创建和
                                                           更新时无需填写。

               approval_info   否            ApprovalVO     审批信息,只读参数。业务对象
                                            object         最近一次的审批信息，包括审批
                                                           的业务详情、审核人信息、审核
                                                           时间等。

               new_biz         否            BizVersionMa   业务版本管理，只读。
                                            nageVO
                                            object

**表 8-741 CommonConditionVO**
               参数              是否必选         参数类型           描述

               name            是            String         名称。

               field_ids       是            Array of       字段id信息，格式：
                                            strings        table_id.field_id。

               field_names     否            Array of       字段名称信息，格式：表名称.
                                            strings        字段名称。

               cal_exp         是            String         计算表达式，形如'$
                                                           {table_id.column_id} > 1'，其
                                                           中table_id表示引用字段所属表
                                                           ID，column_id表示引用字段
                                                           ID。

               cal_fn_ids      是            Array of       引用函数ID，ID字符串。
                                            strings

               front_configs   否            String         前端表达式配置，用于前端数据
                                                           恢复。

**表 8-742 DerivativeIndexDimensionVO**
               参数              是否必选         参数类型           描述

               group_id        是            String         维度分组ID。

<!-- PDF page 1631 -->

参数               是否必选       参数类型     描述

               role             否          String   维度角色。

               dimension_id     否          String   维度ID，ID字符串。

               hierarchies_id   否          String   维度层级ID，ID字符串。

               group_name       否          String   维度分组名称。

               group_code       否          String   维度分组编码。

<!-- PDF page 1632 -->

参数         是否必选       参数类型     描述

               biz_type   是          String   业务实体类型。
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

<!-- PDF page 1633 -->

参数            是否必选       参数类型     描述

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

               l2_id         否          String   主题域ID。

               dw_type       否          String   数据连接类型，对应表所在的数
                                                 仓类型，取值可以为DWS、
                                                 MRS_HIVE、POSTGRESQL、
                                                 MRS_SPARK、CLICKHOUSE、
                                                 MYSQL、ORACLE和DORIS等。

**表 8-743 MetricMonitorVO**
               参数            是否必选       参数类型     描述

               id            否          String   编码，ID字符串。

<!-- PDF page 1634 -->

参数               是否必选       参数类型       描述

               other_metric_i   否          Array of   其他指标ID，ID字符串。
               ds                          strings

               other_compo      否          Array of   其他复合指标ID。
               und_metric_id               strings
               s

               expression       否          String     告警表达式。

               metric_id        否          String     指标ID，ID字符串。

               front_configs    否          String     前端表达式配置，用于前端数据
                                                      恢复。

               metric_type      否          String     指标类型。

**表 8-744 ApprovalVO**
               参数               是否必选       参数类型       描述

               id               否          String     审批单ID，ID字符串。

               tenant_id        否          String     项目ID，获取方式参考接口路径
                                                      参数“project_id”。

               name_ch          否          String     业务中文名。

               name_en          否          String     业务英文名。

               biz_id           否          String     业务ID，ID字符串。

<!-- PDF page 1635 -->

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

<!-- PDF page 1636 -->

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

<!-- PDF page 1637 -->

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

<!-- PDF page 1638 -->

**表 8-745 BizVersionManageVO**
               参数           是否必选           参数类型     描述

               id           否              String   ID信息，ID字符串。

<!-- PDF page 1639 -->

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

<!-- PDF page 1640 -->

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

<!-- PDF page 1641 -->

参数            是否必选              参数类型          描述

               status        否                 String        实体的发布状态，只读，创建和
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

## 响应参数
              状态码：200

**表 8-746 响应 Body 参数**

               参数                参数类型                   描述

               data              data object            更新衍生指标的返回结果，成功的个
                                                        数。

**表 8-747 data**

               参数                参数类型                   描述

               value             DerivativeIndexV       更新衍生指标操作返回结果。
                                 O object

**表 8-748 DerivativeIndexVO**

               参数                参数类型                   描述

               id                String                 衍生指标ID，ID字符串。更新时必填。

               name_en           String                 衍生指标英文名称。

               name_ch           String                 衍生指标名称。

               description       String                 描述，只读。

               create_by         String                 创建人。

<!-- PDF page 1642 -->

参数                  参数类型               描述

               data_type           String             字段类型。
                                                      枚举值：
                                                      ● BIGINT: 长整型
                                                      ● STRING: 字符类型
                                                      ● DATE: 日期类型

               l1_id               String             主题域分组ID，只读，ID字符串。

               l2_id               String             主题域ID。

               l3_id               String             业务对象guid，ID字符串。

               status              String             实体的发布状态，只读，创建和更新时
                                                      无需填写。
                                                      枚举值：
                                                      ● DRAFT: 草稿
                                                      ● PUBLISH_DEVELOPING: 发布待审核
                                                      ● PUBLISHED: 已发布
                                                      ● OFFLINE_DEVELOPING: 下线待审核
                                                      ● OFFLINE: 已下线
                                                      ● REJECT: 已驳回

               atomic_index_id     String             原子指标ID，ID字符串。

               time_condition_id   String             时间限定ID，ID字符串。

               time_field_id       String             时间限定关联字段ID，ID字符串。

               time_field_name     String             时间限定关联字段名称，只读。

               common_conditio     Array of           通用限定信息。
               ns                  CommonConditio
                                   nVO objects

               dimension_groups    Array of           统计维度，更新时不可修改。
                                   DerivativeIndexD
                                   imensionVO
                                   objects

               monitor             MetricMonitorV     指标监控。
                                   O object

               atomic_index        AtomicIndexVO      原子指标信息，名称、单位，只读。
                                   object

               time_condition_na   String             时间限定名称，只读。
               me

<!-- PDF page 1643 -->

参数                 参数类型               描述

               create_time        String             创建时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               update_time        String             更新时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               l1                 String             主题域分组中文名，只读，创建和更新
                                                     时无需填写。

               l2                 String             主题域中文名，只读，创建和更新时无
                                                     需填写。

               l3                 String             业务对象中文名，只读，创建和更新时
                                                     无需填写。

               summary_table_id   String             汇总表ID，只读，ID字符串。

               approval_info      ApprovalVO         审批信息,只读参数。业务对象最近一次
                                  object             的审批信息，包括审批的业务详情、审
                                                     核人信息、审核时间等。

               new_biz            BizVersionManag    业务版本管理，只读。
                                  eVO object

**表 8-749 CommonConditionVO**
               参数                 参数类型               描述

               name               String             名称。

               field_ids          Array of strings   字段id信息，格式：table_id.field_id。

               field_names        Array of strings   字段名称信息，格式：表名称.字段名
                                                     称。

               cal_exp            String             计算表达式，形如'$
                                                     {table_id.column_id} > 1'，其中table_id
                                                     表示引用字段所属表ID，column_id表示
                                                     引用字段ID。

               cal_fn_ids         Array of strings   引用函数ID，ID字符串。

               front_configs      String             前端表达式配置，用于前端数据恢复。

               id                 String             通用限定ID，只读，ID字符串。

<!-- PDF page 1644 -->

**表 8-750 DerivativeIndexDimensionVO**
               参数                参数类型              描述

               group_id          String            维度分组ID。

               role              String            维度角色。

               dimension_id      String            维度ID，ID字符串。

               hierarchies_id    String            维度层级ID，ID字符串。

               ordinal           Integer           序号，只读。

               group_name        String            维度分组名称。

               group_code        String            维度分组编码。

<!-- PDF page 1645 -->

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

<!-- PDF page 1646 -->

参数                参数类型              描述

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

               hierarchies       Array of          层级属性，只读。
                                 DimensionHierar
                                 chiesVO objects

               l1                String            主题域分组，只读。

               l2                String            主题域，只读。

               l3                String            业务对象，只读。

               l1_id             String            主题域分组ID，只读，ID字符串。

               l2_id             String            主题域ID。

               l3_id             String            业务对象ID，只读，ID字符串。

               dw_type           String            数据连接类型，对应表所在的数仓类
                                                   型，取值可以为DWS、MRS_HIVE、
                                                   POSTGRESQL、MRS_SPARK、
                                                   CLICKHOUSE、MYSQL、ORACLE和
                                                   DORIS等。

               id                String            层级的ID，只读，ID字符串。

**表 8-751 DimensionHierarchiesVO**
               参数                参数类型              描述

               id                String            编码，ID字符串。

               name              String            层级名称。

<!-- PDF page 1647 -->

参数                  参数类型               描述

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

**表 8-752 HierarchiesAttrVO**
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

               attr                DimensionAttrib    引用属性字段，只读。
                                   uteVO object

               detail_attrs        Array of           详情字段，只读。
                                   DimensionAttrib
                                   uteVO objects

<!-- PDF page 1648 -->

**表 8-753 DimensionAttributeVO**
               参数                   参数类型            描述

               id                   String          编码，ID字符串。

               dimension_id         String          维度ID，只读，ID字符串。

               code_table_field_i   String          码表属性ID，ID字符串。
               d

               name_en              String          字段名。

               name_ch              String          业务属性。

               description          String          描述。

               create_by            String          创建人。

               data_type            String          字段类型。
                                                    枚举值：
                                                    ● BIGINT: 长整型
                                                    ● STRING: 字符类型
                                                    ● DATE: 日期类型

               domain_type          String          字段类型所属域。
                                                    枚举值：
                                                    ● NUMBER: 数字类型
                                                    ● STRING: 字符类型
                                                    ● DATETIME: 日期类型
                                                    ● BLOB: 大对象(BLOB)
                                                    ● OTHER: 其它类型

               data_type_extend     String          数据类型扩展字段。

               is_primary_key       Boolean         是否主键。

               is_biz_primary       Boolean         是否业务主键。

               is_partition_key     Boolean         是否分区。

               ordinal              Integer         序号。

               not_null             Boolean         是否不为空。

               stand_row_id         String          关联的数据标准的ID，ID字符串。

               stand_row_name       String          关联的数据标准名称，只读。

               quality_infos        Array of        质量信息，只读。
                                    QualityInfoVO
                                    objects

<!-- PDF page 1649 -->

参数                    参数类型               描述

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

**表 8-754 QualityInfoVO**
               参数                    参数类型               描述

               id                    String             编码ID，ID字符串。

               table_id              String             表ID，只读，ID字符串。

               attr_id               String             属性ID，只读，ID字符串。

<!-- PDF page 1650 -->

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

<!-- PDF page 1651 -->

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

<!-- PDF page 1652 -->

**表 8-755 SecrecyLevelVO**
               参数                 参数类型               描述

               id                 String             密级ID，ID字符串。

               uuid               String             数据安全主键。

               name               String             密级名。

               slevel             Integer            密级等级。

               description        String             密级描述。

               create_by          String             创建人。

               update_by          String             更新人。

               create_time        String             创建时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               update_time        String             更新时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               new_biz            BizVersionManag    业务版本管理，只读。
                                  eVO object

**表 8-756 SelfDefinedFieldVO**
               参数                 参数类型               描述

               fd_name_ch         String             自定义项中文名。

               fd_name_en         String             自定义项英文名。

               not_null           Boolean            是否必填。

               fd_value           String             属性值。

**表 8-757 MetricMonitorVO**
               参数                 参数类型               描述

               id                 String             编码，ID字符串。

               other_metric_ids   Array of strings   其他指标ID，ID字符串。

               other_metric_nam   Array of strings   其他指标名称，只读。
               es

<!-- PDF page 1653 -->

参数                参数类型               描述

               other_compound_   Array of strings   其他复合指标ID。
               metric_ids

               other_compound_   Array of strings   其他复合指标名称。
               metric_names

               expression        String             告警表达式。

               metric_id         String             指标ID，ID字符串。

               front_configs     String             前端表达式配置，用于前端数据恢复。

               metric_type       String             指标类型。

**表 8-758 AtomicIndexVO**
               参数                参数类型               描述

               id                String             编码，ID字符串。

               name_en           String             原子指标英文名。

               name_ch           String             原子指标英文名。

               description       String             描述。

               create_by         String             创建人。

               cal_exp           String             计算表达式，形如'sum($
                                                    {fact_column_id})'，其中
                                                    fact_column_id表示引用事实表中的字段
                                                    ID。

               cal_fn_ids        Array of strings   引用函数ID，ID字符串。

               l1_id             String             主题域分组ID，只读，ID字符串。

               l2_id             String             主题域ID。

               l3_id             String             业务对象guid，ID字符串。

               table_id          String             事实表ID，ID字符串。

               tb_name           String             事实表名称。

               dw_type           String             数据连接类型，对应表所在的数仓类
                                                    型，取值可以为DWS、MRS_HIVE、
                                                    POSTGRESQL、MRS_SPARK、
                                                    CLICKHOUSE、MYSQL、ORACLE和
                                                    DORIS等。

               field_ids         Array of strings   字段ID信息，ID字符串。

               field_names       Array of strings   字段名称信息。

<!-- PDF page 1654 -->

参数       参数类型       描述

               status   String     实体的发布状态，只读，创建和更新时
                                   无需填写。
                                   枚举值：
                                   ● DRAFT: 草稿
                                   ● PUBLISH_DEVELOPING: 发布待审核
                                   ● PUBLISHED: 已发布
                                   ● OFFLINE_DEVELOPING: 下线待审核
                                   ● OFFLINE: 已下线
                                   ● REJECT: 已驳回

<!-- PDF page 1655 -->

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

<!-- PDF page 1656 -->

参数                  参数类型              描述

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

               create_time         String            创建时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               update_time         String            更新时间，只读，格式遵循RFC3339，
                                                     精确到秒，UTC时区，即yyyy-mm-
                                                     ddTHH:MM:SSZ，如
                                                     1970-01-01T00:00:00Z。

               l1                  String            主题域分组中文名，只读，创建和更新
                                                     时无需填写。

               l2                  String            主题域中文名，只读，创建和更新时无
                                                     需填写。

               l3                  String            业务对象中文名，只读，创建和更新时
                                                     无需填写。

               approval_info       ApprovalVO        审批信息,只读参数。业务对象最近一次
                                   object            的审批信息，包括审批的业务详情、审
                                                     核人信息、审核时间等。

               new_biz             BizVersionManag   业务版本管理，只读。
                                   eVO object

**表 8-759 ApprovalVO**
               参数                  参数类型              描述

               id                  String            审批单ID，ID字符串。

<!-- PDF page 1657 -->

参数          参数类型       描述

               tenant_id   String     项目ID，获取方式参考接口路径参数
                                      “project_id”。

               name_ch     String     业务中文名。

               name_en     String     业务英文名。

               biz_id      String     业务ID，ID字符串。

<!-- PDF page 1658 -->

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

<!-- PDF page 1659 -->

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

<!-- PDF page 1660 -->

参数               参数类型       描述

               create_by        String     创建者。

               l1               String     主题域分组中文名，只读，创建和更新
                                           时无需填写。

               l2               String     主题域中文名，只读，创建和更新时无
                                           需填写。

               l3               String     业务对象中文名，只读，创建和更新时
                                           无需填写。

               approval_time    String     审核时间。

               approver         String     审核人。

               email            String     审核人邮箱。

               msg              String     审核信息。

               directory_path   String     目录树。

**表 8-760 BizVersionManageVO**
               参数               参数类型       描述

               id               String     ID信息，ID字符串。

<!-- PDF page 1661 -->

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

<!-- PDF page 1662 -->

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

              状态码：400

<!-- PDF page 1663 -->

**表 8-761 响应 Body 参数**

                  参数                       参数类型                      描述

                  error_code               String                    错误码，如DS.6000，请求处理失败。

                  error_msg                String                    错误信息。

                  data                     Object                    返回的数据信息。

              状态码：401

**表 8-762 响应 Body 参数**

                  参数                       参数类型                      描述

                  error_code               String                    错误码，如DS.6000，请求处理失败。

                  error_msg                String                    错误信息。

                  data                     Object                    返回的数据信息。

              状态码：403

**表 8-763 响应 Body 参数**

                  参数                       参数类型                      描述

                  error_code               String                    错误码，如DS.6000，请求处理失败。

                  error_msg                String                    错误信息。

                  data                     Object                    返回的数据信息。

## 请求示例
              根据传入的参数，更新衍生指标。
              PUT https://{endpoint}/v2/{project_id}/design/derivative-indexs

              {
                  "id" : "1300493984245886976",
                  "name_en" : "sum_total_amount",
                  "name_ch" : "总车费(供应商,行程订单.车费)",
                  "data_type" : "STRING",
                  "l3_id" : "1169309252771299328",
                  "atomic_index_id" : "1170005876631875584",
                  "time_condition_id" : null,
                  "time_field_id" : null,
                  "common_conditions" : [ ],
                  "dimension_groups" : [ {
                    "ordinal" : 1,
                    "biz_type" : "DIMENSION",
                    "group_id" : "1169322847009742848",

<!-- PDF page 1664 -->

"dimension_id" : "1169322847009742848",
                    "role" : null,
                    "hierarchies_id" : null
                  }, {
                    "ordinal" : 2,
                    "biz_type" : "DEGENERATE_DIMENSION",
                    "group_id" : "1169329693619625984.1169329693695123463",
                    "dimension_id" : null,
                    "role" : null,
                    "hierarchies_id" : null
                  } ],
                  "monitor" : null,
                  "description" : ""
              }

## 响应示例
              状态码：200
              Success，返回data数据是 DerivativeIndexVO。
              {
                  "value" : {
                   "id" : "1300493984245886976",
                   "name_en" : "sum_total_amount",
                   "name_ch" : "总车费(供应商,行程订单.车费)",
                   "description" : "",
                   "create_by" : "test_user",
                   "data_type" : "STRING",
                   "l1_id" : null,
                   "l2_id" : null,
                   "l3_id" : "1169309252771299328",
                   "status" : "DRAFT",
                   "atomic_index_id" : "1170005876631875584",
                   "time_condition_id" : null,
                   "time_field_id" : null,
                   "time_field_name" : null,
                   "common_conditions" : [ ],
                   "dimension_groups" : [ {
                     "group_id" : "1169322847009742848",
                     "role" : null,
                     "dimension_id" : "1169322847009742848",
                     "hierarchies_id" : null,
                     "ordinal" : 1,
                     "group_name" : null,
                     "group_code" : null,
                     "biz_type" : "DIMENSION",
                     "hierarchies" : null,
                     "l1" : null,
                     "l2" : null,
                     "l3" : null,
                     "l1_id" : null,
                     "l2_id" : null,
                     "l3_id" : null,
                     "dw_type" : null,
                     "id" : null,
                     "from_public" : null
                   }, {
                     "group_id" : "1169329693619625984.1169329693695123463",
                     "role" : null,
                     "dimension_id" : null,
                     "hierarchies_id" : null,
                     "ordinal" : 2,
                     "group_name" : null,
                     "group_code" : null,
                     "biz_type" : "DEGENERATE_DIMENSION",
                     "hierarchies" : null,
                     "l1" : null,
                     "l2" : null,

<!-- PDF page 1665 -->

"l3" : null,
                        "l1_id" : null,
                        "l2_id" : null,
                        "l3_id" : null,
                        "dw_type" : null,
                        "id" : null,
                        "from_public" : null
                      } ],
                      "monitor" : null,
                      "atomic_index" : null,
                      "time_condition_name" : null,
                      "create_time" : "2024-10-28T16:18:48+08:00",
                      "update_time" : "2024-10-28T17:40:14.903+08:00",
                      "l1" : null,
                      "l2" : null,
                      "l3" : null,
                      "summary_table_id" : null,
                      "approval_info" : null,
                      "new_biz" : null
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
              根据传入的参数，更新衍生指标。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

<!-- PDF page 1666 -->

import java.util.List;
              import java.util.ArrayList;

              public class UpdateDesignDerivativeIndexSolution {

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
                      UpdateDesignDerivativeIndexRequest request = new UpdateDesignDerivativeIndexRequest();
                      DerivativeIndexVO body = new DerivativeIndexVO();
                      List<DerivativeIndexDimensionVO> listbodyDimensionGroups = new ArrayList<>();
                      listbodyDimensionGroups.add(
                          new DerivativeIndexDimensionVO()
                            .withGroupId("1169322847009742848")
                            .withDimensionId("1169322847009742848")
                            .withOrdinal(1)
                            .withBizType(DerivativeIndexDimensionVO.BizTypeEnum.fromValue("DIMENSION"))
                      );
                      listbodyDimensionGroups.add(
                          new DerivativeIndexDimensionVO()
                            .withGroupId("1169329693619625984.1169329693695123463")
                            .withOrdinal(2)
                            .withBizType(DerivativeIndexDimensionVO.BizTypeEnum.fromValue("DEGENERATE_DIMENSION")
              )
                      );
                      body.withDimensionGroups(listbodyDimensionGroups);
                      body.withAtomicIndexId("1170005876631875584");
                      body.withL3Id("1169309252771299328");
                      body.withDataType("STRING");
                      body.withDescription("");
                      body.withNameCh("总车费(供应商,行程订单.车费)");
                      body.withNameEn("sum_total_amount");
                      body.withId("1300493984245886976");
                      request.withBody(body);
                      try {
                         UpdateDesignDerivativeIndexResponse response = client.updateDesignDerivativeIndex(request);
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

<!-- PDF page 1667 -->

## Python
              根据传入的参数，更新衍生指标。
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
                   request = UpdateDesignDerivativeIndexRequest()
                   listDimensionGroupsbody = [
                       DerivativeIndexDimensionVO(
                          group_id="1169322847009742848",
                          dimension_id="1169322847009742848",
                          ordinal=1,
                          biz_type="DIMENSION"
                       ),
                       DerivativeIndexDimensionVO(
                          group_id="1169329693619625984.1169329693695123463",
                          ordinal=2,
                          biz_type="DEGENERATE_DIMENSION"
                       )
                   ]
                   request.body = DerivativeIndexVO(
                       dimension_groups=listDimensionGroupsbody,
                       atomic_index_id="1170005876631875584",
                       l3_id="1169309252771299328",
                       data_type="STRING",
                       description="",
                       name_ch="总车费(供应商,行程订单.车费)",
                       name_en="sum_total_amount",
                       id="1300493984245886976"
                   )
                   response = client.update_design_derivative_index(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据传入的参数，更新衍生指标。
              package main

<!-- PDF page 1668 -->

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

                request := &model.UpdateDesignDerivativeIndexRequest{}
                dimensionIdDimensionGroups:= "1169322847009742848"
                ordinalDimensionGroups:= int32(1)
                bizTypeDimensionGroups:= model.GetDerivativeIndexDimensionVoBizTypeEnum().DIMENSION
                ordinalDimensionGroups1:= int32(2)
                bizTypeDimensionGroups1:=
              model.GetDerivativeIndexDimensionVoBizTypeEnum().DEGENERATE_DIMENSION
                var listDimensionGroupsbody = []model.DerivativeIndexDimensionVo{
                    {
                        GroupId: "1169322847009742848",
                        DimensionId: &dimensionIdDimensionGroups,
                        Ordinal: &ordinalDimensionGroups,
                        BizType: &bizTypeDimensionGroups,
                    },
                    {
                        GroupId: "1169329693619625984.1169329693695123463",
                        Ordinal: &ordinalDimensionGroups1,
                        BizType: &bizTypeDimensionGroups1,
                    },
                }
                dataTypeDerivativeIndexVo:= "STRING"
                descriptionDerivativeIndexVo:= ""
                idDerivativeIndexVo:= "1300493984245886976"
                request.Body = &model.DerivativeIndexVo{
                    DimensionGroups: &listDimensionGroupsbody,
                    AtomicIndexId: "1170005876631875584",
                    L3Id: "1169309252771299328",
                    DataType: &dataTypeDerivativeIndexVo,
                    Description: &descriptionDerivativeIndexVo,
                    NameCh: "总车费(供应商,行程订单.车费)",
                    NameEn: "sum_total_amount",
                    Id: &idDerivativeIndexVo,
                }
                response, err := client.UpdateDesignDerivativeIndex(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)

<!-- PDF page 1669 -->

}
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码          描述

                  200          Success，返回data数据是 DerivativeIndexVO。

                  400          BadRequest

                  401          Unauthorized

                  403          Forbidden
