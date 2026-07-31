---
service: "DataArts Studio"
kind: "api"
module: "data-quality"
section: "质量报告接口"
operation_id: "GetQualityReportSubRuleResults"
method: "GET"
path: "/v2/{project_id}/quality/report/sub-rule/results"
risk_level: "read"
deprecated: false
source_pages: [2989, 2990, 2991, 2992]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 9.7.5 获取质量报告子规则字段评分 - GetQualityReportSubRuleResults

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 2989 -->

## 功能介绍
              获取质量报告子规则字段评分。

<!-- PDF page 2990 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/quality/report/sub-rule/results

**表 9-146 路径参数**

               参数               是否必选            参数类型             描述

               project_id       是               String           项目ID，获取方法请参见项目ID
                                                                 和账号ID。

**表 9-147 Query 参数**

               参数               是否必选            参数类型             描述

               data_connecti    否               String           数据连接id，如果是获取技术报
               on_id                                             告规则评分，请务必填写
                                                                 data_connection_id，
                                                                 database_name，table_name
                                                                 参数值。

               database_na      否               String           数据库名称，如果是获取技术报
               me                                                告规则评分，请务必填写
                                                                 data_connection_id，
                                                                 database_name，table_name
                                                                 参数值。

               table_name       否               String           表名称，如果是获取技术报告规
                                                                 则评分，请务必填写
                                                                 data_connection_id，
                                                                 database_name，table_name
                                                                 参数值。

               table_object_    否               String           数据表对象名（数据连接.库.模
               name                                              式表/表）。如果是获取业务报
                                                                 告规则评分，
                                                                 data_connection_id，
                                                                 database_name，table_name
                                                                 参数值不需要填写，只需要填写
                                                                 table_object_name参数值。

<!-- PDF page 2991 -->

参数               是否必选             参数类型          描述

               sub_rule_insta   是                String        子规则实例ID。
               nce_id

               start_timesta    否                Long          开始时间戳。
               mp

               end_timestam     否                Long          结束时间戳。
               p

               limit            否                Long          分页条数,取值范围[0,100]。

               offset           否                Long          分页偏移量,最小值0。

## 请求参数

**表 9-148 请求 Header 参数**
               参数               是否必选             参数类型          描述

               workspace        是                String        DataArts Studio工作空间ID，
                                                               获取方法请参见实例ID和工作空
                                                               间ID。

               X-Auth-Token     是                String        IAM Token，Token获取请参见
                                                               认证鉴权。

## 响应参数
              状态码：200

**表 9-149 响应 Body 参数**
               参数                   参数类型                  描述

               header               Array of strings      表头内容。

               rows                 Array<Array<Strin     表行内容。
                                    g>>

               count                Integer               数据总行数，用于分页。

              状态码：400

<!-- PDF page 2992 -->

**表 9-150 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DQC.0000表示请求处理成
                                                                    功。

                  error_msg                String                   错误信息。

              状态码：500

**表 9-151 响应 Body 参数**
                  参数                       参数类型                     描述

                  error_code               String                   错误码，如DQC.0000表示请求处理成
                                                                    功。

                  error_msg                String                   错误信息。

## 请求示例
              GET /v2/0833a5737480d53b2f25c010dc1a7b88/quality/report/sub-rule/results?
              data_connection_id=2d9dcb2076b34bbab1c675f070d6af9d&database_name=postgres&table_name=public.te
              st&sub_rule_instance_id=1047298617787944960

## 响应示例
              状态码：200
              Success
              {
                  "count" : 1,
                  "header" : [ "字段名称", "规则描述", "分数", "字段权重", "空值行数", "总行数", "空值率", "告警状态" ],
                  "rows" : [ [ "postgres.public.test.name", "数据表空值扫描", "0.0", "5", "0", "0", "1.0", "false" ] ]
              }

## 状态码
                  状态码            描述

                  200            Success

                  400            BadRequest

                  500            INTERNAL SERVER ERROR
