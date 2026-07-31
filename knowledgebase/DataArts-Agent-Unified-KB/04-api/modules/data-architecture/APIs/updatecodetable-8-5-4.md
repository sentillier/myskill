---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "码表管理接口"
operation_id: "UpdateCodeTable"
method: "PUT"
path: "/v2/{project_id}/design/code-tables/{id}"
risk_level: "write"
deprecated: false
source_pages: [1029, 1030, 1031, 1032, 1033, 1034, 1035, 1036, 1037, 1038, 1039, 1040, 1041, 1042, 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050, 1051, 1052, 1053, 1054, 1055]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.5.4 修改码表 - UpdateCodeTable

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1029 -->

## 功能介绍
              修改码表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●     如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●     如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v2/{project_id}/design/code-tables/{id}

**表 8-183 路径参数**

               参数              是否必选             参数类型         描述

               project_id      是                String       项目ID，获取方法请参见项目ID
                                                             和账号ID。

               id              是                String       实体ID，ID字符串。

<!-- PDF page 1030 -->

## 请求参数

**表 8-184 请求 Header 参数**
               参数               是否必选       参数类型      描述

               X-Auth-Token     是          String    IAM Token，通过调用IAM服务
                                                     获取用户Token接口获取（响应
                                                     消息头中X-Subject-Token的
                                                     值）
                                                     使用Token认证时必选。

               workspace        是          String    工作空间ID，获取方法请参见实
                                                     例ID和工作空间ID。

               X-Project-Id     否          String    项目ID，获取方法请参见项目ID
                                                     和账号ID。
                                                     多project场景采用AK/SK认证的
                                                     接口请求，则该字段必选。

               Content-Type     否          String    默认值：application/
                                                     json;charset=UTF-8
                                                     可选，有Body体的情况下必
                                                     选，没有Body体则无需填写和
                                                     校验。

**表 8-185 请求 Body 参数**
               参数               是否必选       参数类型      描述

               id               否          String    码表ID，ID字符串。

               name_en          是          String    表名称，英文名。

               name_ch          是          String    表名称，中文名。

               tb_version       否          Integer   表版本。

               directory_id     是          String    目录ID，ID字符串。

               directory_path   否          String    目录树。

               description      否          String    描述。

               create_by        否          String    创建人。

<!-- PDF page 1031 -->

参数               是否必选       参数类型           描述

               status           否          String         实体的发布状态，只读，创建和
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

               approval_info    否          ApprovalVO     审批信息,只读参数。业务对象
                                           object         最近一次的审批信息，包括审批
                                                          的业务详情、审核人信息、审核
                                                          时间等。

               new_biz          否          BizVersionMa   业务版本管理，只读。
                                           nageVO
                                           object

               code_table_fie   是          Array of       码表属性信息。
               lds                         CodeTableFie
                                           ldVO objects

**表 8-186 ApprovalVO**
               参数               是否必选       参数类型           描述

               id               否          String         审批单ID，ID字符串。

               tenant_id        否          String         项目ID，获取方式参考接口路径
                                                          参数“project_id”。

               name_ch          否          String         业务中文名。

               name_en          否          String         业务英文名。

               biz_id           否          String         业务ID，ID字符串。

<!-- PDF page 1032 -->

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

<!-- PDF page 1033 -->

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

<!-- PDF page 1034 -->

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

<!-- PDF page 1035 -->

**表 8-187 BizVersionManageVO**
               参数           是否必选           参数类型     描述

               id           否              String   ID信息，ID字符串。

<!-- PDF page 1036 -->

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

<!-- PDF page 1037 -->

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

<!-- PDF page 1038 -->

参数               是否必选       参数类型           描述

               status           否          String         实体的发布状态，只读，创建和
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

**表 8-188 CodeTableFieldVO**

               参数               是否必选       参数类型           描述

               id               否          String         码表字段ID，ID字符串。

               code_table_id    否          String         所属码表ID（更新时必填），ID
                                                          字符串。

               ordinal          是          Integer        序号。

               name_en          是          String         字段名，英文。

               name_ch          是          String         字段名，中文。

               description      否          String         描述。

               data_type        是          String         字段类型。
                                                          枚举值：
                                                          ● BIGINT: 长整型
                                                          ● STRING: 字符类型
                                                          ● DATE: 日期类型

               data_type_ext    否          String         数据类型扩展字段。
               end

               is_unique_key    否          Boolean        是否唯一。

               code_table_fie   否          Array of       码表属性值。
               ld_values                   CodeTableFie
                                           ldValueVO
                                           objects

               count_field_va   否          Integer        码表属性值总数。
               lues

