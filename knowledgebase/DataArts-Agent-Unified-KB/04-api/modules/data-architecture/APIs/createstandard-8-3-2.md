---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "数据标准接口"
operation_id: "CreateStandard"
method: "POST"
path: "/v2/{project_id}/design/standards"
risk_level: "write"
deprecated: false
source_pages: [889, 890, 891, 892, 893, 894, 895, 896, 897, 898, 899, 900, 901, 902, 903, 904, 905, 906, 907, 908, 909, 910, 911, 912, 913, 914, 915, 916, 917]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.3.2 创建数据标准 - CreateStandard

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 889 -->

## 功能介绍
              创建数据标准。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/standards

<!-- PDF page 890 -->

**表 8-69 路径参数**
               参数               是否必选       参数类型          描述

               project_id       是          String        项目ID，获取方法请参见项目ID
                                                         和账号ID。

## 请求参数

**表 8-70 请求 Header 参数**
               参数               是否必选       参数类型          描述

               X-Auth-Token     是          String        IAM Token，通过调用IAM服务
                                                         获取用户Token接口获取（响应
                                                         消息头中X-Subject-Token的
                                                         值）
                                                         使用Token认证时必选。

               workspace        是          String        工作空间ID，获取方法请参见实
                                                         例ID和工作空间ID。

               X-Project-Id     否          String        项目ID，获取方法请参见项目ID
                                                         和账号ID。
                                                         多project场景采用AK/SK认证的
                                                         接口请求，则该字段必选。

               Content-Type     否          String        默认值：application/
                                                         json;charset=UTF-8
                                                         可选，有Body体的情况下必
                                                         选，没有Body体则无需填写和
                                                         校验。

**表 8-71 请求 Body 参数**
               参数               是否必选       参数类型          描述

               values           是          Array of      属性信息。
                                           StandElemen
                                           tValueVO
                                           objects

               id               否          String        数据标准的ID，ID字符串。

               directory_id     是          String        标准所属目录，ID字符串。

               directory_path   否          String        目录树。

               row_id           否          String        标准行的ID，ID字符串。

<!-- PDF page 891 -->

参数              是否必选        参数类型           描述

               status          否           String         实体的发布状态，只读，创建和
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

               approval_info   否           ApprovalVO     审批信息,只读参数。业务对象
                                           object         最近一次的审批信息，包括审批
                                                          的业务详情、审核人信息、审核
                                                          时间等。

               new_biz         否           BizVersionMa   业务版本管理，只读。
                                           nageVO
                                           object

               from_public     否           Boolean        是否来自公共层。

               create_by       否           String         创建人。

               update_by       否           String         更新人。

**表 8-72 StandElementValueVO**
               参数              是否必选        参数类型           描述

               fd_name         是           String         属性名称。

               fd_value        否           String         属性值。

               fd_id           否           String         属性定义的ID，ID字符串。

               directory_id    否           String         标准所属目录，ID字符串。

               row_id          否           String         标准所属行，ID字符串。

               id              否           String         数据标准的ID，ID字符串。

<!-- PDF page 892 -->

参数            是否必选        参数类型     描述

               status        否           String   实体的发布状态，只读，创建和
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

               create_by     否           String   创建人。

               update_by     否           String   更新人。

**表 8-73 ApprovalVO**
               参数            是否必选        参数类型     描述

               id            否           String   审批单ID，ID字符串。

               tenant_id     否           String   项目ID，获取方式参考接口路径
                                                  参数“project_id”。

               name_ch       否           String   业务中文名。

               name_en       否           String   业务英文名。

               biz_id        否           String   业务ID，ID字符串。

<!-- PDF page 893 -->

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

<!-- PDF page 894 -->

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

<!-- PDF page 895 -->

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

<!-- PDF page 896 -->

**表 8-74 BizVersionManageVO**
               参数           是否必选          参数类型     描述

               id           否             String   ID信息，ID字符串。

