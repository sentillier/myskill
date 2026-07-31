---
service: "DataArts Studio"
kind: "api"
module: "data-development-v1"
section: "脚本开发API"
operation_id: "ListScripts"
method: "GET"
path: "/v1/{project_id}/scripts"
risk_level: "read"
deprecated: true
source_pages: [380, 381, 382, 383]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 5.1.4 查询脚本列表（待下线） - ListScripts

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 380 -->

说明

                  查询脚本列表v1接口后续已不再维护，推荐使用查询脚本列表v2接口。

## 功能介绍
              此接口用于查询脚本列表，每次查询返回的脚本数量上限是1000个。

## 调试
              您可以在API Explorer中调试该接口，支持自动认证鉴权。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              ●   URI格式
                  GET /v1/{project_id}/scripts

              ●   参数说明

**表 5-13 URI 参数说明**

                   参数名             是否      参数类型       说明
                                   必选

                   project_id      是       String     项目编号，获取方法请参见项目ID和账号
                                                      ID。

**表 5-14 Query 参数**

                   参数              是否       参数类型      描述
                                   必选

                   limit           否        Integer   分页返回结果，指定每页最大记录数，范
                                                      围[1,100]。
                                                      默认值：10。

<!-- PDF page 381 -->

参数               是否     参数类型         描述
                                     必选

                    offset           否      Integer      分页的起始页，默认值为0。取值范围大
                                                         于等于0。

                    scriptName       否      String       脚本名称。

## 请求参数

**表 5-15 请求 Header 参数**

               参数名           是否必选         参数类型           说明

               workspac      否            String         工作空间id。获取方法请参见实例ID和
               e                                         工作空间ID。
                                                         ● 如果不设置该参数，默认查询default
                                                           工作空间下的数据。
                                                         ● 如果需要查询其他工作空间的数据，
                                                           需要带上该消息头。
                                                             说明
                                                              ● 多个DataArts Studio实例需要指定工
                                                                作空间。
                                                              ● 当工作空间里面没有default工作空间
                                                                时，工作空间为必填参数，否则会报
                                                                错。

## 响应参数
               参数名               是否       参数类型          说明
                                 必选

               total             是        Integer       总的脚本个数。

               scripts           是        List<Script   脚本列表。
                                          >

**表 5-16 Script 参数说明**

               参数名               是否       参数类型          说明
                                 必选

               name              是        String        脚本名称，只能包含五种字符：英文字
                                                        母、数字、中文、中划线和点号，且长度
                                                        小于等于128个字符。脚本名称不能重复。

               id                是        String        脚本ID。

<!-- PDF page 382 -->

参数名             是否   参数类型     说明
                               必选

               type            是    String   脚本类型，包含：
                                             ● FlinkSQL
                                             ● DLISQL
                                             ● SparkSQL
                                             ● HiveSQL
                                             ● DWSSQL
                                             ● RDSSQL
                                             ● Shell
                                             ● PRESTO
                                             ● ClickHouseSQL
                                             ● HetuEngineSQL
                                             ● PYTHON
                                             ● ImpalaSQL
                                             ● SparkPython
                                             ● GBase SQL

               content         是    String   脚本内容。

               directory       否    String   脚本所在目录路径。
                                             通过DataArts Studio管理控制台 > 数据开
                                             发，左侧列表选择“数据开发 > 脚本开
                                             发”。在脚本的目录树上，可以查看到当
                                             前已经创建的目录，默认在根目录/。

               connectionNam   否    String   脚本关联的连接名称。当type参数值为
               e                             DLISQL、SparkSQL、HiveSQL、
                                             DWSSQL、Shell、PRESTO、
                                             ClickHouseSQL、ImpalaSQL、
                                             HetuEngineSQL、RDSSQL其中之一时，这
                                             个参数是必选的。默认值为空。

               database        否    String   执行SQL语句所关联的数据库，当type参数
                                             值为DLISQL、SparkSQL、HiveSQL、
                                             DWSSQL、PRESTO、ClickHouseSQL、
                                             ImpalaSQL、HetuEngineSQL、RDSSQL其
                                             中之一时，才支持此参数。
                                             ● type为DLISQL时，可以通过查看所有数
                                               据库接口获取数据库信息。
                                             ● type为其他类型的时候，需要通过JDBC
                                               方式连上集群，查询数据库信息。默认
                                               值为空。

               queueName       否    String   DLI资源队列名称，当type参数值为DLISQL
                                             时，才支持此参数。可以通过查询队列列
                                             表接口获取队列信息。默认值为空。

<!-- PDF page 383 -->

参数名                     是否         参数类型             说明
                                       必选

               configuration           否          map              用户定义适用于此作业的配置参数，当
                                                  <String,Ob       type参数值为DLISQL时，才支持此参数。
                                                  ject>            当前支持的配置项列表请参考 conf参数说
                                                                   明。默认值为空。

               description             否          String           描述，长度不能超过255个字符。

               version                 否          Integer          脚本版本。

## 请求示例
              查询脚本列表。
              GET /v1/b384b9e9ab9b4ee8994c8633aabc9505/scripts

## 响应示例
              ●    成功响应
                   HTTP状态码 200
                   {
                       "total": 1,
                       "scripts": [
                          {
                             "configuration": {},
                             "connectionName": "mrs_spark",
                             "content": "SELECT 1;",
                             "database": "aaa",
                             "description": "",
                             "directory": "/",
                             "id": "8abfd8a49035cf8a019035d37b550000",
                             "name": "mrs_spark_sql",
                             "type": "SparkSQL"
                          }
                       ]
                   }

              ●    失败响应
                   HTTP状态码 400
                   {
                       "error_code":"DLF.3051",
                       "error_msg":"The request parameter is invalid."
                   }
