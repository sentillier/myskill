---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "质量报告接口"
operation_id: "GetQualityReportTrend"
method: "GET"
path: "/v2/{project_id}/quality/report/trend"
risk_level: "read"
deprecated: false
source_pages: [2983, 2984, 2985, 2986]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.7.3 获取质量报告趋势 - GetQualityReportTrend

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2983 -->

## 功能介绍
              获取质量报告趋势。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●       如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●       如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/report/trend

**表 9-132 路径参数**

                  参数                 是否必选        参数类型     描述

                  project_id         是           String   项目ID，获取方法请参见项目ID
                                                          和账号ID。

**表 9-133 Query 参数**

                  参数                 是否必选        参数类型     描述

                  quality_score_     是           String   质量评分维度。
                  dimension

<!-- PDF page 2984 -->

参数              是否必选          参数类型          描述

               l1              否             String        主题域分组(业务报告有效)。

               l2              否             String        主题域(业务报告有效)。

               l3              否             String        业务对象(业务报告有效)。

               data_connecti   否             String        数据连接id(技术报告有效)。
               on_id

               database_na     否             String        数据库名称(技术报告有效)。
               me

               table_name      否             String        数据表名称(技术报告有效)。

               start_timesta   否             Long          开始时间戳。
               mp

               end_timestam    否             Long          结束时间戳。
               p

## 请求参数

**表 9-134 请求 Header 参数**
               参数              是否必选          参数类型          描述

               workspace       是             String        DataArts Studio工作空间ID，
                                                           获取方法请参见实例ID和工作空
                                                           间ID。

               X-Auth-Token    是             String        IAM Token，Token获取请参见
                                                           认证鉴权。

## 响应参数
              状态码：200

**表 9-135 响应 Body 参数**
               参数                  参数类型               描述

               trends              Array of           分数时间变化趋势数组ScoreTrendVO。
                                   ScoreTrendVO
                                   objects

<!-- PDF page 2985 -->

**表 9-136 ScoreTrendVO**
                  参数                       参数类型                描述

                  score                    Double              分数。

                  timestamp                String              时间戳。

              状态码：400

**表 9-137 响应 Body 参数**
                  参数                       参数类型                描述

                  error_code               String              错误码，如DQC.0000表示请求处理成
                                                               功。

                  error_msg                String              错误信息。

              状态码：500

**表 9-138 响应 Body 参数**
                  参数                       参数类型                描述

                  error_code               String              错误码，如DQC.0000表示请求处理成
                                                               功。

                  error_msg                String              错误信息。

## 请求示例
              GET /v2/0833a5737480d53b2f25c010dc1a7b88/quality/report/trend?
              data_connection_id=2d9dcb2076b34bbab1c675f070d6af9d&quality_score_dimension=technology

## 响应示例
              状态码：200
              Success
              {
                  "trends" : [ {
                    "score" : 57.63,
                    "timestamp" : "1669132800000"
                  }, {
                    "score" : 56.92,
                    "timestamp" : "1669219200000"
                  }, {
                    "score" : 60.27,
                    "timestamp" : "1669305600000"
                  }, {
                    "score" : 59.54,
                    "timestamp" : "1669392000000"

<!-- PDF page 2986 -->

}, {
                    "score" : 65.07,
                    "timestamp" : "1669478400000"
                  }, {
                    "score" : 57.19,
                    "timestamp" : "1669564800000"
                  }, {
                    "score" : 56.75,
                    "timestamp" : "1669651200000"
                  }]
              }

## 状态码
                  状态码            描述

                  200            Success

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
