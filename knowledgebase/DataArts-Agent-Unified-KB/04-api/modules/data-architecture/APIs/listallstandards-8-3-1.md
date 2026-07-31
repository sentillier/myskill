---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "数据标准接口"
operation_id: "ListAllStandards"
method: "GET"
path: "/v2/{project_id}/design/standards"
risk_level: "read"
deprecated: false
source_pages: [873, 874, 875, 876, 877, 878, 879, 880, 881, 882, 883, 884, 885, 886, 887, 888, 889]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.3.1 获取数据标准集合 - ListAllStandards

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 873 -->

## 功能介绍
              根据查询条件分页获取数据标准集合，按修改时间降序排序。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/standards

**表 8-55 路径参数**
               参数              是否必选            参数类型     描述

               project_id      是               String   项目ID，获取方法请参见项目ID
                                                        和账号ID。

<!-- PDF page 874 -->

**表 8-56 Query 参数**

               参数             是否必选       参数类型      描述

               directory_id   否          String    目录ID。获取该目录下的数据标
                                                   准，如果有子目录，同时获取所
                                                   有子目录的数据标准。

               name_ch        否          String    按名称精确查询。

               name_en        否          String    按编码精确查询。

               begin_time     否          String    时间过滤左边界，与end_time
                                                   一起使用，只支持时间范围过
                                                   滤，单边过滤无效。格式遵循
                                                   RFC3339，精确到秒，UTC时
                                                   区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               end_time       否          String    时间过滤右边界，与begin_time
                                                   一起使用只支持时间范围过滤，
                                                   单边过滤无效。格式遵循
                                                   RFC3339，精确到秒，UTC时
                                                   区，即yyyy-mm-
                                                   ddTHH:MM:SSZ，如
                                                   1970-01-01T00:00:00Z。

               need_path      否          Boolean   查询数据标准时，是否查询数据
                                                   标准的目录信息。

               limit          否          Integer   每页查询条数，即查询Y条数
                                                   据。默认值50，取值范围
                                                   [1,100]。

               offset         否          Integer   查询起始坐标，即跳过X条数
                                                   据，仅支持0或limit的整数倍，
                                                   不满足则向下取整，默认值0。

## 请求参数

**表 8-57 请求 Header 参数**

               参数             是否必选       参数类型      描述

               X-Auth-Token   是          String    IAM Token，通过调用IAM服务
                                                   获取用户Token接口获取（响应
                                                   消息头中X-Subject-Token的
                                                   值）
                                                   使用Token认证时必选。

               workspace      是          String    工作空间ID，获取方法请参见实
                                                   例ID和工作空间ID。

<!-- PDF page 875 -->

参数             是否必选              参数类型           描述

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

**表 8-58 响应 Body 参数**

               参数                 参数类型                   描述

               data               data object            返回数据标准集合。

**表 8-59 data**

               参数                 参数类型                   描述

               value              value object           返回的数据标准详细信息。

**表 8-60 value**

               参数                 参数类型                   描述

               records            Array of               StandElementValueVO数组。
                                  StandElementVal
                                  ueVOList objects

               total              Integer                数据标准的总数。

**表 8-61 StandElementValueVOList**

               参数                 参数类型                   描述

               values             Array of               属性信息。
                                  StandElementVal
                                  ueVO objects

<!-- PDF page 876 -->

参数               参数类型              描述

               id               String            数据标准的ID，ID字符串。

               directory_id     String            标准所属目录，ID字符串。

               directory_path   String            目录树。

               row_id           String            标准行的ID，ID字符串。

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

**表 8-62 StandElementValueVO**
               参数               参数类型              描述

               fd_name          String            属性名称。

               fd_value         String            属性值。

               fd_id            String            属性定义的ID，ID字符串。

<!-- PDF page 877 -->

参数                 参数类型       描述

               directory_id       String     标准所属目录，ID字符串。

               row_id             String     标准所属行，ID字符串。

               id                 String     数据标准的ID，ID字符串。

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

**表 8-63 ApprovalVO**
               参数                 参数类型       描述

               id                 String     审批单ID，ID字符串。

               tenant_id          String     项目ID，获取方式参考接口路径参数
                                             “project_id”。

               name_ch            String     业务中文名。

               name_en            String     业务英文名。

               biz_id             String     业务ID，ID字符串。

<!-- PDF page 878 -->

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

<!-- PDF page 879 -->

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

<!-- PDF page 880 -->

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

**表 8-64 BizVersionManageVO**
               参数               参数类型       描述

               id               String     ID信息，ID字符串。

<!-- PDF page 881 -->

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

<!-- PDF page 882 -->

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

<!-- PDF page 883 -->

**表 8-65 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：401

**表 8-66 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：403

**表 8-67 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

              状态码：404

**表 8-68 响应 Body 参数**
               参数             参数类型      描述

               error_code     String    错误码，如DS.6000，请求处理失败。

               error_msg      String    错误信息。

               data           Object    返回的数据信息。

## 请求示例
              查询目录ID为1193957835831218179及其子目录下的前十条数据标准的集合。

<!-- PDF page 884 -->

GET https://{endpoint}/v2/{project_id}/design/standards?
              offset=1&limit=10&directory_id=1193957835831218179

