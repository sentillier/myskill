---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "衍生指标接口"
operation_id: "CreateDesignDerivativeIndex"
method: "POST"
path: "/v2/{project_id}/design/derivative-indexs"
risk_level: "write"
deprecated: false
source_pages: [1607, 1608, 1609, 1610, 1611, 1612, 1613, 1614, 1615, 1616, 1617, 1618, 1619, 1620, 1621, 1622, 1623, 1624, 1625, 1626, 1627]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.13.2 新建衍生指标 - CreateDesignDerivativeIndex

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1607 -->

## 功能介绍
              根据参数，新建衍生指标。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v2/{project_id}/design/derivative-indexs

**表 8-723 路径参数**

               参数              是否必选             参数类型           描述

               project_id      是                String         项目ID，获取方法请参见项目ID
                                                               和账号ID。

## 请求参数

**表 8-724 请求 Header 参数**

               参数              是否必选             参数类型           描述

               X-Auth-Token    是                String         IAM Token，通过调用IAM服务
                                                               获取用户Token接口获取（响应
                                                               消息头中X-Subject-Token的
                                                               值）
                                                               使用Token认证时必选。

<!-- PDF page 1608 -->

参数             是否必选        参数类型            描述

               workspace      是           String          工作空间ID，获取方法请参见实
                                                          例ID和工作空间ID。

               X-Project-Id   否           String          项目ID，获取方法请参见项目ID
                                                          和账号ID。
                                                          多project场景采用AK/SK认证的
                                                          接口请求，则该字段必选。

               Content-Type   否           String          默认值：application/
                                                          json;charset=UTF-8
                                                          可选，有Body体的情况下必
                                                          选，没有Body体则无需填写和
                                                          校验。

**表 8-725 请求 Body 参数**
               参数             是否必选        参数类型            描述

               [数组元素]         是           Array of        新建衍生指标时，衍生指标的参
                                          DerivativeInd   数信息，数组格式。
                                          exVO objects

**表 8-726 DerivativeIndexVO**
               参数             是否必选        参数类型            描述

               id             否           String          衍生指标ID，ID字符串。更新时
                                                          必填。

               name_en        是           String          衍生指标英文名称。

               name_ch        是           String          衍生指标名称。

               create_by      否           String          创建人。

               data_type      否           String          字段类型。
                                                          枚举值：
                                                          ● BIGINT: 长整型
                                                          ● STRING: 字符类型
                                                          ● DATE: 日期类型

               l2_id          否           String          主题域ID。

               l3_id          是           String          业务对象guid，ID字符串。

<!-- PDF page 1609 -->

参数              是否必选       参数类型            描述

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

               monitor         否          MetricMonit     指标监控。
                                          orVO object

               l1              否          String          主题域分组中文名，只读，创建
                                                          和更新时无需填写。

               l2              否          String          主题域中文名，只读，创建和更
                                                          新时无需填写。

               l3              否          String          业务对象中文名，只读，创建和
                                                          更新时无需填写。

               approval_info   否          ApprovalVO      审批信息,只读参数。业务对象
                                          object          最近一次的审批信息，包括审批
                                                          的业务详情、审核人信息、审核
                                                          时间等。

               new_biz         否          BizVersionMa    业务版本管理，只读。
                                          nageVO
                                          object

<!-- PDF page 1610 -->

**表 8-727 CommonConditionVO**
               参数               是否必选        参数类型       描述

               name             是           String     名称。

               field_ids        是           Array of   字段id信息，格式：
                                            strings    table_id.field_id。

               field_names      否           Array of   字段名称信息，格式：表名称.
                                            strings    字段名称。

               cal_exp          是           String     计算表达式，形如'$
                                                       {table_id.column_id} > 1'，其
                                                       中table_id表示引用字段所属表
                                                       ID，column_id表示引用字段
                                                       ID。

               cal_fn_ids       是           Array of   引用函数ID，ID字符串。
                                            strings

               front_configs    否           String     前端表达式配置，用于前端数据
                                                       恢复。

**表 8-728 DerivativeIndexDimensionVO**
               参数               是否必选        参数类型       描述

               group_id         是           String     维度分组ID。

               role             否           String     维度角色。

               dimension_id     否           String     维度ID，ID字符串。

               hierarchies_id   否           String     维度层级ID，ID字符串。

               group_name       否           String     维度分组名称。

               group_code       否           String     维度分组编码。

<!-- PDF page 1611 -->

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

<!-- PDF page 1612 -->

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

**表 8-729 MetricMonitorVO**
               参数            是否必选       参数类型     描述

               id            否          String   编码，ID字符串。

<!-- PDF page 1613 -->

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

**表 8-730 ApprovalVO**
               参数               是否必选       参数类型       描述

               id               否          String     审批单ID，ID字符串。

               tenant_id        否          String     项目ID，获取方式参考接口路径
                                                      参数“project_id”。

               name_ch          否          String     业务中文名。

               name_en          否          String     业务英文名。

               biz_id           否          String     业务ID，ID字符串。

<!-- PDF page 1614 -->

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

