---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "原子指标接口"
operation_id: "UpdateDesignAtomicIndex"
method: "PUT"
path: "/v2/{project_id}/design/atomic-indexs"
risk_level: "write"
deprecated: false
source_pages: [1529, 1530, 1531, 1532, 1533, 1534, 1535, 1536, 1537, 1538, 1539, 1540, 1541, 1542, 1543, 1544, 1545, 1546, 1547, 1548, 1549, 1550, 1551, 1552, 1553, 1554, 1555]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.12.3 更新原子指标 - UpdateDesignAtomicIndex

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1529 -->

## 功能介绍
              更新单个原子指标。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/design/atomic-indexs

**表 8-669 路径参数**

               参数              是否必选            参数类型       描述

               project_id      是               String     项目ID，获取方法请参见项目ID
                                                          和账号ID。

## 请求参数

**表 8-670 请求 Header 参数**

               参数              是否必选            参数类型       描述

               X-Auth-Token    是               String     IAM Token，通过调用IAM服务
                                                          获取用户Token接口获取（响应
                                                          消息头中X-Subject-Token的
                                                          值）
                                                          使用Token认证时必选。

               workspace       是               String     工作空间ID，获取方法请参见实
                                                          例ID和工作空间ID。

               X-Project-Id    否               String     项目ID，获取方法请参见项目ID
                                                          和账号ID。
                                                          多project场景采用AK/SK认证的
                                                          接口请求，则该字段必选。

<!-- PDF page 1530 -->

参数             是否必选       参数类型       描述

               Content-Type   否          String     默认值：application/
                                                    json;charset=UTF-8
                                                    可选，有Body体的情况下必
                                                    选，没有Body体则无需填写和
                                                    校验。

**表 8-671 请求 Body 参数**
               参数             是否必选       参数类型       描述

               id             否          String     编码，ID字符串。

               name_en        是          String     原子指标英文名。

               name_ch        是          String     原子指标英文名。

               description    否          String     描述。

               create_by      否          String     创建人。

               cal_exp        是          String     计算表达式，形如'sum($
                                                    {fact_column_id})'，其中
                                                    fact_column_id表示引用事实表
                                                    中的字段ID。

               cal_fn_ids     否          Array of   引用函数ID，ID字符串。
                                         strings

               l2_id          否          String     主题域ID。

               l3_id          是          String     业务对象guid，ID字符串。

               table_id       是          String     事实表ID，ID字符串。

               tb_name        否          String     事实表名称。

               field_ids      是          Array of   字段ID信息，ID字符串。
                                         strings

               field_names    否          Array of   字段名称信息。
                                         strings

<!-- PDF page 1531 -->

参数       是否必选       参数类型     描述

               status   否          String   实体的发布状态，只读，创建和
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

<!-- PDF page 1532 -->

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

<!-- PDF page 1533 -->

参数              是否必选       参数类型           描述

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

               l1              否          String         主题域分组中文名，只读，创建
                                                         和更新时无需填写。

               l2              否          String         主题域中文名，只读，创建和更
                                                         新时无需填写。

               l3              否          String         业务对象中文名，只读，创建和
                                                         更新时无需填写。

               approval_info   否          ApprovalVO     审批信息,只读参数。业务对象
                                          object         最近一次的审批信息，包括审批
                                                         的业务详情、审核人信息、审核
                                                         时间等。

               new_biz         否          BizVersionMa   业务版本管理，只读。
                                          nageVO
                                          object

<!-- PDF page 1534 -->

**表 8-672 ApprovalVO**
               参数           是否必选       参数类型     描述

               id           否          String   审批单ID，ID字符串。

               tenant_id    否          String   项目ID，获取方式参考接口路径
                                                参数“project_id”。

               name_ch      否          String   业务中文名。

               name_en      否          String   业务英文名。

               biz_id       否          String   业务ID，ID字符串。

<!-- PDF page 1535 -->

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

<!-- PDF page 1536 -->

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

<!-- PDF page 1537 -->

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

<!-- PDF page 1538 -->