## 响应示例
              状态码：200
              Success，返回data数据是该目录及其子目录下的全部数据标准集合，以及总数。
              {
                  "data" : {
                   "value" : {
                    "total" : 1,
                    "records" : [ {
                      "values" : [ {
                        "fd_name" : "nameCh",
                        "fd_value" : "test_czh_bug_0110",
                        "fd_id" : "1169308633595617280",
                        "directory_id" : "1193957835831218179",
                        "row_id" : "1195028291904507904",
                        "id" : "1195028291917090826",
                        "status" : "DRAFT",
                        "create_by" : "test_user",
                        "update_by" : "test_user",
                        "create_time" : "2024-01-11T15:35:47+08:00",
                        "update_time" : "2024-01-12T17:33:42+08:00"
                      }, {
                        "fd_name" : "nameEn",
                        "fd_value" : "DS000005",
                        "fd_id" : "1169308634786799616",
                        "directory_id" : "1193957835831218179",
                        "row_id" : "1195028291904507904",
                        "id" : "1195028291917090827",
                        "status" : "DRAFT",
                        "create_by" : "test_user",
                        "update_by" : "test_user",
                        "create_time" : "2024-01-11T15:35:47+08:00",
                        "update_time" : "2024-01-12T17:33:42+08:00"
                      }, {
                        "fd_name" : "dataType",
                        "fd_value" : "STRING",
                        "fd_id" : "1169308634803576832",
                        "directory_id" : "1193957835831218179",
                        "row_id" : "1195028291904507904",
                        "id" : "1195028291917090828",
                        "status" : "DRAFT",
                        "create_by" : "test_user",
                        "update_by" : "test_user",
                        "create_time" : "2024-01-11T15:35:47+08:00",
                        "update_time" : "2024-01-12T17:33:42+08:00"
                      }, {
                        "fd_name" : "dataLength",
                        "fd_value" : ",",
                        "fd_id" : "1169308634824548352",
                        "directory_id" : "1193957835831218179",
                        "row_id" : "1195028291904507904",
                        "id" : "1195028291917090816",
                        "status" : "DRAFT",
                        "create_by" : "test_user",
                        "update_by" : "test_user",
                        "create_time" : "2024-01-11T15:35:47+08:00",
                        "update_time" : "2024-01-12T17:33:42+08:00"
                      }, {
                        "fd_name" : "hasAllowValueList",
                        "fd_value" : "false",
                        "fd_id" : "1169308634841325568",
                        "directory_id" : "1193957835831218179",
                        "row_id" : "1195028291904507904",
                        "id" : "1195028291917090817",

<!-- PDF page 885 -->

"status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "allowList",
                   "fd_value" : "",
                   "fd_id" : "1169308634862297088",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090818",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "referCodeTable",
                   "fd_value" : "",
                   "fd_id" : "1169308634879074304",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090819",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "codeStandColumn",
                   "fd_value" : "",
                   "fd_id" : "1169308634895851520",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090820",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "ruleOwner",
                   "fd_value" : "",
                   "fd_id" : "1169308634933600256",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090821",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "dataMonitorOwner",
                   "fd_value" : "",
                   "fd_id" : "1169308634950377472",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090822",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "standardLevel",
                   "fd_value" : "",
                   "fd_id" : "1169308634971348992",

<!-- PDF page 886 -->

"directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090823",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "description",
                   "fd_value" : "",
                   "fd_id" : "1169308634988126208",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090824",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "englishName",
                   "fd_value" : "",
                   "fd_id" : "1194674245716848640",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195028291917090825",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-11T15:35:47+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "啊啊啊",
                   "fd_value" : "you can you up",
                   "fd_id" : "1194674245767180288",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195409867876298763",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-12T16:52:02+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 }, {
                   "fd_name" : "不不不",
                   "fd_value" : "no can no bb",
                   "fd_id" : "1194674684046856192",
                   "directory_id" : "1193957835831218179",
                   "row_id" : "1195028291904507904",
                   "id" : "1195409867876298764",
                   "status" : "DRAFT",
                   "create_by" : "test_user",
                   "update_by" : "test_user",
                   "create_time" : "2024-01-12T16:52:02+08:00",
                   "update_time" : "2024-01-12T17:33:42+08:00"
                 } ],
                 "id" : "1195028291904507904",
                 "directory_id" : "1193957835831218179",
                 "directory_path" : "test_czh2",
                 "row_id" : "1195028291904507904",
                 "status" : "DRAFT",
                 "approval_info" : null,
                 "new_biz" : null,
                 "from_public" : false,
                 "create_by" : "test_user",
                 "update_by" : "test_user",
                 "create_time" : "2024-01-11T15:35:47+08:00",
                 "update_time" : "2024-01-12T17:33:42+08:00"

<!-- PDF page 887 -->

}]
                      }
                  }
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

              public class ListAllStandardsSolution {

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
                           ListAllStandardsRequest request = new ListAllStandardsRequest();
                           try {
                              ListAllStandardsResponse response = client.listAllStandards(request);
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

<!-- PDF page 888 -->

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
                   request = ListAllStandardsRequest()
                   response = client.list_all_standards(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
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

                request := &model.ListAllStandardsRequest{}
                response, err := client.ListAllStandards(request)
                if err == nil {

<!-- PDF page 889 -->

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

                  200           Success，返回data数据是该目录及其子目录下的全部数据标准集合，
                                以及总数。

                  400           失败，用户请求非法。

                  401           失败，用户身份认证失败。

                  403           失败，用户无权限调用此API。

                  404           失败，用户请求API不存在。