<!-- PDF page 1615 -->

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

<!-- PDF page 1616 -->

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

<!-- PDF page 1617 -->

**表 8-731 BizVersionManageVO**
               参数           是否必选           参数类型     描述

               id           否              String   ID信息，ID字符串。

<!-- PDF page 1618 -->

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

<!-- PDF page 1619 -->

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

<!-- PDF page 1620 -->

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

**表 8-732 响应 Body 参数**

               参数                参数类型                   描述

               data              data object            创建衍生指标的返回结果，成功的个
                                                        数。

**表 8-733 data**

               参数                参数类型                   描述

               value             BatchOperationV        创建衍生指标操作返回结果。
                                 O object

**表 8-734 BatchOperationVO**

               参数                参数类型                   描述

               id                String                 批量审批ID，ID字符串。

               tenant_id         String                 项目ID。

               group_id          String                 组ID，ID字符串。

               biz_name          String                 业务名。

               biz_id            String                 业务ID，ID字符串。

<!-- PDF page 1621 -->

参数                 参数类型              描述

               operation_status   String            操作结果类型枚举。RUNNING(运行
                                                    中)、SUCCESS(操作成功)、FAILED(操
                                                    作失败)。
                                                    枚举值：
                                                    ● RUNNING: 运行中
                                                    ● SUCCESS: 操作成功
                                                    ● FAILED: 操作失败

               operation_type     String            批量操作类型。
                                                    枚举值：
                                                    ● PUBLISH: 发布
                                                    ● APPROVAL: 审批
                                                    ● ER_REVERSE_DB: 关系建模逆向数据
                                                      库
                                                    ● TRANSFORM_LOGIC_MODEL: 逻辑
                                                      模型转物理模型

               biz_info           String            业务详情。

               create_by          String            创建人。

               remark             String            remark信息。

               total              Integer           总数。

               success            Integer           操作成功个数。

               failed             Integer           操作失败个数。

               rate               String            当前进度。

               logs               String            日志。

               groups             Array of          分组信息。
                                  BatchOperationV
                                  O objects

              状态码：400

**表 8-735 响应 Body 参数**

               参数                 参数类型              描述

               error_code         String            错误码，如DS.6000，请求处理失败。

               error_msg          String            错误信息。

               data               Object            返回的数据信息。

<!-- PDF page 1622 -->

状态码：401

**表 8-736 响应 Body 参数**

               参数                         参数类型                       描述

               error_code                 String                     错误码，如DS.6000，请求处理失败。

               error_msg                  String                     错误信息。

               data                       Object                     返回的数据信息。

              状态码：403

**表 8-737 响应 Body 参数**

               参数                         参数类型                       描述

               error_code                 String                     错误码，如DS.6000，请求处理失败。

               error_msg                  String                     错误信息。

               data                       Object                     返回的数据信息。

## 请求示例
              根据请求参数进行衍生指标的创建。
              POST https://{endpoint}/v2/{project_id}/design/derivative-indexs

              [{
               "name_ch" : "总车费(供应商,行程订单.车费)",
               "name_en" : "sum_total_amount",
               "data_type" : "STRING",
               "l3_id" : "1169309252771299328",
               "atomic_index_id" : "1170005876631875584",
               "dimension_groups" : [ {
                 "biz_type" : "DIMENSION",
                 "group_id" : "1169322847009742848",
                 "group_name" : "供应商",
                 "dimension_id" : "1169322847009742848",
                 "role" : null,
                 "hierarchies_id" : null
               }, {
                 "biz_type" : "DEGENERATE_DIMENSION",
                 "group_id" : "1169329693619625984.1169329693695123463",
                 "group_name" : "行程订单.车费",
                 "dimension_id" : null,
                 "role" : null,
                 "hierarchies_id" : null
               } ],
               "time_condition_id" : null,
               "time_field_id" : null,
               "common_conditions" : [ ],
               "monitor" : null,
               "description" : ""
              }]

<!-- PDF page 1623 -->