<!-- PDF page 1039 -->

**表 8-189 CodeTableFieldValueVO**

               参数               是否必选              参数类型            描述

               id               否                 String          码表字段ID，ID字符串。

               fd_id            否                 String          所属码表属性ID，ID字符串。

               fd_value         否                 String          码表属性值。

               ordinal          否                 Integer         序号。

               description      否                 String          描述。

## 响应参数
              状态码：200

**表 8-190 响应 Body 参数**

               参数                   参数类型                    描述

               data                 data object             data，统一的返回结果的最外层数据结
                                                            构。

**表 8-191 data**

               参数                   参数类型                    描述

               value                CodeTableVO             码表结构。
                                    object

**表 8-192 CodeTableVO**

               参数                   参数类型                    描述

               id                   String                  码表ID，ID字符串。

               name_en              String                  表名称，英文名。

               name_ch              String                  表名称，中文名。

               tb_version           Integer                 表版本。

               directory_id         String                  目录ID，ID字符串。

               directory_path       String                  目录树。

               description          String                  描述。

               create_by            String                  创建人。

<!-- PDF page 1040 -->

参数                  参数类型              描述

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

**表 8-193 ApprovalVO**
               参数                  参数类型              描述

               id                  String            审批单ID，ID字符串。

               tenant_id           String            项目ID，获取方式参考接口路径参数
                                                     “project_id”。

               name_ch             String            业务中文名。

               name_en             String            业务英文名。

               biz_id              String            业务ID，ID字符串。

<!-- PDF page 1041 -->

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

<!-- PDF page 1042 -->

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

<!-- PDF page 1043 -->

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

**表 8-194 BizVersionManageVO**
               参数               参数类型       描述

               id               String     ID信息，ID字符串。

<!-- PDF page 1044 -->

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

<!-- PDF page 1045 -->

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

<!-- PDF page 1046 -->

**表 8-195 CodeTableFieldVO**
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

**表 8-196 CodeTableFieldValueVO**
               参数                   参数类型              描述

               id                   String            码表字段ID，ID字符串。

               fd_id                String            所属码表属性ID，ID字符串。

               fd_value             String            码表属性值。

               ordinal              Integer           序号。

<!-- PDF page 1047 -->

参数             参数类型      描述

               description    String    描述。

              状态码：400

**表 8-197 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：401

**表 8-198 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：403

**表 8-199 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：404

**表 8-200 响应 Body 参数**

               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

<!-- PDF page 1048 -->

参数                       参数类型                   描述

                  error_msg                String                 错误信息。

                  data                     Object                 返回的数据信息。

## 请求示例
              根据请求参数，修改码表，返回的是修改后的码表信息。
              PUT https://{endpoint}/v2/{project_id}/design/code-tables/1230204979835502592

              {
                  "name_en" : "DC000007",
                  "name_ch" : "test_update_code_table",
                  "description" : "",
                  "code_table_fields" : [ {
                    "ordinal" : 1,
                    "name_ch" : "编码",
                    "name_en" : "code",
                    "data_type" : "STRING",
                    "description" : "",
                    "code_table_field_values" : [ ],
                    "code_table_id" : "1230204979835502592",
                    "id" : "178101"
                  }, {
                    "ordinal" : 2,
                    "name_ch" : "省",
                    "name_en" : "province",
                    "data_type" : "STRING",
                    "description" : "",
                    "code_table_field_values" : [ ],
                    "code_table_id" : "1230204979835502592",
                    "id" : "178102"
                  }, {
                    "ordinal" : 3,
                    "name_ch" : "市",
                    "name_en" : "city",
                    "data_type" : "STRING",
                    "description" : "",
                    "code_table_field_values" : [ ],
                    "code_table_id" : "1230204979835502592",
                    "id" : "178103"
                  }, {
                    "ordinal" : 4,
                    "name_ch" : "县",
                    "name_en" : "county",
                    "data_type" : "STRING",
                    "description" : "",
                    "code_table_field_values" : [ ],
                    "code_table_id" : "1230204979835502592",
                    "id" : "178104"
                  } ],
                  "tb_version" : 0,
                  "directory_id" : "1194963842254491648",
                  "id" : "1230204979835502592"
              }

## 响应示例
              状态码：200

              Success，返回data数据是CodeTableVO。

<!-- PDF page 1049 -->