<!-- PDF page 897 -->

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

<!-- PDF page 898 -->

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

<!-- PDF page 899 -->

参数               是否必选              参数类型          描述

               status           否                 String        实体的发布状态，只读，创建和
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

**表 8-75 响应 Body 参数**

               参数                   参数类型                   描述

               data                 data object            数据标准创建返回data结果。

**表 8-76 data**

               参数                   参数类型                   描述

               value                StandElementVal        属性值列表。
                                    ueVOList object

**表 8-77 StandElementValueVOList**

               参数                   参数类型                   描述

               values               Array of               属性信息。
                                    StandElementVal
                                    ueVO objects

               id                   String                 数据标准的ID，ID字符串。

               directory_id         String                 标准所属目录，ID字符串。

               directory_path       String                 目录树。

               row_id               String                 标准行的ID，ID字符串。

<!-- PDF page 900 -->

参数               参数类型              描述

               status           String            实体的发布状态，只读，创建和更新时
                                                  无需填写。
                                                  枚举值：
                                                  ● DRAFT: 草稿
                                                  ● PUBLISH_DEVELOPING: 发布待审核
                                                  ● PUBLISHED: 已发布
                                                  ● OFFLINE_DEVELOPING: 下线待审核
                                                  ● OFFLINE: 已下线
                                                  ● REJECT: 已驳回

               approval_info    ApprovalVO        审批信息,只读参数。业务对象最近一次
                                object            的审批信息，包括审批的业务详情、审
                                                  核人信息、审核时间等。

               new_biz          BizVersionManag   业务版本管理，只读。
                                eVO object

               from_public      Boolean           是否来自公共层。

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

**表 8-78 StandElementValueVO**
               参数               参数类型              描述

               fd_name          String            属性名称。

               fd_value         String            属性值。

               fd_id            String            属性定义的ID，ID字符串。

               directory_id     String            标准所属目录，ID字符串。

               row_id           String            标准所属行，ID字符串。

               id               String            数据标准的ID，ID字符串。

<!-- PDF page 901 -->

参数                 参数类型       描述

               status             String     实体的发布状态，只读，创建和更新时
                                             无需填写。
                                             枚举值：
                                             ● DRAFT: 草稿
                                             ● PUBLISH_DEVELOPING: 发布待审核
                                             ● PUBLISHED: 已发布
                                             ● OFFLINE_DEVELOPING: 下线待审核
                                             ● OFFLINE: 已下线
                                             ● REJECT: 已驳回

               create_by          String     创建人。

               update_by          String     更新人。

               create_time        String     创建时间，只读，格式遵循RFC3339，
                                             精确到秒，UTC时区，即yyyy-mm-
                                             ddTHH:MM:SSZ，如
                                             1970-01-01T00:00:00Z。

               update_time        String     更新时间，只读，格式遵循RFC3339，
                                             精确到秒，UTC时区，即yyyy-mm-
                                             ddTHH:MM:SSZ，如
                                             1970-01-01T00:00:00Z。

**表 8-79 ApprovalVO**
               参数                 参数类型       描述

               id                 String     审批单ID，ID字符串。

               tenant_id          String     项目ID，获取方式参考接口路径参数
                                             “project_id”。

               name_ch            String     业务中文名。

               name_en            String     业务英文名。

               biz_id             String     业务ID，ID字符串。

<!-- PDF page 902 -->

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

<!-- PDF page 903 -->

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

<!-- PDF page 904 -->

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

**表 8-80 BizVersionManageVO**
               参数               参数类型       描述

               id               String     ID信息，ID字符串。

<!-- PDF page 905 -->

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

<!-- PDF page 906 -->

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

<!-- PDF page 907 -->

**表 8-81 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：401

**表 8-82 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：403

**表 8-83 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：404

**表 8-84 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

## 请求示例
              根据参数创建数据标准。

<!-- PDF page 908 -->