**表 8-673 BizVersionManageVO**
               参数           是否必选           参数类型     描述

               id           否              String   ID信息，ID字符串。

<!-- PDF page 1539 -->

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

<!-- PDF page 1540 -->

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

<!-- PDF page 1541 -->

参数            是否必选              参数类型           描述

               status        否                 String         实体的发布状态，只读，创建和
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

**表 8-674 响应 Body 参数**
               参数                参数类型                   描述

               data              data object            返回数据。

**表 8-675 data**
               参数                参数类型                   描述

               value             AtomicIndexVO          返回的数据信息。
                                 object

**表 8-676 AtomicIndexVO**
               参数                参数类型                   描述

               id                String                 编码，ID字符串。

               name_en           String                 原子指标英文名。

               name_ch           String                 原子指标英文名。

               description       String                 描述。

               create_by         String                 创建人。

<!-- PDF page 1542 -->

参数            参数类型               描述

               cal_exp       String             计算表达式，形如'sum($
                                                {fact_column_id})'，其中
                                                fact_column_id表示引用事实表中的字段
                                                ID。

               cal_fn_ids    Array of strings   引用函数ID，ID字符串。

               l1_id         String             主题域分组ID，只读，ID字符串。

               l2_id         String             主题域ID。

               l3_id         String             业务对象guid，ID字符串。

               table_id      String             事实表ID，ID字符串。

               tb_name       String             事实表名称。

               dw_type       String             数据连接类型，对应表所在的数仓类
                                                型，取值可以为DWS、MRS_HIVE、
                                                POSTGRESQL、MRS_SPARK、
                                                CLICKHOUSE、MYSQL、ORACLE和
                                                DORIS等。

               field_ids     Array of strings   字段ID信息，ID字符串。

               field_names   Array of strings   字段名称信息。

               status        String             实体的发布状态，只读，创建和更新时
                                                无需填写。
                                                枚举值：
                                                ● DRAFT: 草稿
                                                ● PUBLISH_DEVELOPING: 发布待审核
                                                ● PUBLISHED: 已发布
                                                ● OFFLINE_DEVELOPING: 下线待审核
                                                ● OFFLINE: 已下线
                                                ● REJECT: 已驳回

<!-- PDF page 1543 -->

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

<!-- PDF page 1544 -->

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

**表 8-677 ApprovalVO**
               参数                  参数类型              描述

               id                  String            审批单ID，ID字符串。

<!-- PDF page 1545 -->

参数          参数类型       描述

               tenant_id   String     项目ID，获取方式参考接口路径参数
                                      “project_id”。

               name_ch     String     业务中文名。

               name_en     String     业务英文名。

               biz_id      String     业务ID，ID字符串。

<!-- PDF page 1546 -->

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

<!-- PDF page 1547 -->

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

<!-- PDF page 1548 -->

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

**表 8-678 BizVersionManageVO**
               参数               参数类型       描述

               id               String     ID信息，ID字符串。

<!-- PDF page 1549 -->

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

<!-- PDF page 1550 -->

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

<!-- PDF page 1551 -->

**表 8-679 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

              状态码：401

**表 8-680 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

              状态码：403

**表 8-681 响应 Body 参数**

                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DS.6000，请求处理失败。

                  error_msg                String                   错误信息。

                  data                     Object                   返回的数据信息。

## 请求示例
              根据下列参数，更新原子指标。
              PUT https://{endpoint}/v2/{project_id}/design/atomic-indexs

              {
                  "id" : "1227990857618227200",
                  "name_ch" : "test_update_atomic_index",
                  "name_en" : "test_update_atomic_index",
                  "table_id" : "1215358267694411776",
                  "cal_exp" : "max(${1215358267774103552})",
                  "l3_id" : "1080855591154495488",
                  "field_ids" : [ "1215358267774103552" ],
                  "biz_type" : "FACT_LOGIC_TABLE",
                  "description" : "这是原子指标的描述。"
              }

<!-- PDF page 1552 -->