{
                  "data" : {
                   "value" : {
                    "id" : "1230204979835502592",
                    "name_en" : "DC000007",
                    "name_ch" : "test_update_code_table",
                    "tb_version" : 0,
                    "directory_id" : "1194963842254491648",
                    "directory_path" : null,
                    "description" : "",
                    "create_by" : "test_user",
                    "status" : "DRAFT",
                    "create_time" : "2024-04-17T17:15:23+08:00",
                    "update_time" : "2024-04-17T17:25:34.449+08:00",
                    "approval_info" : null,
                    "new_biz" : null,
                    "code_table_fields" : [ {
                      "id" : "178101",
                      "code_table_id" : "1230204979835502592",
                      "ordinal" : 1,
                      "name_en" : "code",
                      "name_ch" : "编码",
                      "description" : "",
                      "data_type" : "STRING",
                      "domain_type" : null,
                      "data_type_extend" : null,
                      "is_unique_key" : false,
                      "code_table_field_values" : [ ],
                      "count_field_values" : null
                    }, {
                      "id" : "178102",
                      "code_table_id" : "1230204979835502592",
                      "ordinal" : 2,
                      "name_en" : "province",
                      "name_ch" : "省",
                      "description" : "",
                      "data_type" : "STRING",
                      "domain_type" : null,
                      "data_type_extend" : null,
                      "is_unique_key" : false,
                      "code_table_field_values" : [ ],
                      "count_field_values" : null
                    }, {
                      "id" : "178103",
                      "code_table_id" : "1230204979835502592",
                      "ordinal" : 3,
                      "name_en" : "city",
                      "name_ch" : "市",
                      "description" : "",
                      "data_type" : "STRING",
                      "domain_type" : null,
                      "data_type_extend" : null,
                      "is_unique_key" : false,
                      "code_table_field_values" : [ ],
                      "count_field_values" : null
                    }, {
                      "id" : "178104",
                      "code_table_id" : "1230204979835502592",
                      "ordinal" : 4,
                      "name_en" : "county",
                      "name_ch" : "县",
                      "description" : "",
                      "data_type" : "STRING",
                      "domain_type" : null,
                      "data_type_extend" : null,
                      "is_unique_key" : false,
                      "code_table_field_values" : [ ],
                      "count_field_values" : null
                    }]

<!-- PDF page 1050 -->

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
                  "error_msg" : "The User Request API does not exist."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              根据请求参数，修改码表，返回的是修改后的码表信息。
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

              public class UpdateCodeTableSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or

<!-- PDF page 1051 -->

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
                   UpdateCodeTableRequest request = new UpdateCodeTableRequest();
                   request.withId("{id}");
                   CodeTableVO body = new CodeTableVO();
                   List<CodeTableFieldVO> listbodyCodeTableFields = new ArrayList<>();
                   listbodyCodeTableFields.add(
                       new CodeTableFieldVO()
                         .withId("178101")
                         .withCodeTableId("1230204979835502592")
                         .withOrdinal(1)
                         .withNameEn("code")
                         .withNameCh("编码")
                         .withDescription("")
                         .withDataType("STRING")
                         .withCodeTableFieldValues()
                   );
                   listbodyCodeTableFields.add(
                       new CodeTableFieldVO()
                         .withId("178102")
                         .withCodeTableId("1230204979835502592")
                         .withOrdinal(2)
                         .withNameEn("province")
                         .withNameCh("省")
                         .withDescription("")
                         .withDataType("STRING")
                         .withCodeTableFieldValues()
                   );
                   listbodyCodeTableFields.add(
                       new CodeTableFieldVO()
                         .withId("178103")
                         .withCodeTableId("1230204979835502592")
                         .withOrdinal(3)
                         .withNameEn("city")
                         .withNameCh("市")
                         .withDescription("")
                         .withDataType("STRING")
                         .withCodeTableFieldValues()
                   );
                   listbodyCodeTableFields.add(
                       new CodeTableFieldVO()
                         .withId("178104")
                         .withCodeTableId("1230204979835502592")
                         .withOrdinal(4)
                         .withNameEn("county")
                         .withNameCh("县")
                         .withDescription("")
                         .withDataType("STRING")
                         .withCodeTableFieldValues()
                   );
                   body.withCodeTableFields(listbodyCodeTableFields);
                   body.withDescription("");
                   body.withDirectoryId("1194963842254491648");
                   body.withTbVersion(0);
                   body.withNameCh("test_update_code_table");

<!-- PDF page 1052 -->

body.withNameEn("DC000007");
                      body.withId("1230204979835502592");
                      request.withBody(body);
                      try {
                         UpdateCodeTableResponse response = client.updateCodeTable(request);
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
              根据请求参数，修改码表，返回的是修改后的码表信息。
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
                     request = UpdateCodeTableRequest()
                     request.id = "{id}"
                     listCodeTableFieldsbody = [
                         CodeTableFieldVO(
                            id="178101",
                            code_table_id="1230204979835502592",
                            ordinal=1,
                            name_en="code",
                            name_ch="编码",
                            description="",
                            data_type="STRING",
                         ),
                         CodeTableFieldVO(
                            id="178102",
                            code_table_id="1230204979835502592",
                            ordinal=2,
                            name_en="province",
                            name_ch="省",
                            description="",

<!-- PDF page 1053 -->

data_type="STRING",
                      ),
                      CodeTableFieldVO(
                         id="178103",
                         code_table_id="1230204979835502592",
                         ordinal=3,
                         name_en="city",
                         name_ch="市",
                         description="",
                         data_type="STRING",
                      ),
                      CodeTableFieldVO(
                         id="178104",
                         code_table_id="1230204979835502592",
                         ordinal=4,
                         name_en="county",
                         name_ch="县",
                         description="",
                         data_type="STRING",
                      )
                   ]
                   request.body = CodeTableVO(
                      code_table_fields=listCodeTableFieldsbody,
                      description="",
                      directory_id="1194963842254491648",
                      tb_version=0,
                      name_ch="test_update_code_table",
                      name_en="DC000007",
                      id="1230204979835502592"
                   )
                   response = client.update_code_table(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据请求参数，修改码表，返回的是修改后的码表信息。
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

<!-- PDF page 1054 -->

dataartsstudio.DataArtsStudioClientBuilder().
                    WithRegion(region.ValueOf("<YOUR REGION>")).
                    WithCredential(auth).
                    Build())

                request := &model.UpdateCodeTableRequest{}
                request.Id = "{id}"
                idCodeTableFields:= "178101"
                codeTableIdCodeTableFields:= "1230204979835502592"
                descriptionCodeTableFields:= ""
                idCodeTableFields1:= "178102"
                codeTableIdCodeTableFields1:= "1230204979835502592"
                descriptionCodeTableFields1:= ""
                idCodeTableFields2:= "178103"
                codeTableIdCodeTableFields2:= "1230204979835502592"
                descriptionCodeTableFields2:= ""
                idCodeTableFields3:= "178104"
                codeTableIdCodeTableFields3:= "1230204979835502592"
                descriptionCodeTableFields3:= ""
                var listCodeTableFieldsbody = []model.CodeTableFieldVo{
                   {
                       Id: &idCodeTableFields,
                       CodeTableId: &codeTableIdCodeTableFields,
                       Ordinal: int32(1),
                       NameEn: "code",
                       NameCh: "编码",
                       Description: &descriptionCodeTableFields,
                       DataType: "STRING",
                   },
                   {
                       Id: &idCodeTableFields1,
                       CodeTableId: &codeTableIdCodeTableFields1,
                       Ordinal: int32(2),
                       NameEn: "province",
                       NameCh: "省",
                       Description: &descriptionCodeTableFields1,
                       DataType: "STRING",
                   },
                   {
                       Id: &idCodeTableFields2,
                       CodeTableId: &codeTableIdCodeTableFields2,
                       Ordinal: int32(3),
                       NameEn: "city",
                       NameCh: "市",
                       Description: &descriptionCodeTableFields2,
                       DataType: "STRING",
                   },
                   {
                       Id: &idCodeTableFields3,
                       CodeTableId: &codeTableIdCodeTableFields3,
                       Ordinal: int32(4),
                       NameEn: "county",
                       NameCh: "县",
                       Description: &descriptionCodeTableFields3,
                       DataType: "STRING",
                   },
                }
                descriptionCodeTableVo:= ""
                tbVersionCodeTableVo:= int32(0)
                idCodeTableVo:= "1230204979835502592"
                request.Body = &model.CodeTableVo{
                   CodeTableFields: listCodeTableFieldsbody,
                   Description: &descriptionCodeTableVo,
                   DirectoryId: "1194963842254491648",
                   TbVersion: &tbVersionCodeTableVo,
                   NameCh: "test_update_code_table",
                   NameEn: "DC000007",
                   Id: &idCodeTableVo,
                }

<!-- PDF page 1055 -->

response, err := client.UpdateCodeTable(request)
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

                  200           Success，返回data数据是CodeTableVO。

                  400           BadRequest

                  401           Unauthorized

                  403           Forbidden

                  404           Not Found
