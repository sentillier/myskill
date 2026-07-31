---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "复合指标接口"
operation_id: "UpdateDesignCompoundMetric"
method: "PUT"
path: "/v2/{project_id}/design/compound-metrics"
risk_level: "write"
deprecated: false
source_pages: [1744, 1745, 1746, 1747, 1748, 1749, 1750, 1751, 1752, 1753, 1754, 1755, 1756, 1757, 1758, 1759, 1760, 1761, 1762, 1763, 1764, 1765, 1766, 1767, 1768, 1769]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.14.3 更新复合指标 - UpdateDesignCompoundMetric

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1744 -->

## 功能介绍
              根据参数，更新复合指标。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/design/compound-metrics

**表 8-821 路径参数**

               参数              是否必选           参数类型           描述

               project_id      是              String         项目ID，获取方法请参见项目ID
                                                             和账号ID。

## 请求参数

**表 8-822 请求 Header 参数**

               参数              是否必选           参数类型           描述

               X-Auth-Token    是              String         IAM Token，通过调用IAM服务
                                                             获取用户Token接口获取（响应
                                                             消息头中X-Subject-Token的
                                                             值）
                                                             使用Token认证时必选。

<!-- PDF page 1745 -->

参数             是否必选       参数类型     描述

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

**表 8-823 请求 Body 参数**
               参数             是否必选       参数类型     描述

               id             否          String   复合指标ID，ID字符串。更新时
                                                  必填。

               name_en        是          String   复合指标英文名称。

               name_ch        是          String   复合指标名称。

               description    否          String   描述

               dimension_gr   是          String   统计维度ID，更新时不可修改此
               oup                                值。

               compound_ty    是          String   复合指标类型。
               pe                                 枚举值：
                                                  ● EXPRESSION: 表达式
                                                  ● PERIODICITY_VALUED_CO
                                                    MPARISON: 环比增长率
                                                  ● INTERVAL_VALUED_COMPA
                                                    RISON: 同比增长率

               comparison_t   否          String   同比配置，复合指标类型为“同
               ype                                比增长率”时必填。
                                                  枚举值：
                                                  ● YEAR_TO_YEAR: 年同比
                                                  ● MONTH_TO_MONTH: 月同
                                                    比
                                                  ● WEEK_TO_WEEK: 周同比

<!-- PDF page 1746 -->

