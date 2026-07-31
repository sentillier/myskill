---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "限定接口"
operation_id: "ListCondition"
method: "GET"
path: "/v2/{project_id}/design/conditions"
risk_level: "read"
deprecated: false
source_pages: [2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.16.1 查找业务限定 - ListCondition

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2004 -->

## 功能介绍
              通过中英文名称、描述、创建者、审核人、限定分组id、修改时间状态分页查找限定
              信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

<!-- PDF page 2005 -->

## URI
              GET /v2/{project_id}/design/conditions

**表 8-1038 路径参数**

               参数              是否必选            参数类型      描述

               project_id      是               String    项目ID，获取方法请参见项目ID
                                                         和账号ID。

**表 8-1039 Query 参数**

               参数              是否必选            参数类型      描述

               name            否               String    按名称或编码模糊查询。

               create_by       否               String    按创建者查询。

               approver        否               String    按审核人查询。

               status          否               String    业务状态。
                                                         枚举值：
                                                         ● DRAFT: 草稿
                                                         ● PUBLISH_DEVELOPING: 发
                                                           布待审批
                                                         ● PUBLISHED: 已发布
                                                         ● OFFLINE_DEVELOPING: 下
                                                           线待审批
                                                         ● OFFLINE: 已下线
                                                         ● REJECT: 已驳回

               begin_time      否               String    时间过滤左边界，与end_time
                                                         一起使用，只支持时间范围过
                                                         滤，单边过滤无效。格式遵循
                                                         RFC3339，精确到秒，UTC时
                                                         区，即yyyy-mm-
                                                         ddTHH:MM:SSZ，如
                                                         1970-01-01T00:00:00Z。

               end_time        否               String    时间过滤右边界，与begin_time
                                                         一起使用只支持时间范围过滤，
                                                         单边过滤无效。格式遵循
                                                         RFC3339，精确到秒，UTC时
                                                         区，即yyyy-mm-
                                                         ddTHH:MM:SSZ，如
                                                         1970-01-01T00:00:00Z。

               limit           否               Integer   每页查询条数，即查询Y条数
                                                         据。默认值50，取值范围
                                                         [1,100]。

<!-- PDF page 2006 -->

参数             是否必选              参数类型           描述

               offset         否                 Integer        查询起始坐标，即跳过X条数
                                                               据，仅支持0或limit的整数倍，
                                                               不满足则向下取整，默认值0。

## 请求参数

**表 8-1040 请求 Header 参数**
               参数             是否必选              参数类型           描述

               X-Auth-Token   是                 String         IAM Token，通过调用IAM服务
                                                               获取用户Token接口获取（响应
                                                               消息头中X-Subject-Token的
                                                               值）
                                                               使用Token认证时必选。

               workspace      是                 String         工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

               X-Project-Id   否                 String         项目ID，获取方法请参见项目ID
                                                               和账号ID。
                                                               多project场景采用AK/SK认证的
                                                               接口请求，则该字段必选。

               Content-Type   否                 String         默认值：application/
                                                               json;charset=UTF-8
                                                               可选，有Body体的情况下必
                                                               选，没有Body体则无需填写和
                                                               校验。

## 响应参数
              状态码：200

**表 8-1041 响应 Body 参数**
               参数                 参数类型                    描述

               data               data object             data，统一的返回结果的最外层数据结
                                                          构。

<!-- PDF page 2007 -->

**表 8-1042 data**
               参数               参数类型           描述

               value            value object   value，统一的返回结果的外层数据结
                                               构。

**表 8-1043 value**
               参数               参数类型           描述

               total            Integer        总量。

               records          Array of       ConditionVO信息。
                                ConditionVO
                                objects

**表 8-1044 ConditionVO**
               参数               参数类型           描述

               id               String         编码，ID字符串。

               name_en          String         字段名

               name_ch          String         业务属性。

               description      String         描述。

               create_by        String         创建人。

<!-- PDF page 2008 -->

参数                  参数类型       描述

               condition_fn        String     限定计算方法。
                                              枚举值：
                                              ● LAST_YEAR: 前一年
                                              ● CURRENT_YEAR: 本年
                                              ● BETWEEN_YEAR: 自定义年区间
                                              ● LAST_MONTH: 前一月
                                              ● CURRENT_MONTH: 本月
                                              ● BETWEEN_MONTH: 自定义月区间
                                              ● LAST_DAY: 前一天
                                              ● CURRENT_DAY: 本日
                                              ● BETWEEN_DAY: 自定义日区间
                                              ● LAST_HOUR: 上一小时
                                              ● CURRENT_HOUR: 当前小时
                                              ● BETWEEN_HOUR: 自定义小时区间
                                              ● LAST_MINUTE: 上一分钟
                                              ● CURRENT_MINUTE: 当前分钟
                                              ● BETWEEN_MINUTE: 自定义分钟区间

               condition_fn_para   String     限定计算参数。
               m

               status              String     实体的发布状态，只读，创建和更新时
                                              无需填写。
                                              枚举值：
                                              ● DRAFT: 草稿
                                              ● PUBLISH_DEVELOPING: 发布待审核
                                              ● PUBLISHED: 已发布
                                              ● OFFLINE_DEVELOPING: 下线待审核
                                              ● OFFLINE: 已下线
                                              ● REJECT: 已驳回

               create_time         String     创建时间，只读，格式遵循RFC3339，
                                              精确到秒，UTC时区，即yyyy-mm-
                                              ddTHH:MM:SSZ，如
                                              1970-01-01T00:00:00Z。

               update_time         String     更新时间，只读，格式遵循RFC3339，
                                              精确到秒，UTC时区，即yyyy-mm-
                                              ddTHH:MM:SSZ，如
                                              1970-01-01T00:00:00Z。

<!-- PDF page 2009 -->

参数               参数类型              描述

               approval_info    ApprovalVO        审批信息,只读参数。业务对象最近一次
                                object            的审批信息，包括审批的业务详情、审
                                                  核人信息、审核时间等。

               new_biz          BizVersionManag   业务版本管理，只读。
                                eVO object

               base_time        Integer           基准时间。

**表 8-1045 ApprovalVO**
               参数               参数类型              描述

               id               String            审批单ID，ID字符串。

               tenant_id        String            项目ID，获取方式参考接口路径参数
                                                  “project_id”。

               name_ch          String            业务中文名。

               name_en          String            业务英文名。

               biz_id           String            业务ID，ID字符串。

<!-- PDF page 2010 -->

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

<!-- PDF page 2011 -->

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

<!-- PDF page 2012 -->

参数               参数类型        描述

               create_by        String      创建者。

               l1               String      主题域分组中文名，只读，创建和更新
                                            时无需填写。

               l2               String      主题域中文名，只读，创建和更新时无
                                            需填写。

               l3               String      业务对象中文名，只读，创建和更新时
                                            无需填写。

               approval_time    String      审核时间。

               approver         String      审核人。

               email            String      审核人邮箱。

               msg              String      审核信息。

               directory_path   String      目录树。

**表 8-1046 BizVersionManageVO**
               参数               参数类型        描述

               id               String      ID信息，ID字符串。

<!-- PDF page 2013 -->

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

<!-- PDF page 2014 -->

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

<!-- PDF page 2015 -->

**表 8-1047 响应 Body 参数**
                  参数                       参数类型                   描述

                  error_code               String                 错误码，如DS.6000，请求处理失败。

                  error_msg                String                 错误信息。

                  data                     Object                 返回的数据信息。

              状态码：401

**表 8-1048 响应 Body 参数**
                  参数                       参数类型                   描述

                  error_code               String                 错误码，如DS.6000，请求处理失败。

                  error_msg                String                 错误信息。

                  data                     Object                 返回的数据信息。

              状态码：403

**表 8-1049 响应 Body 参数**
                  参数                       参数类型                   描述

                  error_code               String                 错误码，如DS.6000，请求处理失败。

                  error_msg                String                 错误信息。

                  data                     Object                 返回的数据信息。

## 请求示例
              查找时间限定信息。
              GET https://{endpoint}/v2/{project_id}/design/conditions?condition_type=TIME_CONDITION

## 响应示例
              状态码：200
              Success，返回data数据是ConditionVO数组，以及总数。
              {
                  "data" : {
                   "value" : {
                    "total" : 29,
                    "records" : [ {
                      "id" : "1204396387974955008",
                      "name_en" : "last_month",

<!-- PDF page 2016 -->

"name_ch" : "前一月",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "LAST_MONTH",
                  "condition_fn_param" : "0",
                  "status" : "PUBLISHED",
                  "create_time" : "2024-02-06T12:01:15+08:00",
                  "update_time" : "2024-03-07T18:01:43+08:00",
                  "approval_info" : {
                    "id" : "1215358735950708736",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1204396387974955008",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "PUBLISHED",
                    "approval_status" : "APPROVED",
                    "approval_type" : null,
                    "submit_time" : "2024-03-07T18:01:43+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,
                    "approval_time" : "2024-03-07T18:01:43+08:00",
                    "approver" : "test_user",
                    "email" : null,
                    "msg" : "Fast Approval OK.",
                    "directory_path" : null
                  },
                  "new_biz" : null,
                  "base_time" : 1
                }, {
                  "id" : "1167067126117302272",
                  "name_en" : "t003",
                  "name_ch" : "t003",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "LAST_YEAR",
                  "condition_fn_param" : "0",
                  "status" : "PUBLISHED",
                  "create_time" : "2023-10-26T11:48:06+08:00",
                  "update_time" : "2023-11-09T13:36:28+08:00",
                  "approval_info" : {
                    "id" : "1172167829596860416",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1167067126117302272",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "PUBLISHED",
                    "approval_status" : "APPROVED",
                    "approval_type" : null,
                    "submit_time" : "2023-11-09T13:36:28+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,
                    "approval_time" : "2023-11-09T13:36:28+08:00",
                    "approver" : "test_user",
                    "email" : null,
                    "msg" : "Fast Approval OK. (Associated Publish By t003, Automatic Approval.)",
                    "directory_path" : null
                  },

<!-- PDF page 2017 -->

"new_biz" : null,
                     "base_time" : null
                   }, {
                     "id" : "1163941657377488896",
                     "name_en" : "t002",
                     "name_ch" : "t002",
                     "description" : "",
                     "create_by" : "test_user",
                     "condition_fn" : "LAST_YEAR",
                     "condition_fn_param" : "0",
                     "status" : "PUBLISHED",
                     "create_time" : "2023-10-17T20:48:36+08:00",
                     "update_time" : "2023-10-18T13:57:14+08:00",
                     "approval_info" : {
                       "id" : "1163941893843959808",
                       "tenant_id" : null,
                       "name_ch" : null,
                       "name_en" : null,
                       "biz_id" : "1163941657377488896",
                       "biz_type" : null,
                       "biz_info" : null,
                       "biz_info_obj" : null,
                       "biz_version" : 0,
                       "biz_status" : "PUBLISHED",
                       "approval_status" : "APPROVED",
                       "approval_type" : null,
                       "submit_time" : "2023-10-17T20:49:32+08:00",
                       "create_by" : null,
                       "l1" : null,
                       "l2" : null,
                       "l3" : null,
                       "approval_time" : "2023-10-17T21:20:02+08:00",
                       "approver" : "test_user",
                       "email" : null,
                       "msg" : "1",
                       "directory_path" : null
                     },
                     "new_biz" : {
                       "id" : null,
                       "biz_type" : "TIME_CONDITION",
                       "biz_id" : "1163941657377488896",
                       "biz_info" : "{\"versionName\":null,\"versionTag\":null,\"versionId\":null,\"createBy
              \":\"0833a573fe80d5401f6dc010a775569a\",\"updateBy\":\"0833a573fe80d5401f6dc010a775569a
              \",\"createTime\":1697546916000,\"updateTime\":1698292074309,\"l3Id\":null,\"l2Id\":null,\"alias
              \":null,\"encoding\":null,\"prefix\":null,\"codeNum\":null,\"id\":\"1163941657377488896\",\"tenantId
              \":\"0833a5737480d53b2f25c010dc1a7b88-workspace-eeb055e69c624311b6b9cfee89a4ec70\",\"nameCh
              \":\"t002\",\"nameEn\":\"t002\",\"description\":\"\",\"conditionFn\":\"LAST_YEAR\",\"calExp
              \":null,\"conditionFnParam\":\"0\",\"status\":\"PUBLISHED\",\"enableFlag\":true,\"nameTranslate
              \":null,\"descriptionTranslate\":null,\"baseTime\":null,\"lastL2Id\":null}",
                       "status" : "DRAFT",
                       "biz_version" : 0,
                       "create_time" : "2023-10-26T11:47:54+08:00",
                       "update_time" : "2023-10-26T11:47:54+08:00"
                     },
                     "base_time" : null
                   }, {
                     "id" : "1163941632085835776",
                     "name_en" : "t001",
                     "name_ch" : "t001",
                     "description" : "",
                     "create_by" : "test_user",
                     "condition_fn" : "LAST_YEAR",
                     "condition_fn_param" : "0",
                     "status" : "OFFLINE",
                     "create_time" : "2023-10-17T20:48:30+08:00",
                     "update_time" : "2023-10-24T20:15:22+08:00",
                     "approval_info" : null,
                     "new_biz" : null,
                     "base_time" : null

<!-- PDF page 2018 -->

}, {
                  "id" : "1163884268984922112",
                  "name_en" : "sj1017",
                  "name_ch" : "sj1017",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "LAST_YEAR",
                  "condition_fn_param" : "0",
                  "status" : "PUBLISHED",
                  "create_time" : "2023-10-17T17:00:34+08:00",
                  "update_time" : "2023-10-30T16:37:42+08:00",
                  "approval_info" : {
                    "id" : "1163926109700734976",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1163884268984922112",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "PUBLISHED",
                    "approval_status" : "APPROVED",
                    "approval_type" : null,
                    "submit_time" : "2023-10-17T19:46:49+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,
                    "approval_time" : "2023-10-17T19:50:00+08:00",
                    "approver" : "test_user",
                    "email" : null,
                    "msg" : "ok",
                    "directory_path" : null
                  },
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1155167466507448320",
                  "name_en" : "lix",
                  "name_ch" : "lix",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "LAST_MONTH",
                  "condition_fn_param" : "0",
                  "status" : "PUBLISHED",
                  "create_time" : "2023-09-23T15:43:06+08:00",
                  "update_time" : "2023-10-17T20:46:11+08:00",
                  "approval_info" : {
                    "id" : "1155919632490725376",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1155167466507448320",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "PUBLISHED",
                    "approval_status" : "APPROVED",
                    "approval_type" : null,
                    "submit_time" : "2023-09-25T17:31:56+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,
                    "approval_time" : "2023-09-25T17:31:56+08:00",
                    "approver" : "test_user",
                    "email" : null,

<!-- PDF page 2019 -->

"msg" : "Fast Approval OK. (Associated Publish By lix, Automatic Approval.)",
                       "directory_path" : null
                     },
                     "new_biz" : {
                       "id" : null,
                       "biz_type" : "TIME_CONDITION",
                       "biz_id" : "1155167466507448320",
                       "biz_info" : "{\"versionName\":null,\"versionTag\":null,\"versionId\":null,\"createBy
              \":\"0833a573fe80d5401f6dc010a775569a\",\"updateBy\":\"0833a573fe80d5401f6dc010a775569a
              \",\"createTime\":1695454986000,\"updateTime\":1698149390708,\"l3Id\":null,\"l2Id\":null,\"alias
              \":null,\"encoding\":null,\"prefix\":null,\"codeNum\":null,\"id\":\"1155167466507448320\",\"tenantId
              \":\"0833a5737480d53b2f25c010dc1a7b88-workspace-eeb055e69c624311b6b9cfee89a4ec70\",\"nameCh
              \":\"lix\",\"nameEn\":\"lix\",\"description\":\"\",\"conditionFn\":\"LAST_MONTH\",\"calExp
              \":null,\"conditionFnParam\":\"0\",\"status\":\"PUBLISHED\",\"enableFlag\":true,\"nameTranslate
              \":null,\"descriptionTranslate\":null,\"baseTime\":2,\"lastL2Id\":null}",
                       "status" : "DRAFT",
                       "biz_version" : 0,
                       "create_time" : "2023-10-24T20:09:51+08:00",
                       "update_time" : "2023-10-24T20:09:51+08:00"
                     },
                     "base_time" : 2
                   }, {
                     "id" : "1154507394794024960",
                     "name_en" : "oi11",
                     "name_ch" : "oi11",
                     "description" : "",
                     "create_by" : "test_user",
                     "condition_fn" : "LAST_YEAR",
                     "condition_fn_param" : "0",
                     "status" : "PUBLISHED",
                     "create_time" : "2023-09-21T20:00:13+08:00",
                     "update_time" : "2023-10-17T16:54:20+08:00",
                     "approval_info" : {
                       "id" : "1163882705348386816",
                       "tenant_id" : null,
                       "name_ch" : null,
                       "name_en" : null,
                       "biz_id" : "1154507394794024960",
                       "biz_type" : null,
                       "biz_info" : null,
                       "biz_info_obj" : null,
                       "biz_version" : 0,
                       "biz_status" : "PUBLISHED",
                       "approval_status" : "APPROVED",
                       "approval_type" : null,
                       "submit_time" : "2023-10-17T16:54:21+08:00",
                       "create_by" : null,
                       "l1" : null,
                       "l2" : null,
                       "l3" : null,
                       "approval_time" : "2023-10-17T16:54:20+08:00",
                       "approver" : "test_user",
                       "email" : null,
                       "msg" : "Fast Approval OK.",
                       "directory_path" : null
                     },
                     "new_biz" : null,
                     "base_time" : null
                   }, {
                     "id" : "1154507340083523584",
                     "name_en" : "lxy0101",
                     "name_ch" : "lxy0101",
                     "description" : "",
                     "create_by" : "test_user",
                     "condition_fn" : "LAST_YEAR",
                     "condition_fn_param" : "0",
                     "status" : "PUBLISHED",
                     "create_time" : "2023-09-21T20:00:00+08:00",
                     "update_time" : "2023-10-30T16:37:06+08:00",

<!-- PDF page 2020 -->

"approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1150823722467344384",
                  "name_en" : "current_month",
                  "name_ch" : "当前月",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "CURRENT_MONTH",
                  "condition_fn_param" : "0",
                  "status" : "PUBLISHED",
                  "create_time" : "2023-09-11T16:02:37+08:00",
                  "update_time" : "2023-09-11T16:02:37+08:00",
                  "approval_info" : {
                    "id" : "1150823723427840000",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1150823722467344384",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "PUBLISHED",
                    "approval_status" : "APPROVED",
                    "approval_type" : null,
                    "submit_time" : "2023-09-11T16:02:37+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,
                    "approval_time" : "2023-09-11T16:02:37+08:00",
                    "approver" : "test_user",
                    "email" : null,
                    "msg" : "Fast Approval OK.",
                    "directory_path" : null
                  },
                  "new_biz" : null,
                  "base_time" : 1
                }, {
                  "id" : "1128840997309136896",
                  "name_en" : "aa",
                  "name_ch" : "a",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-1,1",
                  "status" : "REJECT",
                  "create_time" : "2023-07-13T00:11:07+08:00",
                  "update_time" : "2024-02-27T21:44:53+08:00",
                  "approval_info" : {
                    "id" : "1200506282973483008",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1128840997309136896",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "REJECT",
                    "approval_status" : "REJECT",
                    "approval_type" : null,
                    "submit_time" : "2024-01-26T18:23:22+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,

<!-- PDF page 2021 -->

"approval_time" : "2024-02-27T21:44:53+08:00",
                    "approver" : "test_user",
                    "email" : null,
                    "msg" : "no",
                    "directory_path" : null
                  },
                  "new_biz" : null,
                  "base_time" : 1
                }, {
                  "id" : "1128832688892035072",
                  "name_en" : "last_year",
                  "name_ch" : "前一年",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "LAST_YEAR",
                  "condition_fn_param" : "0",
                  "status" : "PUBLISHED",
                  "create_time" : "2023-07-12T23:38:06+08:00",
                  "update_time" : "2023-07-12T23:38:11+08:00",
                  "approval_info" : {
                    "id" : "1128832714003333120",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1128832688892035072",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "PUBLISHED",
                    "approval_status" : "APPROVED",
                    "approval_type" : null,
                    "submit_time" : "2023-07-12T23:38:12+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,
                    "approval_time" : "2023-07-12T23:38:11+08:00",
                    "approver" : "test_user",
                    "email" : null,
                    "msg" : "Fast Approval OK.",
                    "directory_path" : null
                  },
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1128831725523312640",
                  "name_en" : "bbbbb",
                  "name_ch" : "bbb",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "LAST_YEAR",
                  "condition_fn_param" : "0",
                  "status" : "DRAFT",
                  "create_time" : "2023-07-12T23:34:16+08:00",
                  "update_time" : "2023-07-12T23:34:16+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1128831552864788480",
                  "name_en" : "aaa",
                  "name_ch" : "aaa",
                  "description" : "",
                  "create_by" : "test_user",
                  "condition_fn" : "CURRENT_YEAR",
                  "condition_fn_param" : "0",
                  "status" : "DRAFT",
                  "create_time" : "2023-07-12T23:33:35+08:00",

<!-- PDF page 2022 -->

"update_time" : "2023-07-12T23:34:33+08:00",
                     "approval_info" : null,
                     "new_biz" : null,
                     "base_time" : null
                   }, {
                     "id" : "1109414797142806528",
                     "name_en" : "1m_year_on_year",
                     "name_ch" : "最近30天_去年同期",
                     "description" : "",
                     "create_by" : "test_user",
                     "condition_fn" : "BETWEEN_DAY",
                     "condition_fn_param" : "-395,-365",
                     "status" : "PUBLISHED",
                     "create_time" : "2023-05-20T09:38:20+08:00",
                     "update_time" : "2023-05-20T09:38:19+08:00",
                     "approval_info" : {
                       "id" : "1109414797620957184",
                       "tenant_id" : null,
                       "name_ch" : null,
                       "name_en" : null,
                       "biz_id" : "1109414797142806528",
                       "biz_type" : null,
                       "biz_info" : null,
                       "biz_info_obj" : null,
                       "biz_version" : 0,
                       "biz_status" : "PUBLISHED",
                       "approval_status" : "APPROVED",
                       "approval_type" : null,
                       "submit_time" : "2023-05-20T09:38:20+08:00",
                       "create_by" : null,
                       "l1" : null,
                       "l2" : null,
                       "l3" : null,
                       "approval_time" : "2023-05-20T09:38:19+08:00",
                       "approver" : "test_user",
                       "email" : null,
                       "msg" : "Fast Approval OK.",
                       "directory_path" : null
                     },
                     "new_biz" : {
                       "id" : null,
                       "biz_type" : "TIME_CONDITION",
                       "biz_id" : "1109414797142806528",
                       "biz_info" : "{\"versionName\":null,\"versionTag\":null,\"versionId\":null,\"createBy
              \":\"0833a573fe80d5401f6dc010a775569a\",\"updateBy\":null,\"createTime\":1684546700000,\"updateTime
              \":1684546699000,\"l3Id\":null,\"l2Id\":null,\"alias\":null,\"encoding\":null,\"prefix\":null,\"codeNum
              \":null,\"id\":\"1109414797142806528\",\"tenantId\":\"0833a5737480d53b2f25c010dc1a7b88-workspace-
              eeb055e69c624311b6b9cfee89a4ec70\",\"nameCh\":\"最近30天_去年同期\",\"nameEn\":\"1m_year_on_year
              \",\"description\":\"\",\"conditionFn\":\"BETWEEN_DAY\",\"calExp\":null,\"conditionFnParam
              \":\"-395,-365\",\"status\":\"PUBLISHED\",\"enableFlag\":true,\"nameTranslate\":null,\"descriptionTranslate
              \":null,\"baseTime\":null,\"lastL2Id\":null}",
                       "status" : "DRAFT",
                       "biz_version" : 0,
                       "create_time" : "2023-06-01T14:17:10+08:00",
                       "update_time" : "2023-06-01T14:17:10+08:00"
                     },
                     "base_time" : null
                   }, {
                     "id" : "1109414655866064896",
                     "name_en" : "1m_prior_period",
                     "name_ch" : "最近30天_上期",
                     "description" : "",
                     "create_by" : "test_user",
                     "condition_fn" : "BETWEEN_DAY",
                     "condition_fn_param" : "-60,-30",
                     "status" : "PUBLISHED",
                     "create_time" : "2023-05-20T09:37:46+08:00",
                     "update_time" : "2023-05-20T09:37:46+08:00",
                     "approval_info" : {

<!-- PDF page 2023 -->

"id" : "1109414656310661120",
                    "tenant_id" : null,
                    "name_ch" : null,
                    "name_en" : null,
                    "biz_id" : "1109414655866064896",
                    "biz_type" : null,
                    "biz_info" : null,
                    "biz_info_obj" : null,
                    "biz_version" : 0,
                    "biz_status" : "PUBLISHED",
                    "approval_status" : "APPROVED",
                    "approval_type" : null,
                    "submit_time" : "2023-05-20T09:37:46+08:00",
                    "create_by" : null,
                    "l1" : null,
                    "l2" : null,
                    "l3" : null,
                    "approval_time" : "2023-05-20T09:37:46+08:00",
                    "approver" : "test_user",
                    "email" : null,
                    "msg" : "Fast Approval OK.",
                    "directory_path" : null
                  },
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812749",
                  "name_en" : "f4w",
                  "name_ch" : "未来4周",
                  "description" : "历史数据的每天平均值*7*4",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "1,28",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812748",
                  "name_en" : "f1w",
                  "name_ch" : "未来7天",
                  "description" : "历史数据的每天平均值*7",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "1,7",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812747",
                  "name_en" : "1h",
                  "name_ch" : "最近1小时",
                  "description" : "上一个小时的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_HOUR",
                  "condition_fn_param" : "-1,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812746",

<!-- PDF page 2024 -->

"name_en" : "td",
                  "name_ch" : "截止当日",
                  "description" : "截止计算日期（包括）的所有数据(近10年内)",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-3650,0",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812745",
                  "name_en" : "b30d",
                  "name_ch" : "30天前的一天",
                  "description" : "往前第31天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-31,-30",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812744",
                  "name_en" : "bh",
                  "name_ch" : "180天以前所有",
                  "description" : "截止180天前（往前第181天）的所有数据(近10年内)，before half-year",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-3650,-181",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812743",
                  "name_en" : "6m",
                  "name_ch" : "最近180天",
                  "description" : "截止昨天共180天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-180,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812742",
                  "name_en" : "3m",
                  "name_ch" : "最近90天",
                  "description" : "截止昨天共90天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-90,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {

<!-- PDF page 2025 -->

"id" : "1013133487357812741",
                  "name_en" : "2m",
                  "name_ch" : "最近60天",
                  "description" : "截止昨天共60天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-60,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812740",
                  "name_en" : "1m",
                  "name_ch" : "最近30天",
                  "description" : "截止昨天共30天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-30,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812739",
                  "name_en" : "2w",
                  "name_ch" : "最近14天",
                  "description" : "截止昨天共14天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-14,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812738",
                  "name_en" : "1w",
                  "name_ch" : "最近7天",
                  "description" : "截止昨天共7天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-7,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null
                }, {
                  "id" : "1013133487357812737",
                  "name_en" : "3d",
                  "name_ch" : "最近3天",
                  "description" : "截止昨天共3天的数据",
                  "create_by" : "SYSTEM",
                  "condition_fn" : "BETWEEN_DAY",
                  "condition_fn_param" : "-3,-1",
                  "status" : "PUBLISHED",
                  "create_time" : "2022-08-27T17:10:46+08:00",
                  "update_time" : "2022-08-27T17:10:46+08:00",
                  "approval_info" : null,
                  "new_biz" : null,
                  "base_time" : null

<!-- PDF page 2026 -->

}, {
                            "id" : "1013133487357812736",
                            "name_en" : "1d",
                            "name_ch" : "最近1天",
                            "description" : "昨天的值",
                            "create_by" : "SYSTEM",
                            "condition_fn" : "BETWEEN_DAY",
                            "condition_fn_param" : "-1,-1",
                            "status" : "PUBLISHED",
                            "create_time" : "2022-08-27T17:10:46+08:00",
                            "update_time" : "2022-08-27T17:10:46+08:00",
                            "approval_info" : null,
                            "new_biz" : null,
                            "base_time" : null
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
              {
                  "error_code" : "DS.60xx",
                  "error_msg" : "The user does not have permission to call this API."
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ListConditionSolution {

                      public static void main(String[] args) {
                        // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great

<!-- PDF page 2027 -->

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
                      ListConditionRequest request = new ListConditionRequest();
                      try {
                         ListConditionResponse response = client.listCondition(request);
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
                     request = ListConditionRequest()
                     response = client.list_condition(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)

<!-- PDF page 2028 -->

print(e.error_code)
                    print(e.error_msg)

## Go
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

                  request := &model.ListConditionRequest{}
                  response, err := client.ListCondition(request)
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

                  200            Success，返回data数据是ConditionVO数组，以及总数。

                  400            BadRequest

                  401            Unauthorized

                  403            Forbidden