## 响应示例
              状态码：200
              Success，返回data数据是AtomicIndexVO。
              {
                  "data" : {
                    "value" : {
                      "id" : "1227990857618227200",
                      "name_en" : "test_update_atomic_index",
                      "name_ch" : "test_update_atomic_index",
                      "description" : "这是原子指标的描述。",
                      "create_by" : "test_user",
                      "cal_exp" : "max(${1215358267774103552})",
                      "cal_fn_ids" : null,
                      "l1_id" : null,
                      "l2_id" : null,
                      "l3_id" : "1080855591154495488",
                      "table_id" : "1215358267694411776",
                      "tb_name" : null,
                      "dw_type" : null,
                      "field_ids" : [ "1215358267774103552" ],
                      "field_names" : null,
                      "status" : "DRAFT",
                      "biz_type" : "FACT_LOGIC_TABLE",
                      "create_time" : "2024-04-11T14:37:15+08:00",
                      "update_time" : "2024-04-11T14:45:26.179+08:00",
                      "l1" : null,
                      "l2" : null,
                      "l3" : null,
                      "approval_info" : null,
                      "new_biz" : null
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

<!-- PDF page 1553 -->

## Java
              根据下列参数，更新原子指标。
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

              public class UpdateDesignAtomicIndexSolution {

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
                      UpdateDesignAtomicIndexRequest request = new UpdateDesignAtomicIndexRequest();
                      AtomicIndexVO body = new AtomicIndexVO();
                      List<String> listbodyFieldIds = new ArrayList<>();
                      listbodyFieldIds.add("1215358267774103552");
                      body.withBizType(AtomicIndexVO.BizTypeEnum.fromValue("FACT_LOGIC_TABLE"));
                      body.withFieldIds(listbodyFieldIds);
                      body.withTableId("1215358267694411776");
                      body.withL3Id("1080855591154495488");
                      body.withCalExp("max(${1215358267774103552})");
                      body.withDescription("这是原子指标的描述。");
                      body.withNameCh("test_update_atomic_index");
                      body.withNameEn("test_update_atomic_index");
                      body.withId("1227990857618227200");
                      request.withBody(body);
                      try {
                          UpdateDesignAtomicIndexResponse response = client.updateDesignAtomicIndex(request);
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

<!-- PDF page 1554 -->

## Python
              根据下列参数，更新原子指标。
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
                   request = UpdateDesignAtomicIndexRequest()
                   listFieldIdsbody = [
                       "1215358267774103552"
                   ]
                   request.body = AtomicIndexVO(
                       biz_type="FACT_LOGIC_TABLE",
                       field_ids=listFieldIdsbody,
                       table_id="1215358267694411776",
                       l3_id="1080855591154495488",
                       cal_exp="max(${1215358267774103552})",
                       description="这是原子指标的描述。",
                       name_ch="test_update_atomic_index",
                       name_en="test_update_atomic_index",
                       id="1227990857618227200"
                   )
                   response = client.update_design_atomic_index(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据下列参数，更新原子指标。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                dataartsstudio "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/dataartsstudio/v1/region"
              )

              func main() {

<!-- PDF page 1555 -->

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

                  request := &model.UpdateDesignAtomicIndexRequest{}
                  var listFieldIdsbody = []string{
                      "1215358267774103552",
                  }
                  bizTypeBizType:= model.GetBizTypeEnumBizTypeEnum().FACT_LOGIC_TABLE
                  descriptionAtomicIndexVo:= "这是原子指标的描述。"
                  idAtomicIndexVo:= "1227990857618227200"
                  request.Body = &model.AtomicIndexVo{
                      BizType: &bizTypeBizType,
                      FieldIds: listFieldIdsbody,
                      TableId: "1215358267694411776",
                      L3Id: "1080855591154495488",
                      CalExp: "max(${1215358267774103552})",
                      Description: &descriptionAtomicIndexVo,
                      NameCh: "test_update_atomic_index",
                      NameEn: "test_update_atomic_index",
                      Id: &idAtomicIndexVo,
                  }
                  response, err := client.UpdateDesignAtomicIndex(request)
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

                  200            Success，返回data数据是AtomicIndexVO。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