POST https://{endpoint}/v2/{project_id}/design/standards

              {
                  "id" : 0,
                  "directory_id" : "1228084836548411397",
                  "values" : [ {
                    "fd_name" : "nameCh",
                    "fd_value" : "test_create_data_standard"
                  }, {
                    "fd_name" : "nameEn",
                    "fd_value" : ""
                  }, {
                    "fd_name" : "englishName",
                    "fd_value" : "test_create_data_standard"
                  }, {
                    "fd_name" : "dataType",
                    "fd_value" : "STRING"
                  }, {
                    "fd_name" : "dataLength",
                    "fd_value" : "1,256"
                  }, {
                    "fd_name" : "hasAllowValueList",
                    "fd_value" : false
                  }, {
                    "fd_name" : "allowList",
                    "fd_value" : ""
                  }, {
                    "fd_name" : "referCodeTable",
                    "fd_value" : ""
                  }, {
                    "fd_name" : "codeStandColumn",
                    "fd_value" : ""
                  }, {
                    "fd_name" : "dqcRule"
                  }, {
                    "fd_name" : "ruleOwner",
                    "fd_value" : "zty_tess"
                  }, {
                    "fd_name" : "dataMonitorOwner",
                    "fd_value" : "zty_tess"
                  }, {
                    "fd_name" : "standardLevel",
                    "fd_value" : ""
                  }, {
                    "fd_name" : "description",
                    "fd_value" : "这是一个测试用例。"
                  }]
              }