参数             是否必选       参数类型       描述

               metric_ids     否          Array of   设定衍生指标，复合指标类型为
                                         strings    “同比增长率”或“环比增长
                                                    率”时必填，ID字符串。

               metric_names   否          Array of   指标名称信息。
                                         strings

               compound_m     否          Array of   复合指标信息，ID字符串。
               etric_ids                 strings

               compound_m     否          Array of   复合指标名称信息。
               etric_names               strings

               cal_fn_ids     否          Array of   引用函数ID，ID字符串。
                                         strings

               cal_exp        否          String     计算表达式，复合指标类型为
                                                    “表达式”时必填。形如$
                                                    {index_id} + $
                                                    {compound#index_id}，其中
                                                    index_id代表引用的衍生指标
                                                    ID，compound#index_id代表
                                                    引用的复合指标ID。

               l2_id          否          String     主题域ID。

               l3_id          是          String     业务对象ID，ID字符串。

               data_type      是          String     字段类型。
                                                    枚举值：
                                                    ● BIGINT: 长整型
                                                    ● STRING: 字符类型
                                                    ● DATE: 日期类型

               create_by      否          String     创建人。

               update_by      否          String     更新人。

               status         否          String     实体的发布状态，只读，创建和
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

<!-- PDF page 1747 -->

参数              是否必选       参数类型           描述

               approval_info   否          ApprovalVO     审批信息,只读参数。业务对象
                                          object         最近一次的审批信息，包括审批
                                                         的业务详情、审核人信息、审核
                                                         时间等。

               new_biz         否          BizVersionMa   业务版本管理，只读。
                                          nageVO
                                          object

               monitor         否          MetricMonit    指标监控信息。
                                          orVO object

               l1              否          String         主题域分组中文名，只读，创建
                                                         和更新时无需填写。

               l2              否          String         主题域中文名，只读，创建和更
                                                         新时无需填写。

               l3              否          String         业务对象中文名，只读，创建和
                                                         更新时无需填写。

**表 8-824 ApprovalVO**
               参数              是否必选       参数类型           描述

               id              否          String         审批单ID，ID字符串。

               tenant_id       否          String         项目ID，获取方式参考接口路径
                                                         参数“project_id”。

               name_ch         否          String         业务中文名。

               name_en         否          String         业务英文名。

               biz_id          否          String         业务ID，ID字符串。

<!-- PDF page 1748 -->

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

<!-- PDF page 1749 -->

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

<!-- PDF page 1750 -->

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

<!-- PDF page 1751 -->

**表 8-825 BizVersionManageVO**
               参数           是否必选           参数类型     描述

               id           否              String   ID信息，ID字符串。

<!-- PDF page 1752 -->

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

<!-- PDF page 1753 -->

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

<!-- PDF page 1754 -->

参数               是否必选              参数类型            描述

               status           否                 String          实体的发布状态，只读，创建和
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

**表 8-826 MetricMonitorVO**

               参数               是否必选              参数类型            描述

               id               否                 String          编码，ID字符串。

               other_metric_i   否                 Array of        其他指标ID，ID字符串。
               ds                                 strings

               other_compo      否                 Array of        其他复合指标ID。
               und_metric_id                      strings
               s

               expression       否                 String          告警表达式。

               metric_id        否                 String          指标ID，ID字符串。

               front_configs    否                 String          前端表达式配置，用于前端数据
                                                                  恢复。

               metric_type      否                 String          指标类型。

## 响应参数
              状态码：200

**表 8-827 响应 Body 参数**

               参数                   参数类型                     描述

               data                 data object              更新复合指标的返回结果，成功的个
                                                             数。

<!-- PDF page 1755 -->

**表 8-828 data**

               参数                参数类型               描述

               value             CompoundMetric     更新复合指标操作返回结果。
                                 VO object

**表 8-829 CompoundMetricVO**

               参数                参数类型               描述

               id                String             复合指标ID，ID字符串。更新时必填。

               name_en           String             复合指标英文名称。

               name_ch           String             复合指标名称。

               description       String             描述

               dimension_group   String             统计维度ID，更新时不可修改此值。

               group_name        String             颗粒度名称，只读。

               group_code        String             颗粒度编码，只读。

               compound_type     String             复合指标类型。
                                                    枚举值：
                                                    ● EXPRESSION: 表达式
                                                    ● PERIODICITY_VALUED_COMPARISO
                                                      N: 环比增长率
                                                    ● INTERVAL_VALUED_COMPARISON:
                                                      同比增长率

               comparison_type   String             同比配置，复合指标类型为“同比增长
                                                    率”时必填。
                                                    枚举值：
                                                    ● YEAR_TO_YEAR: 年同比
                                                    ● MONTH_TO_MONTH: 月同比
                                                    ● WEEK_TO_WEEK: 周同比

               metric_ids        Array of strings   设定衍生指标，复合指标类型为“同比
                                                    增长率”或“环比增长率”时必填，ID
                                                    字符串。

               metric_names      Array of strings   指标名称信息。

               compound_metric   Array of strings   复合指标信息，ID字符串。
               _ids

               compound_metric   Array of strings   复合指标名称信息。
               _names

               cal_fn_ids        Array of strings   引用函数ID，ID字符串。

<!-- PDF page 1756 -->

参数              参数类型              描述

               cal_exp         String            计算表达式，复合指标类型为“表达
                                                 式”时必填。形如${index_id} + $
                                                 {compound#index_id}，其中index_id代
                                                 表引用的衍生指标ID，
                                                 compound#index_id代表引用的复合指
                                                 标ID。

               l1_id           String            主题域分组ID，只读，ID字符串。

               l2_id           String            主题域ID。

               l3_id           String            业务对象ID，ID字符串。

               data_type       String            字段类型。
                                                 枚举值：
                                                 ● BIGINT: 长整型
                                                 ● STRING: 字符类型
                                                 ● DATE: 日期类型

               create_by       String            创建人。

               update_by       String            更新人。

               status          String            实体的发布状态，只读，创建和更新时
                                                 无需填写。
                                                 枚举值：
                                                 ● DRAFT: 草稿
                                                 ● PUBLISH_DEVELOPING: 发布待审核
                                                 ● PUBLISHED: 已发布
                                                 ● OFFLINE_DEVELOPING: 下线待审核
                                                 ● OFFLINE: 已下线
                                                 ● REJECT: 已驳回

               create_time     String            创建时间，只读，格式遵循RFC3339，
                                                 精确到秒，UTC时区，即yyyy-mm-
                                                 ddTHH:MM:SSZ，如
                                                 1970-01-01T00:00:00Z。

               update_time     String            更新时间，只读，格式遵循RFC3339，
                                                 精确到秒，UTC时区，即yyyy-mm-
                                                 ddTHH:MM:SSZ，如
                                                 1970-01-01T00:00:00Z。

               approval_info   ApprovalVO        审批信息,只读参数。业务对象最近一次
                               object            的审批信息，包括审批的业务详情、审
                                                 核人信息、审核时间等。

               new_biz         BizVersionManag   业务版本管理，只读。
                               eVO object

<!-- PDF page 1757 -->

参数                  参数类型             描述

               monitor             MetricMonitorV   指标监控信息。
                                   O object

               l1                  String           主题域分组中文名，只读，创建和更新
                                                    时无需填写。

               l2                  String           主题域中文名，只读，创建和更新时无
                                                    需填写。

               l3                  String           业务对象中文名，只读，创建和更新时
                                                    无需填写。

               summary_table_id    String           汇总表ID，只读，ID字符串。

**表 8-830 ApprovalVO**
               参数                  参数类型             描述

               id                  String           审批单ID，ID字符串。

               tenant_id           String           项目ID，获取方式参考接口路径参数
                                                    “project_id”。

               name_ch             String           业务中文名。

               name_en             String           业务英文名。

               biz_id              String           业务ID，ID字符串。

<!-- PDF page 1758 -->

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

<!-- PDF page 1759 -->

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

<!-- PDF page 1760 -->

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

**表 8-831 BizVersionManageVO**
               参数               参数类型       描述

               id               String     ID信息，ID字符串。

<!-- PDF page 1761 -->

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

<!-- PDF page 1762 -->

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

<!-- PDF page 1763 -->

**表 8-832 MetricMonitorVO**

               参数                 参数类型               描述

               id                 String             编码，ID字符串。

               other_metric_ids   Array of strings   其他指标ID，ID字符串。

               other_metric_nam   Array of strings   其他指标名称，只读。
               es

               other_compound_    Array of strings   其他复合指标ID。
               metric_ids

               other_compound_    Array of strings   其他复合指标名称。
               metric_names

               expression         String             告警表达式。

               metric_id          String             指标ID，ID字符串。

               front_configs      String             前端表达式配置，用于前端数据恢复。

               metric_type        String             指标类型。

              状态码：400

**表 8-833 响应 Body 参数**

               参数                 参数类型               描述

               error_code         String             错误码，如DS.6000，请求处理失败。

               error_msg          String             错误信息。

               data               Object             返回的数据信息。

              状态码：401

**表 8-834 响应 Body 参数**

               参数                 参数类型               描述

               error_code         String             错误码，如DS.6000，请求处理失败。

               error_msg          String             错误信息。

               data               Object             返回的数据信息。

              状态码：403

<!-- PDF page 1764 -->

**表 8-835 响应 Body 参数**
                  参数                      参数类型                     描述

                  error_code              String                   错误码，如DS.6000，请求处理失败。

                  error_msg               String                   错误信息。

                  data                    Object                   返回的数据信息。

## 请求示例
              根据下列参数，更新复合指标。
              PUT https://{endpoint}/v2/{project_id}/design/compound-metrics

              {
                  "id" : "1300537267533774848",
                  "name_ch" : "测试复合指标",
                  "name_en" : "test_compound_index",
                  "l3_id" : "1169309252771299328",
                  "dimension_group" : "1169322847009742848",
                  "data_type" : "STRING",
                  "compound_type" : "EXPRESSION",
                  "monitor" : {
                    "id" : null,
                    "other_metric_ids" : [ ],
                    "other_compound_metric_ids" : [ ],
                    "expression" : "",
                    "metric_id" : "1300537267533774848",
                    "metric_type" : "COMPOUND_METRIC"
                  },
                  "description" : "",
                  "metric_ids" : [ "1300493917942329344", "1268168163686780928", "1181167466668310528" ],
                  "compound_metric_ids" : [ ],
                  "cal_exp" : "${1300493917942329344}+${1268168163686780928}+${1181167466668310528}"
              }

## 响应示例
              状态码：200
              Success，返回data数据是 CompoundMetricVO。
              {
                  "value" : {
                   "id" : "1300537267533774848",
                   "name_en" : "test_compound_index",
                   "name_ch" : "测试复合指标",
                   "description" : "",
                   "dimension_group" : "1169322847009742848",
                   "group_name" : null,
                   "group_code" : null,
                   "compound_type" : "EXPRESSION",
                   "comparison_type" : null,
                   "metric_ids" : [ "1300493917942329344", "1268168163686780928", "1181167466668310528" ],
                   "metric_names" : null,
                   "compound_metric_ids" : [ ],
                   "compound_metric_names" : null,
                   "cal_fn_ids" : null,
                   "cal_exp" : "${1300493917942329344}+${1268168163686780928}+${1181167466668310528}",
                   "l1_id" : null,
                   "l2_id" : null,
                   "l3_id" : "1169309252771299328",

<!-- PDF page 1765 -->

"data_type" : "STRING",
                      "create_by" : "test_user",
                      "update_by" : "test_user",
                      "status" : "DRAFT",
                      "create_time" : "2024-10-28T19:10:47+08:00",
                      "update_time" : "2024-10-28T19:20:23.085+08:00",
                      "approval_info" : null,
                      "new_biz" : null,
                      "monitor" : null,
                      "l1" : null,
                      "l2" : null,
                      "l3" : null,
                      "summary_table_id" : null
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
              根据下列参数，更新复合指标。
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

              public class UpdateDesignCompoundMetricSolution {

<!-- PDF page 1766 -->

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
                      UpdateDesignCompoundMetricRequest request = new UpdateDesignCompoundMetricRequest();
                      CompoundMetricVO body = new CompoundMetricVO();
                      MetricMonitorVO monitorbody = new MetricMonitorVO();
                      monitorbody.withExpression("")
                          .withMetricId("1300537267533774848")
                          .withMetricType(MetricMonitorVO.MetricTypeEnum.fromValue("COMPOUND_METRIC"));
                      List<String> listbodyMetricIds = new ArrayList<>();
                      listbodyMetricIds.add("1300493917942329344");
                      listbodyMetricIds.add("1268168163686780928");
                      listbodyMetricIds.add("1181167466668310528");
                      body.withMonitor(monitorbody);
                      body.withDataType("STRING");
                      body.withL3Id("1169309252771299328");
                      body.withCalExp("${1300493917942329344}+${1268168163686780928}+${1181167466668310528}");
                      body.withMetricIds(listbodyMetricIds);
                      body.withCompoundType(CompoundMetricVO.CompoundTypeEnum.fromValue("EXPRESSION"));
                      body.withDimensionGroup("1169322847009742848");
                      body.withDescription("");
                      body.withNameCh("测试复合指标");
                      body.withNameEn("test_compound_index");
                      body.withId("1300537267533774848");
                      request.withBody(body);
                      try {
                          UpdateDesignCompoundMetricResponse response = client.updateDesignCompoundMetric(request);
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
              根据下列参数，更新复合指标。
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkdataartsstudio.v1.region.dataartsstudio_region import DataArtsStudioRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkdataartsstudio.v1 import *

<!-- PDF page 1767 -->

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
                   request = UpdateDesignCompoundMetricRequest()
                   monitorbody = MetricMonitorVO(
                       expression="",
                       metric_id="1300537267533774848",
                       metric_type="COMPOUND_METRIC"
                   )
                   listMetricIdsbody = [
                       "1300493917942329344",
                       "1268168163686780928",
                       "1181167466668310528"
                   ]
                   request.body = CompoundMetricVO(
                       monitor=monitorbody,
                       data_type="STRING",
                       l3_id="1169309252771299328",
                       cal_exp="${1300493917942329344}+${1268168163686780928}+${1181167466668310528}",
                       metric_ids=listMetricIdsbody,
                       compound_type="EXPRESSION",
                       dimension_group="1169322847009742848",
                       description="",
                       name_ch="测试复合指标",
                       name_en="test_compound_index",
                       id="1300537267533774848"
                   )
                   response = client.update_design_compound_metric(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据下列参数，更新复合指标。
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

<!-- PDF page 1768 -->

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

                 request := &model.UpdateDesignCompoundMetricRequest{}
                 expressionMonitor:= ""
                 metricIdMonitor:= "1300537267533774848"
                 metricTypeMonitor:= model.GetMetricMonitorVoMetricTypeEnum().COMPOUND_METRIC
                 monitorbody := &model.MetricMonitorVo{
                     Expression: &expressionMonitor,
                     MetricId: &metricIdMonitor,
                     MetricType: &metricTypeMonitor,
                 }
                 var listMetricIdsbody = []string{
                     "1300493917942329344",
                     "1268168163686780928",
                     "1181167466668310528",
                 }
                 calExpCompoundMetricVo:= "${1300493917942329344}+${1268168163686780928}+
              ${1181167466668310528}"
                 descriptionCompoundMetricVo:= ""
                 idCompoundMetricVo:= "1300537267533774848"
                 request.Body = &model.CompoundMetricVo{
                     Monitor: monitorbody,
                     DataType: "STRING",
                     L3Id: "1169309252771299328",
                     CalExp: &calExpCompoundMetricVo,
                     MetricIds: &listMetricIdsbody,
                     CompoundType: model.GetCompoundMetricVoCompoundTypeEnum().EXPRESSION,
                     DimensionGroup: "1169322847009742848",
                     Description: &descriptionCompoundMetricVo,
                     NameCh: "测试复合指标",
                     NameEn: "test_compound_index",
                     Id: &idCompoundMetricVo,
                 }
                 response, err := client.UpdateDesignCompoundMetric(request)
                 if err == nil {
                     fmt.Printf("%+v\n", response)
                 } else {
                     fmt.Println(err)
                 }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 1769 -->

## 状态码
               状态码          描述

               200          Success，返回data数据是 CompoundMetricVO。

               400          BadRequest

               401          Unauthorized

               403          Forbidden
