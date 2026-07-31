---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "质量报告接口"
operation_id: "GetQualityReportTechnologyScores"
method: "GET"
path: "/v2/{project_id}/quality/report/technology/scores"
risk_level: "read"
deprecated: false
source_pages: [2993, 2994, 2995, 2996]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.7.6 获取质量报告技术报告数据 - GetQualityReportTechnologyScores

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2993 -->

## 功能介绍
              获取质量报告技术报告数据。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/report/technology/scores

**表 9-152 路径参数**

               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

**表 9-153 Query 参数**

               参数              是否必选             参数类型            描述

               data_connecti   否                String          数据连接id，通过管理中心获取
               on_id                                            连接ID。

               database_na     否                String          数据库名称。
               me

               table_name      否                String          表名称。

               data_connecti   否                String          数据连接评分排序，0表示升
               on_score_orde                                    序，1表示降序，与其他排序条
               r                                                件互斥。

               database_scor   否                String          数据库评分排序，0表示升序，
               e_order                                          1表示降序，与其他排序条件互
                                                                斥。

<!-- PDF page 2994 -->

参数               是否必选          参数类型          描述

               table_score_or   否             String        数据表评分排序，0表示升序，
               der                                          1表示降序，与其他排序条件互
                                                            斥。

               start_timesta    否             Long          开始时间戳。
               mp

               end_timestam     否             Long          结束时间戳。
               p

               limit            否             Long          分页条数,取值范围[0,100]。

               offset           否             Long          分页偏移量,最小值0。

## 请求参数

**表 9-154 请求 Header 参数**

               参数               是否必选          参数类型          描述

               workspace        是             String        DataArts Studio工作空间ID，
                                                            获取方法请参见实例ID和工作空
                                                            间ID。

               X-Auth-Token     是             String        IAM Token，Token获取请参见
                                                            认证鉴权。

## 响应参数
              状态码：200

**表 9-155 响应 Body 参数**

               参数                   参数类型               描述

               count                Integer            数据条数。

               scores               Array of           返回数据列表TechnologyScoreVO。
                                    TechScoreVo
                                    objects

**表 9-156 TechScoreVo**

               参数                   参数类型               描述

               data_connection_i    String             数据连接ID。
               d

<!-- PDF page 2995 -->

参数                      参数类型                     描述

                  data_connection_        String                   数据连接名称。
                  name

                  database_name           String                   数据库名称。

                  table_name              String                   数据表名名称。

                  data_connection_s       Double                   数据连接评分。
                  core

                  database_score          Double                   数据库评分。

                  table_score             Double                   表评分。

              状态码：400

**表 9-157 响应 Body 参数**
                  参数                      参数类型                     描述

                  error_code              String                   错误码，如DQC.0000表示请求处理成
                                                                   功。

                  error_msg               String                   错误信息。

              状态码：500

**表 9-158 响应 Body 参数**
                  参数                      参数类型                     描述

                  error_code              String                   错误码，如DQC.0000表示请求处理成
                                                                   功。

                  error_msg               String                   错误信息。

## 请求示例
              GET /v2/0833a5737480d53b2f25c010dc1a7b88/quality/report/technology/scores

## 响应示例
              状态码：200
              Success
              {
                  "count" : 1,
                  "scores" : [ {
                   "data_connection_id" : "2d9dcb2076b34bbab1c675f070d6af9d",

<!-- PDF page 2996 -->

"data_connection_name" : "dws",
                   "data_connection_score" : 65.0,
                   "database_name" : "postgres",
                   "database_score" : 65.0,
                   "table_name" : "public.test",
                   "table_score" : 0.0
                  }]
              }

## 状态码
                  状态码            描述

                  200            Success

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