## 响应示例
              状态码：200
              Success，返回data数据是 BatchOperationVO。
              {
                "data" : {
                  "value" : {
                    "id" : null,
                    "tenant_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "group_id" : "1300493983935508480",
                    "biz_name" : null,
                    "biz_id" : null,
                    "operation_status" : "SUCCESS",
                    "operation_type" : "BATCH_CREATE",
                    "biz_info" : null,
                    "create_by" : "test_user",
                    "remark" : null,
                    "total" : 1,
                    "success" : 1,
                    "failed" : 0,
                    "rate" : "1.00",
                    "logs" : null,
                    "groups" : [ {
                      "id" : "1300493984405270528",
                      "tenant_id" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "group_id" : "1300493983935508480",
                      "biz_name" : "总车费(供应商,行程订单.车费)",
                      "biz_id" : "1300493984245886976",
                      "operation_status" : "SUCCESS",
                      "operation_type" : "BATCH_CREATE",
                      "biz_info" : "{\"atomic_index_id\":1170005876631875584,\"create_by\":\"test_user\",\"data_type
              \":\"STRING\",\"description\":\"\",\"id\":1300493984245886976,\"l3_id\":1169309252771299328,\"name_ch
              \":\"总车费(供应商,行程订单.车费)\",\"name_en\":\"sum_total_amount\",\"status\":\"DRAFT\"}",
                      "create_by" : "test_user",
                      "remark" : "CREATE",
                      "total" : 0,
                      "success" : 0,
                      "failed" : 0,
                      "rate" : null,
                      "logs" : null,
                      "groups" : null
                    }]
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

<!-- PDF page 1624 -->

{
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              根据请求参数进行衍生指标的创建。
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

              public class CreateDesignDerivativeIndexSolution {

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
                      CreateDesignDerivativeIndexRequest request = new CreateDesignDerivativeIndexRequest();
                      List<DerivativeIndexDimensionVO> listBodyDimensionGroups = new ArrayList<>();
                      listBodyDimensionGroups.add(
                          new DerivativeIndexDimensionVO()
                            .withGroupId("1169322847009742848")
                            .withDimensionId("1169322847009742848")
                            .withGroupName("供应商")
                            .withBizType(DerivativeIndexDimensionVO.BizTypeEnum.fromValue("DIMENSION"))
                      );
                      listBodyDimensionGroups.add(
                          new DerivativeIndexDimensionVO()
                            .withGroupId("1169329693619625984.1169329693695123463")
                            .withGroupName("行程订单.车费")
                            .withBizType(DerivativeIndexDimensionVO.BizTypeEnum.fromValue("DEGENERATE_DIMENSION")
              )
                      );
                      List<DerivativeIndexVO> listbodyBody = new ArrayList<>();
                      listbodyBody.add(
                          new DerivativeIndexVO()

<!-- PDF page 1625 -->

.withNameEn("sum_total_amount")
                           .withNameCh("总车费(供应商,行程订单.车费)")
                           .withDescription("")
                           .withDataType("STRING")
                           .withL3Id("1169309252771299328")
                           .withAtomicIndexId("1170005876631875584")
                           .withCommonConditions()
                           .withDimensionGroups(listBodyDimensionGroups)
                      );
                      request.withBody(listbodyBody);
                      try {
                         CreateDesignDerivativeIndexResponse response = client.createDesignDerivativeIndex(request);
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
              根据请求参数进行衍生指标的创建。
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
                     request = CreateDesignDerivativeIndexRequest()
                     listDimensionGroupsBody = [
                         DerivativeIndexDimensionVO(
                            group_id="1169322847009742848",
                            dimension_id="1169322847009742848",
                            group_name="供应商",
                            biz_type="DIMENSION"
                         ),
                         DerivativeIndexDimensionVO(
                            group_id="1169329693619625984.1169329693695123463",
                            group_name="行程订单.车费",
                            biz_type="DEGENERATE_DIMENSION"

<!-- PDF page 1626 -->

)
                   ]
                   listBodybody = [
                       DerivativeIndexVO(
                         name_en="sum_total_amount",
                         name_ch="总车费(供应商,行程订单.车费)",
                         description="",
                         data_type="STRING",
                         l3_id="1169309252771299328",
                         atomic_index_id="1170005876631875584",
                         dimension_groups=listDimensionGroupsBody
                       )
                   ]
                   request.body = listBodybody
                   response = client.create_design_derivative_index(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              根据请求参数进行衍生指标的创建。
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

                request := &model.CreateDesignDerivativeIndexRequest{}
                dimensionIdDimensionGroups:= "1169322847009742848"
                groupNameDimensionGroups:= "供应商"
                bizTypeDimensionGroups:= model.GetDerivativeIndexDimensionVoBizTypeEnum().DIMENSION
                groupNameDimensionGroups1:= "行程订单.车费"
                bizTypeDimensionGroups1:=
              model.GetDerivativeIndexDimensionVoBizTypeEnum().DEGENERATE_DIMENSION
                var listDimensionGroupsBody = []model.DerivativeIndexDimensionVo{
                   {
                       GroupId: "1169322847009742848",
                       DimensionId: &dimensionIdDimensionGroups,

<!-- PDF page 1627 -->

GroupName: &groupNameDimensionGroups,
                         BizType: &bizTypeDimensionGroups,
                    },
                    {
                         GroupId: "1169329693619625984.1169329693695123463",
                         GroupName: &groupNameDimensionGroups1,
                         BizType: &bizTypeDimensionGroups1,
                      },
                  }
                  descriptionBody:= ""
                  dataTypeBody:= "STRING"
                  var listBodybody = []model.DerivativeIndexVo{
                      {
                         NameEn: "sum_total_amount",
                         NameCh: "总车费(供应商,行程订单.车费)",
                         Description: &descriptionBody,
                         DataType: &dataTypeBody,
                         L3Id: "1169309252771299328",
                         AtomicIndexId: "1170005876631875584",
                         DimensionGroups: &listDimensionGroupsBody,
                      },
                  }
                  request.Body = &listBodybody
                  response, err := client.CreateDesignDerivativeIndex(request)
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

                  200            Success，返回data数据是 BatchOperationVO。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