## 响应示例
              状态码：200
              Success
              {
                  "data" : {
                   "value" : {
                    "values" : [ {
                      "fd_name" : "nameCh",
                      "fd_value" : "test_create_data_standard",
                      "fd_id" : "1020622096960831488",
                      "directory_id" : "1228084836548411397",
                      "row_id" : "1228084992354222081",
                      "id" : "1228084992358416384",
                      "status" : "DRAFT",
                      "create_by" : "test_user",
                      "update_by" : "test_user",
                      "create_time" : "2024-04-11T20:51:18.894+08:00",

<!-- PDF page 909 -->

"update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "nameEn",
                  "fd_value" : "DS006001",
                  "fd_id" : "1020622096985997312",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416385",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "englishName",
                  "fd_value" : "test_create_data_standard",
                  "fd_id" : "1185628711836360704",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416386",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "dataType",
                  "fd_value" : "STRING",
                  "fd_id" : "1020622097006968832",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416387",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "dataLength",
                  "fd_value" : "1,256",
                  "fd_id" : "1020622097032134656",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416388",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "hasAllowValueList",
                  "fd_value" : "false",
                  "fd_id" : "1020622097048911872",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416389",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "allowList",
                  "fd_value" : "",
                  "fd_id" : "1020622097065689088",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416390",
                  "status" : "DRAFT",

<!-- PDF page 910 -->

"create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "referCodeTable",
                  "fd_value" : "",
                  "fd_id" : "1020622097086660608",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416391",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "codeStandColumn",
                  "fd_value" : "",
                  "fd_id" : "1020622097103437824",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416392",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "dqcRule",
                  "fd_value" : null,
                  "fd_id" : "1020622097124409344",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416393",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "ruleOwner",
                  "fd_value" : "zty_tess",
                  "fd_id" : "1020622097141186560",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416394",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "dataMonitorOwner",
                  "fd_value" : "zty_tess",
                  "fd_id" : "1020622097162158080",
                  "directory_id" : "1228084836548411397",
                  "row_id" : "1228084992354222081",
                  "id" : "1228084992358416395",
                  "status" : "DRAFT",
                  "create_by" : "test_user",
                  "update_by" : "test_user",
                  "create_time" : "2024-04-11T20:51:18.894+08:00",
                  "update_time" : "2024-04-11T20:51:18.894+08:00"
                }, {
                  "fd_name" : "standardLevel",
                  "fd_value" : "",
                  "fd_id" : "1020622097178935296",
                  "directory_id" : "1228084836548411397",

<!-- PDF page 911 -->

"row_id" : "1228084992354222081",
                            "id" : "1228084992358416396",
                            "status" : "DRAFT",
                            "create_by" : "test_user",
                            "update_by" : "test_user",
                            "create_time" : "2024-04-11T20:51:18.894+08:00",
                            "update_time" : "2024-04-11T20:51:18.894+08:00"
                          }, {
                            "fd_name" : "description",
                            "fd_value" : "这是一个测试用例。",
                            "fd_id" : "1020622097195712512",
                            "directory_id" : "1228084836548411397",
                            "row_id" : "1228084992354222081",
                            "id" : "1228084992358416397",
                            "status" : "DRAFT",
                            "create_by" : "test_user",
                            "update_by" : "test_user",
                            "create_time" : "2024-04-11T20:51:18.894+08:00",
                            "update_time" : "2024-04-11T20:51:18.894+08:00"
                          } ],
                          "id" : "1228084992354222081",
                          "directory_id" : "1228084836548411397",
                          "directory_path" : null,
                          "row_id" : null,
                          "status" : "DRAFT",
                          "approval_info" : null,
                          "new_biz" : null,
                          "from_public" : false,
                          "create_by" : "test_user",
                          "update_by" : "test_user",
                          "create_time" : "2024-04-11T20:51:18.893+08:00",
                          "update_time" : "2024-04-11T20:51:18.893+08:00"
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

              状态码：404
              Not Found
              {
                  "error_code" : "DS.60xx",

<!-- PDF page 912 -->

"error_msg" : "The User Request API does not exist."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              根据参数创建数据标准。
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

              public class CreateStandardSolution {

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
                      CreateStandardRequest request = new CreateStandardRequest();
                      StandElementValueVOList body = new StandElementValueVOList();
                      List<StandElementValueVO> listbodyValues = new ArrayList<>();
                      listbodyValues.add(
                          new StandElementValueVO()
                            .withFdName("nameCh")
                            .withFdValue("test_create_data_standard")
                      );
                      listbodyValues.add(
                          new StandElementValueVO()
                            .withFdName("nameEn")
                            .withFdValue("")
                      );
                      listbodyValues.add(
                          new StandElementValueVO()
                            .withFdName("englishName")
                            .withFdValue("test_create_data_standard")
                      );
                      listbodyValues.add(
                          new StandElementValueVO()
                            .withFdName("dataType")

<!-- PDF page 913 -->

.withFdValue("STRING")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("dataLength")
                        .withFdValue("1,256")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("hasAllowValueList")
                        .withFdValue("false")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("allowList")
                        .withFdValue("")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("referCodeTable")
                        .withFdValue("")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("codeStandColumn")
                        .withFdValue("")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("dqcRule")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("ruleOwner")
                        .withFdValue("zty_tess")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("dataMonitorOwner")
                        .withFdValue("zty_tess")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("standardLevel")
                        .withFdValue("")
                 );
                 listbodyValues.add(
                     new StandElementValueVO()
                        .withFdName("description")
                        .withFdValue("这是一个测试用例。")
                 );
                 body.withDirectoryId("1228084836548411397");
                 body.withId("0");
                 body.withValues(listbodyValues);
                 request.withBody(body);
                 try {
                     CreateStandardResponse response = client.createStandard(request);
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

<!-- PDF page 914 -->

}
              }

## Python
              根据参数创建数据标准。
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
                     request = CreateStandardRequest()
                     listValuesbody = [
                         StandElementValueVO(
                            fd_name="nameCh",
                            fd_value="test_create_data_standard"
                         ),
                         StandElementValueVO(
                            fd_name="nameEn",
                            fd_value=""
                         ),
                         StandElementValueVO(
                            fd_name="englishName",
                            fd_value="test_create_data_standard"
                         ),
                         StandElementValueVO(
                            fd_name="dataType",
                            fd_value="STRING"
                         ),
                         StandElementValueVO(
                            fd_name="dataLength",
                            fd_value="1,256"
                         ),
                         StandElementValueVO(
                            fd_name="hasAllowValueList",
                            fd_value="false"
                         ),
                         StandElementValueVO(
                            fd_name="allowList",
                            fd_value=""
                         ),
                         StandElementValueVO(
                            fd_name="referCodeTable",
                            fd_value=""
                         ),
                         StandElementValueVO(
                            fd_name="codeStandColumn",

<!-- PDF page 915 -->

fd_value=""
                      ),
                      StandElementValueVO(
                         fd_name="dqcRule"
                      ),
                      StandElementValueVO(
                         fd_name="ruleOwner",
                         fd_value="zty_tess"
                      ),
                      StandElementValueVO(
                         fd_name="dataMonitorOwner",
                         fd_value="zty_tess"
                      ),
                      StandElementValueVO(
                         fd_name="standardLevel",
                         fd_value=""
                      ),
                      StandElementValueVO(
                         fd_name="description",
                         fd_value="这是一个测试用例。"
                      )
                   ]
                   request.body = StandElementValueVOList(
                      directory_id="1228084836548411397",
                      id="0",
                      values=listValuesbody
                   )
                   response = client.create_standard(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据参数创建数据标准。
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

<!-- PDF page 916 -->

Build())

                request := &model.CreateStandardRequest{}
                fdValueValues:= "test_create_data_standard"
                fdValueValues1:= ""
                fdValueValues2:= "test_create_data_standard"
                fdValueValues3:= "STRING"
                fdValueValues4:= "1,256"
                fdValueValues5:= "false"
                fdValueValues6:= ""
                fdValueValues7:= ""
                fdValueValues8:= ""
                fdValueValues9:= "zty_tess"
                fdValueValues10:= "zty_tess"
                fdValueValues11:= ""
                fdValueValues12:= "这是一个测试用例。"
                var listValuesbody = []model.StandElementValueVo{
                   {
                       FdName: "nameCh",
                       FdValue: &fdValueValues,
                   },
                   {
                       FdName: "nameEn",
                       FdValue: &fdValueValues1,
                   },
                   {
                       FdName: "englishName",
                       FdValue: &fdValueValues2,
                   },
                   {
                       FdName: "dataType",
                       FdValue: &fdValueValues3,
                   },
                   {
                       FdName: "dataLength",
                       FdValue: &fdValueValues4,
                   },
                   {
                       FdName: "hasAllowValueList",
                       FdValue: &fdValueValues5,
                   },
                   {
                       FdName: "allowList",
                       FdValue: &fdValueValues6,
                   },
                   {
                       FdName: "referCodeTable",
                       FdValue: &fdValueValues7,
                   },
                   {
                       FdName: "codeStandColumn",
                       FdValue: &fdValueValues8,
                   },
                   {
                       FdName: "dqcRule",
                   },
                   {
                       FdName: "ruleOwner",
                       FdValue: &fdValueValues9,
                   },
                   {
                       FdName: "dataMonitorOwner",
                       FdValue: &fdValueValues10,
                   },
                   {
                       FdName: "standardLevel",
                       FdValue: &fdValueValues11,
                   },
                   {

<!-- PDF page 917 -->

FdName: "description",
                        FdValue: &fdValueValues12,
                      },
                  }
                  idStandElementValueVoList:= "0"
                  request.Body = &model.StandElementValueVoList{
                      DirectoryId: "1228084836548411397",
                      Id: &idStandElementValueVoList,
                      Values: listValuesbody,
                  }
                  response, err := client.CreateStandard(request)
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
                  状态码           描述

                  200           Success

                  400           BadRequest

                  401           Unauthorized

                  403           Forbidden

                  404           Not Found
