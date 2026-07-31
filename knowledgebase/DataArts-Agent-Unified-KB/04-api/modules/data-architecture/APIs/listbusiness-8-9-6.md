---
service: "DataArts Studio"
kind: "api"
module: "data-architecture"
section: "主题管理接口"
operation_id: "ListBusiness"
method: "GET"
path: "/v2/{project_id}/design/subjects/business"
risk_level: "read"
deprecated: false
source_pages: [1353, 1354, 1355, 1356, 1357, 1358, 1359, 1360, 1361, 1362, 1363, 1364, 1365, 1366, 1367, 1368, 1369, 1370, 1371, 1372, 1373, 1374, 1375, 1376, 1377, 1378, 1379, 1380, 1381, 1382, 1383, 1384, 1385, 1386, 1387, 1388, 1389, 1390, 1391, 1392]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 8.9.6 获取主题树信息 - ListBusiness

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 1353 -->

## 功能介绍
              获取数据资产主题树信息l1，l2，l3。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/design/subjects/business

**表 8-526 路径参数**
               参数              是否必选             参数类型          描述

               project_id      是                String        项目ID，获取方法请参见项目ID
                                                              和账号ID。

**表 8-527 Query 参数**
               参数              是否必选             参数类型          描述

               limit           否                Integer       每页查询条数，即查询Y条数
                                                              据。默认值50，取值范围
                                                              [1,100]。

               offset          否                Integer       查询起始坐标，即跳过X条数
                                                              据，仅支持0或limit的整数倍，
                                                              不满足则向下取整，默认值0。

<!-- PDF page 1354 -->

## 请求参数

**表 8-528 请求 Header 参数**
               参数             是否必选         参数类型          描述

               X-Auth-Token   是            String        IAM Token，通过调用IAM服务
                                                         获取用户Token接口获取（响应
                                                         消息头中X-Subject-Token的
                                                         值）
                                                         使用Token认证时必选。

               workspace      是            String        工作空间ID，获取方法请参见实
                                                         例ID和工作空间ID。

               X-Project-Id   否            String        项目ID，获取方法请参见项目ID
                                                         和账号ID。
                                                         多project场景采用AK/SK认证的
                                                         接口请求，则该字段必选。

               Content-Type   否            String        默认值：application/
                                                         json;charset=UTF-8
                                                         可选，有Body体的情况下必
                                                         选，没有Body体则无需填写和
                                                         校验。

## 响应参数
              状态码：200

**表 8-529 响应 Body 参数**
               参数                 参数类型              描述

               data               Object            返回的数据信息。

              状态码：400

**表 8-530 响应 Body 参数**
               参数                 参数类型              描述

               error_code         String            错误码，如DS.6000，请求处理失败。

               error_msg          String            错误信息。

               data               Object            返回的数据信息。

              状态码：401

<!-- PDF page 1355 -->

**表 8-531 响应 Body 参数**

                  参数                      参数类型                       描述

                  error_code              String                     错误码，如DS.6000，请求处理失败。

                  error_msg               String                     错误信息。

                  data                    Object                     返回的数据信息。

              状态码：403

**表 8-532 响应 Body 参数**

                  参数                      参数类型                       描述

                  error_code              String                     错误码，如DS.6000，请求处理失败。

                  error_msg               String                     错误信息。

                  data                    Object                     返回的数据信息。

## 请求示例
              获取当前工作空间下，数据资产的主题数信息l1、l2、l3。
              GET https://{endpoint}/v2/{project_id}/design/subjects/business

## 响应示例
              状态码：200
              Success，返回data数据是所有l1、l2、l3实体。
              {
               "data" : {
                "value" : [ {
                 "id" : "1193142949320474624",
                 "name" : "test_import",
                 "qname" : "test_import@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                 "guid" : null,
                 "ordinal" : 1,
                 "row" : null,
                 "catalog" : {
                   "versionName" : null,
                   "versionTag" : null,
                   "versionId" : null,
                   "createBy" : "0833a573fe80d5401f6dc010a775569a",
                   "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2024-01-06T02:44:07.000Z",
                   "updateTime" : "2024-01-26T03:16:24.000Z",
                   "l3Id" : null,
                   "l2Id" : null,
                   "alias" : null,
                   "encoding" : null,
                   "prefix" : null,
                   "codeNum" : null,

<!-- PDF page 1356 -->

"id" : "1193142949320474624",
                   "nameCh" : "test_import",
                   "nameEn" : "test_import",
                   "qualifiedName" : "test_import@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "description" : null,
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "guid" : "36999ee2-80df-4cad-b5d5-10c50fbeb401",
                   "code" : null,
                   "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "selfDefinedFields" : [ ],
                   "dataOwner" : "",
                   "dataOwnerList" : "[\"test_user\"]",
                   "dataDepartment" : null,
                   "path" : "test_import",
                   "parentId" : null,
                   "level" : 1,
                   "ordinal" : 1,
                   "status" : "PUBLISHED",
                   "approvalInfo" : null,
                   "newBiz" : null,
                   "fromPublic" : false,
                   "swapOrderId" : null,
                   "levelStr" : "1",
                   "lastL2Id" : null
                 },
                 "attributes" : {
                   "alias" : null,
                   "approvalInfo" : null,
                   "code" : null,
                   "codeNum" : null,
                   "createBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2024-01-06T02:44:07.000Z",
                   "dataDepartment" : null,
                   "dataOwner" : "",
                   "dataOwnerList" : [ "test_user" ],
                   "description" : null,
                   "encoding" : null,
                   "fromPublic" : false,
                   "guid" : "36999ee2-80df-4cad-b5d5-10c50fbeb401",
                   "id" : "1193142949320474624",
                   "l1" : true,
                   "l2" : false,
                   "l2Id" : null,
                   "l3" : false,
                   "l3Id" : null,
                   "lastL2Id" : null,
                   "level" : 1,
                   "levelStr" : "1",
                   "name" : "test_import",
                   "nameCh" : "test_import",
                   "nameEn" : "test_import",
                   "nameEng" : "test_import",
                   "newBiz" : null,
                   "ordinal" : 1,
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "parentId" : null,
                   "path" : "test_import",
                   "prefix" : null,
                   "qualifiedName" : "test_import@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "selfDefinedFields" : [ ],
                   "status" : "PUBLISHED",
                   "swapOrderId" : null,
                   "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                   "updateTime" : "2024-01-26T03:16:24.000Z",
                   "versionId" : null,
                   "versionName" : null,

<!-- PDF page 1357 -->

"versionTag" : null
                 },
                 "childs" : [ {
                   "id" : "1193143478364811264",
                   "name" : "test_import_l2",
                   "qname" : "test_import.test_import_l2@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "guid" : null,
                   "ordinal" : 1,
                   "row" : null,
                   "catalog" : {
                     "versionName" : null,
                     "versionTag" : null,
                     "versionId" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2024-01-06T02:46:13.000Z",
                     "updateTime" : "2024-01-26T03:17:18.000Z",
                     "l3Id" : null,
                     "l2Id" : null,
                     "alias" : "",
                     "encoding" : null,
                     "prefix" : null,
                     "codeNum" : null,
                     "id" : "1193143478364811264",
                     "nameCh" : "test_import_l2",
                     "nameEn" : "test_import_l2",
                     "qualifiedName" : "test_import.test_import_l2@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "description" : "ada",
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "guid" : "d6d60e9c-a17c-4acc-b722-3aa4eb86a70b",
                     "code" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "dataOwner" : "",
                     "dataOwnerList" : "[\"test_user\"]",
                     "dataDepartment" : null,
                     "path" : "test_import/test_import_l2",
                     "parentId" : "1193142949320474624",
                     "level" : 2,
                     "ordinal" : 1,
                     "status" : "PUBLISHED",
                     "approvalInfo" : null,
                     "newBiz" : null,
                     "fromPublic" : false,
                     "swapOrderId" : null,
                     "levelStr" : "2",
                     "lastL2Id" : null
                   },
                   "attributes" : {
                     "alias" : "",
                     "approvalInfo" : null,
                     "code" : null,
                     "codeNum" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2024-01-06T02:46:13.000Z",
                     "dataDepartment" : null,
                     "dataOwner" : "",
                     "dataOwnerList" : [ "test_user" ],
                     "description" : "ada",
                     "encoding" : null,
                     "fromPublic" : false,
                     "guid" : "d6d60e9c-a17c-4acc-b722-3aa4eb86a70b",
                     "id" : "1193143478364811264",
                     "l1" : false,
                     "l2" : true,
                     "l2Id" : null,
                     "l3" : false,

<!-- PDF page 1358 -->

"l3Id" : null,
                      "lastL2Id" : null,
                      "level" : 2,
                      "levelStr" : "2",
                      "name" : "test_import_l2",
                      "nameCh" : "test_import_l2",
                      "nameEn" : "test_import_l2",
                      "nameEng" : "test_import_l2",
                      "newBiz" : null,
                      "ordinal" : 1,
                      "owner" : "0833a573fe80d5401f6dc010a775569a",
                      "parentId" : "1193142949320474624",
                      "path" : "test_import/test_import_l2",
                      "prefix" : null,
                      "qualifiedName" : "test_import.test_import_l2@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "selfDefinedFields" : [ ],
                      "status" : "PUBLISHED",
                      "swapOrderId" : null,
                      "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                      "updateTime" : "2024-01-26T03:17:18.000Z",
                      "versionId" : null,
                      "versionName" : null,
                      "versionTag" : null
                    },
                    "childs" : [ {
                      "id" : "1200428564969857024",
                      "name" : "test_import_l3",
                      "qname" :
              "test_import.test_import_l2.test_import_l3@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "guid" : null,
                      "ordinal" : 1,
                      "row" : null,
                      "catalog" : {
                        "versionName" : null,
                        "versionTag" : null,
                        "versionId" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2024-01-26T05:14:33.000Z",
                        "updateTime" : "2024-01-26T05:16:35.000Z",
                        "l3Id" : null,
                        "l2Id" : null,
                        "alias" : "",
                        "encoding" : null,
                        "prefix" : null,
                        "codeNum" : null,
                        "id" : "1200428564969857024",
                        "nameCh" : "test_import_l3",
                        "nameEn" : "test_import_l3",
                        "qualifiedName" :
              "test_import.test_import_l2.test_import_l3@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "description" : "",
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "guid" : "a7cfe748-ec64-4fe8-ae55-303e9782aa15",
                        "code" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "dataOwner" : "",
                        "dataOwnerList" : "[\"test_user\"]",
                        "dataDepartment" : null,
                        "path" : "test_import/test_import_l2/test_import_l3",
                        "parentId" : "1193143478364811264",
                        "level" : 3,
                        "ordinal" : 1,

<!-- PDF page 1359 -->

"status" : "PUBLISHED",
                       "approvalInfo" : null,
                       "newBiz" : null,
                       "fromPublic" : false,
                       "swapOrderId" : null,
                       "levelStr" : "3",
                       "lastL2Id" : null
                     },
                     "attributes" : {
                       "alias" : "",
                       "approvalInfo" : null,
                       "code" : null,
                       "codeNum" : null,
                       "createBy" : "0833a573fe80d5401f6dc010a775569a",
                       "createTime" : "2024-01-26T05:14:33.000Z",
                       "dataDepartment" : null,
                       "dataOwner" : "",
                       "dataOwnerList" : [ "test_user" ],
                       "description" : "",
                       "encoding" : null,
                       "fromPublic" : false,
                       "guid" : "a7cfe748-ec64-4fe8-ae55-303e9782aa15",
                       "id" : "1200428564969857024",
                       "l1" : false,
                       "l2" : true,
                       "l2Id" : null,
                       "l3" : false,
                       "l3Id" : null,
                       "lastL2Id" : null,
                       "level" : 3,
                       "levelStr" : "3",
                       "name" : "test_import_l3",
                       "nameCh" : "test_import_l3",
                       "nameEn" : "test_import_l3",
                       "nameEng" : "test_import_l3",
                       "newBiz" : null,
                       "ordinal" : 1,
                       "owner" : "0833a573fe80d5401f6dc010a775569a",
                       "parentId" : "1193143478364811264",
                       "path" : "test_import/test_import_l2/test_import_l3",
                       "prefix" : null,
                       "qualifiedName" :
              "test_import.test_import_l2.test_import_l3@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "selfDefinedFields" : [ ],
                       "status" : "PUBLISHED",
                       "swapOrderId" : null,
                       "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                       "updateTime" : "2024-01-26T05:16:35.000Z",
                       "versionId" : null,
                       "versionName" : null,
                       "versionTag" : null
                     },
                     "childs" : [ {
                       "id" : "1226991880613593088",
                       "name" : "test_import_l4",
                       "qname" :
              "test_import.test_import_l2.test_import_l3.test_import_l4@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "guid" : null,
                       "ordinal" : 1,
                       "row" : null,
                       "catalog" : {
                         "versionName" : null,
                         "versionTag" : null,
                         "versionId" : null,
                         "createBy" : "0833a573fe80d5401f6dc010a775569a",

<!-- PDF page 1360 -->

"updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2024-04-08T12:27:41.000Z",
                        "updateTime" : "2024-04-08T12:27:50.000Z",
                        "l3Id" : null,
                        "l2Id" : null,
                        "alias" : "",
                        "encoding" : null,
                        "prefix" : null,
                        "codeNum" : null,
                        "id" : "1226991880613593088",
                        "nameCh" : "test_import_l4",
                        "nameEn" : "test_import_l4",
                        "qualifiedName" :
              "test_import.test_import_l2.test_import_l3.test_import_l4@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "description" : "",
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "guid" : "8b61b0e7-798e-4227-bf5f-d3301048a04d",
                        "code" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "dataOwner" : "",
                        "dataOwnerList" : "[\"chengzhihuadashuaib\"]",
                        "dataDepartment" : null,
                        "path" : "test_import/test_import_l2/test_import_l3/test_import_l4",
                        "parentId" : "1200428564969857024",
                        "level" : 4,
                        "ordinal" : 1,
                        "status" : "PUBLISHED",
                        "approvalInfo" : null,
                        "newBiz" : null,
                        "fromPublic" : false,
                        "swapOrderId" : null,
                        "levelStr" : "4",
                        "lastL2Id" : null
                      },
                      "attributes" : {
                        "alias" : "",
                        "approvalInfo" : null,
                        "code" : null,
                        "codeNum" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2024-04-08T12:27:41.000Z",
                        "dataDepartment" : null,
                        "dataOwner" : "",
                        "dataOwnerList" : [ "chengzhihuadashuaib" ],
                        "description" : "",
                        "encoding" : null,
                        "fromPublic" : false,
                        "guid" : "8b61b0e7-798e-4227-bf5f-d3301048a04d",
                        "id" : "1226991880613593088",
                        "l1" : false,
                        "l2" : true,
                        "l2Id" : null,
                        "l3" : false,
                        "l3Id" : null,
                        "lastL2Id" : null,
                        "level" : 4,
                        "levelStr" : "4",
                        "name" : "test_import_l4",
                        "nameCh" : "test_import_l4",
                        "nameEn" : "test_import_l4",
                        "nameEng" : "test_import_l4",
                        "newBiz" : null,
                        "ordinal" : 1,
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "parentId" : "1200428564969857024",
                        "path" : "test_import/test_import_l2/test_import_l3/test_import_l4",

<!-- PDF page 1361 -->

"prefix" : null,
                           "qualifiedName" :
              "test_import.test_import_l2.test_import_l3.test_import_l4@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                           "selfDefinedFields" : [ ],
                           "status" : "PUBLISHED",
                           "swapOrderId" : null,
                           "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                           "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                           "updateTime" : "2024-04-08T12:27:50.000Z",
                           "versionId" : null,
                           "versionName" : null,
                           "versionTag" : null
                         },
                         "childs" : [ ],
                         "count" : 0,
                         "status" : "PUBLISHED"
                       } ],
                       "count" : 1,
                       "status" : "PUBLISHED"
                     } ],
                     "count" : 1,
                     "status" : "PUBLISHED"
                   } ],
                   "count" : 1,
                   "status" : "PUBLISHED"
                 }, {
                   "id" : "1169309252771299328",
                   "name" : "城市交通",
                   "qname" : "city_traffic@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "guid" : null,
                   "ordinal" : 2,
                   "row" : null,
                   "catalog" : {
                     "versionName" : null,
                     "versionTag" : null,
                     "versionId" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:17:31.000Z",
                     "updateTime" : "2023-11-01T08:17:42.000Z",
                     "l3Id" : null,
                     "l2Id" : null,
                     "alias" : "",
                     "encoding" : null,
                     "prefix" : null,
                     "codeNum" : null,
                     "id" : "1169309252771299328",
                     "nameCh" : "城市交通",
                     "nameEn" : "city_traffic",
                     "qualifiedName" : "city_traffic@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "description" : "",
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "guid" : "66d3fab6-8870-46ea-a8e3-8427c68b6f27",
                     "code" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "dataOwner" : "",
                     "dataOwnerList" : "[\"test_user\"]",
                     "dataDepartment" : null,
                     "path" : "城市交通",
                     "parentId" : null,
                     "level" : 1,
                     "ordinal" : 2,
                     "status" : "PUBLISHED",
                     "approvalInfo" : null,

<!-- PDF page 1362 -->

"newBiz" : null,
                   "fromPublic" : false,
                   "swapOrderId" : null,
                   "levelStr" : "1",
                   "lastL2Id" : null
                 },
                 "attributes" : {
                   "alias" : "",
                   "approvalInfo" : null,
                   "code" : null,
                   "codeNum" : null,
                   "createBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2023-11-01T08:17:31.000Z",
                   "dataDepartment" : null,
                   "dataOwner" : "",
                   "dataOwnerList" : [ "test_user" ],
                   "description" : "",
                   "encoding" : null,
                   "fromPublic" : false,
                   "guid" : "66d3fab6-8870-46ea-a8e3-8427c68b6f27",
                   "id" : "1169309252771299328",
                   "l1" : true,
                   "l2" : false,
                   "l2Id" : null,
                   "l3" : false,
                   "l3Id" : null,
                   "lastL2Id" : null,
                   "level" : 1,
                   "levelStr" : "1",
                   "name" : "城市交通",
                   "nameCh" : "城市交通",
                   "nameEn" : "city_traffic",
                   "nameEng" : "city_traffic",
                   "newBiz" : null,
                   "ordinal" : 2,
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "parentId" : null,
                   "path" : "城市交通",
                   "prefix" : null,
                   "qualifiedName" : "city_traffic@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "selfDefinedFields" : [ ],
                   "status" : "PUBLISHED",
                   "swapOrderId" : null,
                   "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                   "updateTime" : "2023-11-01T08:17:42.000Z",
                   "versionId" : null,
                   "versionName" : null,
                   "versionTag" : null
                 },
                 "childs" : [ {
                   "id" : "1169309374670356480",
                   "name" : "行程记录",
                   "qname" : "city_traffic.stroke_reminder@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "guid" : null,
                   "ordinal" : 1,
                   "row" : null,
                   "catalog" : {
                     "versionName" : null,
                     "versionTag" : null,
                     "versionId" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:18:00.000Z",
                     "updateTime" : "2023-11-01T08:18:56.000Z",
                     "l3Id" : null,
                     "l2Id" : null,

<!-- PDF page 1363 -->

"alias" : "",
                     "encoding" : null,
                     "prefix" : null,
                     "codeNum" : null,
                     "id" : "1169309374670356480",
                     "nameCh" : "行程记录",
                     "nameEn" : "stroke_reminder",
                     "qualifiedName" : "city_traffic.stroke_reminder@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "description" : "",
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "guid" : "38b518d3-fe05-4a6a-a60a-db5cd8b3c5fa",
                     "code" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "dataOwner" : "",
                     "dataOwnerList" : "[\"test_user\"]",
                     "dataDepartment" : null,
                     "path" : "城市交通/行程记录",
                     "parentId" : "1169309252771299328",
                     "level" : 2,
                     "ordinal" : 1,
                     "status" : "PUBLISHED",
                     "approvalInfo" : null,
                     "newBiz" : null,
                     "fromPublic" : false,
                     "swapOrderId" : null,
                     "levelStr" : "2",
                     "lastL2Id" : null
                   },
                   "attributes" : {
                     "alias" : "",
                     "approvalInfo" : null,
                     "code" : null,
                     "codeNum" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:18:00.000Z",
                     "dataDepartment" : null,
                     "dataOwner" : "",
                     "dataOwnerList" : [ "test_user" ],
                     "description" : "",
                     "encoding" : null,
                     "fromPublic" : false,
                     "guid" : "38b518d3-fe05-4a6a-a60a-db5cd8b3c5fa",
                     "id" : "1169309374670356480",
                     "l1" : false,
                     "l2" : true,
                     "l2Id" : null,
                     "l3" : false,
                     "l3Id" : null,
                     "lastL2Id" : null,
                     "level" : 2,
                     "levelStr" : "2",
                     "name" : "行程记录",
                     "nameCh" : "行程记录",
                     "nameEn" : "stroke_reminder",
                     "nameEng" : "stroke_reminder",
                     "newBiz" : null,
                     "ordinal" : 1,
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "parentId" : "1169309252771299328",
                     "path" : "城市交通/行程记录",
                     "prefix" : null,
                     "qualifiedName" : "city_traffic.stroke_reminder@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "status" : "PUBLISHED",
                     "swapOrderId" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",

<!-- PDF page 1364 -->

"updateBy" : "0833a573fe80d5401f6dc010a775569a",
                      "updateTime" : "2023-11-01T08:18:56.000Z",
                      "versionId" : null,
                      "versionName" : null,
                      "versionTag" : null
                    },
                    "childs" : [ {
                      "id" : "1169309823469330432",
                      "name" : "原始记录",
                      "qname" : "city_traffic.stroke_reminder.origin_stroke@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "guid" : null,
                      "ordinal" : 1,
                      "row" : null,
                      "catalog" : {
                        "versionName" : null,
                        "versionTag" : null,
                        "versionId" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:19:47.000Z",
                        "updateTime" : "2023-11-01T08:23:18.000Z",
                        "l3Id" : null,
                        "l2Id" : null,
                        "alias" : "",
                        "encoding" : null,
                        "prefix" : null,
                        "codeNum" : null,
                        "id" : "1169309823469330432",
                        "nameCh" : "原始记录",
                        "nameEn" : "origin_stroke",
                        "qualifiedName" :
              "city_traffic.stroke_reminder.origin_stroke@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "description" : "无",
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "guid" : "3896ba50-2fd5-4cbc-b428-e58bc4a100f8",
                        "code" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "dataOwner" : "test_user",
                        "dataOwnerList" : "[\"test_user\"]",
                        "dataDepartment" : null,
                        "path" : "城市交通/行程记录/原始记录",
                        "parentId" : "1169309374670356480",
                        "level" : 3,
                        "ordinal" : 1,
                        "status" : "PUBLISHED",
                        "approvalInfo" : null,
                        "newBiz" : null,
                        "fromPublic" : false,
                        "swapOrderId" : null,
                        "levelStr" : "3",
                        "lastL2Id" : null
                      },
                      "attributes" : {
                        "alias" : "",
                        "approvalInfo" : null,
                        "code" : null,
                        "codeNum" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:19:47.000Z",
                        "dataDepartment" : null,
                        "dataOwner" : "test_user",
                        "dataOwnerList" : [ "test_user" ],
                        "description" : "无",
                        "encoding" : null,
                        "fromPublic" : false,

<!-- PDF page 1365 -->

"guid" : "3896ba50-2fd5-4cbc-b428-e58bc4a100f8",
                        "id" : "1169309823469330432",
                        "l1" : false,
                        "l2" : true,
                        "l2Id" : null,
                        "l3" : false,
                        "l3Id" : null,
                        "lastL2Id" : null,
                        "level" : 3,
                        "levelStr" : "3",
                        "name" : "原始记录",
                        "nameCh" : "原始记录",
                        "nameEn" : "origin_stroke",
                        "nameEng" : "origin_stroke",
                        "newBiz" : null,
                        "ordinal" : 1,
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "parentId" : "1169309374670356480",
                        "path" : "城市交通/行程记录/原始记录",
                        "prefix" : null,
                        "qualifiedName" :
              "city_traffic.stroke_reminder.origin_stroke@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "status" : "PUBLISHED",
                        "swapOrderId" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateTime" : "2023-11-01T08:23:18.000Z",
                        "versionId" : null,
                        "versionName" : null,
                        "versionTag" : null
                      },
                      "childs" : [ ],
                      "count" : 0,
                      "status" : "PUBLISHED"
                    }, {
                      "id" : "1169309948774162432",
                      "name" : "标准记录",
                      "qname" : "city_traffic.stroke_reminder.stand_stroke@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "guid" : null,
                      "ordinal" : 2,
                      "row" : null,
                      "catalog" : {
                        "versionName" : null,
                        "versionTag" : null,
                        "versionId" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:20:17.000Z",
                        "updateTime" : "2023-11-01T08:23:19.000Z",
                        "l3Id" : null,
                        "l2Id" : null,
                        "alias" : "",
                        "encoding" : null,
                        "prefix" : null,
                        "codeNum" : null,
                        "id" : "1169309948774162432",
                        "nameCh" : "标准记录",
                        "nameEn" : "stand_stroke",
                        "qualifiedName" :
              "city_traffic.stroke_reminder.stand_stroke@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "description" : "无",
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "guid" : "e674325a-d590-44f5-9723-66b19ba751fd",
                        "code" : null,

<!-- PDF page 1366 -->

"tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "dataOwner" : "test_user",
                        "dataOwnerList" : "[\"test_user\"]",
                        "dataDepartment" : null,
                        "path" : "城市交通/行程记录/标准记录",
                        "parentId" : "1169309374670356480",
                        "level" : 3,
                        "ordinal" : 2,
                        "status" : "PUBLISHED",
                        "approvalInfo" : null,
                        "newBiz" : null,
                        "fromPublic" : false,
                        "swapOrderId" : null,
                        "levelStr" : "3",
                        "lastL2Id" : null
                      },
                      "attributes" : {
                        "alias" : "",
                        "approvalInfo" : null,
                        "code" : null,
                        "codeNum" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:20:17.000Z",
                        "dataDepartment" : null,
                        "dataOwner" : "test_user",
                        "dataOwnerList" : [ "test_user" ],
                        "description" : "无",
                        "encoding" : null,
                        "fromPublic" : false,
                        "guid" : "e674325a-d590-44f5-9723-66b19ba751fd",
                        "id" : "1169309948774162432",
                        "l1" : false,
                        "l2" : true,
                        "l2Id" : null,
                        "l3" : false,
                        "l3Id" : null,
                        "lastL2Id" : null,
                        "level" : 3,
                        "levelStr" : "3",
                        "name" : "标准记录",
                        "nameCh" : "标准记录",
                        "nameEn" : "stand_stroke",
                        "nameEng" : "stand_stroke",
                        "newBiz" : null,
                        "ordinal" : 2,
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "parentId" : "1169309374670356480",
                        "path" : "城市交通/行程记录/标准记录",
                        "prefix" : null,
                        "qualifiedName" :
              "city_traffic.stroke_reminder.stand_stroke@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "status" : "PUBLISHED",
                        "swapOrderId" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateTime" : "2023-11-01T08:23:19.000Z",
                        "versionId" : null,
                        "versionName" : null,
                        "versionTag" : null
                      },
                      "childs" : [ ],
                      "count" : 0,
                      "status" : "PUBLISHED"
                    }, {

<!-- PDF page 1367 -->

"id" : "1169310587398889472",
                      "name" : "行程事实",
                      "qname" : "city_traffic.stroke_reminder.stroke_fact@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "guid" : null,
                      "ordinal" : 3,
                      "row" : null,
                      "catalog" : {
                        "versionName" : null,
                        "versionTag" : null,
                        "versionId" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:22:49.000Z",
                        "updateTime" : "2023-11-01T08:23:20.000Z",
                        "l3Id" : null,
                        "l2Id" : null,
                        "alias" : "",
                        "encoding" : null,
                        "prefix" : null,
                        "codeNum" : null,
                        "id" : "1169310587398889472",
                        "nameCh" : "行程事实",
                        "nameEn" : "stroke_fact",
                        "qualifiedName" :
              "city_traffic.stroke_reminder.stroke_fact@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "description" : "无",
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "guid" : "4a396cfa-7b92-417a-af51-a8c33aa230a4",
                        "code" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "dataOwner" : "test_user",
                        "dataOwnerList" : "[\"test_user\"]",
                        "dataDepartment" : null,
                        "path" : "城市交通/行程记录/行程事实",
                        "parentId" : "1169309374670356480",
                        "level" : 3,
                        "ordinal" : 3,
                        "status" : "PUBLISHED",
                        "approvalInfo" : null,
                        "newBiz" : null,
                        "fromPublic" : false,
                        "swapOrderId" : null,
                        "levelStr" : "3",
                        "lastL2Id" : null
                      },
                      "attributes" : {
                        "alias" : "",
                        "approvalInfo" : null,
                        "code" : null,
                        "codeNum" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:22:49.000Z",
                        "dataDepartment" : null,
                        "dataOwner" : "test_user",
                        "dataOwnerList" : [ "test_user" ],
                        "description" : "无",
                        "encoding" : null,
                        "fromPublic" : false,
                        "guid" : "4a396cfa-7b92-417a-af51-a8c33aa230a4",
                        "id" : "1169310587398889472",
                        "l1" : false,
                        "l2" : true,
                        "l2Id" : null,
                        "l3" : false,
                        "l3Id" : null,

<!-- PDF page 1368 -->

"lastL2Id" : null,
                        "level" : 3,
                        "levelStr" : "3",
                        "name" : "行程事实",
                        "nameCh" : "行程事实",
                        "nameEn" : "stroke_fact",
                        "nameEng" : "stroke_fact",
                        "newBiz" : null,
                        "ordinal" : 3,
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "parentId" : "1169309374670356480",
                        "path" : "城市交通/行程记录/行程事实",
                        "prefix" : null,
                        "qualifiedName" :
              "city_traffic.stroke_reminder.stroke_fact@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "status" : "PUBLISHED",
                        "swapOrderId" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateTime" : "2023-11-01T08:23:20.000Z",
                        "versionId" : null,
                        "versionName" : null,
                        "versionTag" : null
                      },
                      "childs" : [ ],
                      "count" : 0,
                      "status" : "PUBLISHED"
                    }, {
                      "id" : "1169310688582279168",
                      "name" : "记录统计",
                      "qname" :
              "city_traffic.stroke_reminder.stroke_statistic@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "guid" : null,
                      "ordinal" : 4,
                      "row" : null,
                      "catalog" : {
                        "versionName" : null,
                        "versionTag" : null,
                        "versionId" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:23:13.000Z",
                        "updateTime" : "2023-11-01T08:23:20.000Z",
                        "l3Id" : null,
                        "l2Id" : null,
                        "alias" : "",
                        "encoding" : null,
                        "prefix" : null,
                        "codeNum" : null,
                        "id" : "1169310688582279168",
                        "nameCh" : "记录统计",
                        "nameEn" : "stroke_statistic",
                        "qualifiedName" :
              "city_traffic.stroke_reminder.stroke_statistic@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "description" : "无",
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "guid" : "ab1bb932-21f7-4d7c-bd83-8950ef4a9adf",
                        "code" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "dataOwner" : "test_user",
                        "dataOwnerList" : "[\"test_user\"]",
                        "dataDepartment" : null,

<!-- PDF page 1369 -->

"path" : "城市交通/行程记录/记录统计",
                         "parentId" : "1169309374670356480",
                         "level" : 3,
                         "ordinal" : 4,
                         "status" : "PUBLISHED",
                         "approvalInfo" : null,
                         "newBiz" : null,
                         "fromPublic" : false,
                         "swapOrderId" : null,
                         "levelStr" : "3",
                         "lastL2Id" : null
                       },
                       "attributes" : {
                         "alias" : "",
                         "approvalInfo" : null,
                         "code" : null,
                         "codeNum" : null,
                         "createBy" : "0833a573fe80d5401f6dc010a775569a",
                         "createTime" : "2023-11-01T08:23:13.000Z",
                         "dataDepartment" : null,
                         "dataOwner" : "test_user",
                         "dataOwnerList" : [ "test_user" ],
                         "description" : "无",
                         "encoding" : null,
                         "fromPublic" : false,
                         "guid" : "ab1bb932-21f7-4d7c-bd83-8950ef4a9adf",
                         "id" : "1169310688582279168",
                         "l1" : false,
                         "l2" : true,
                         "l2Id" : null,
                         "l3" : false,
                         "l3Id" : null,
                         "lastL2Id" : null,
                         "level" : 3,
                         "levelStr" : "3",
                         "name" : "记录统计",
                         "nameCh" : "记录统计",
                         "nameEn" : "stroke_statistic",
                         "nameEng" : "stroke_statistic",
                         "newBiz" : null,
                         "ordinal" : 4,
                         "owner" : "0833a573fe80d5401f6dc010a775569a",
                         "parentId" : "1169309374670356480",
                         "path" : "城市交通/行程记录/记录统计",
                         "prefix" : null,
                         "qualifiedName" :
              "city_traffic.stroke_reminder.stroke_statistic@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                         "selfDefinedFields" : [ ],
                         "status" : "PUBLISHED",
                         "swapOrderId" : null,
                         "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                         "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                         "updateTime" : "2023-11-01T08:23:20.000Z",
                         "versionId" : null,
                         "versionName" : null,
                         "versionTag" : null
                       },
                       "childs" : [ ],
                       "count" : 0,
                       "status" : "PUBLISHED"
                     } ],
                     "count" : 4,
                     "status" : "PUBLISHED"
                   }, {
                     "id" : "1169309441888272384",
                     "name" : "集团",
                     "qname" : "city_traffic.people@Business.0833a5737480d53b2f25c010dc1a7b88-

<!-- PDF page 1370 -->

workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "guid" : null,
                   "ordinal" : 2,
                   "row" : null,
                   "catalog" : {
                     "versionName" : null,
                     "versionTag" : null,
                     "versionId" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:18:16.000Z",
                     "updateTime" : "2023-11-01T08:18:57.000Z",
                     "l3Id" : null,
                     "l2Id" : null,
                     "alias" : "",
                     "encoding" : null,
                     "prefix" : null,
                     "codeNum" : null,
                     "id" : "1169309441888272384",
                     "nameCh" : "集团",
                     "nameEn" : "people",
                     "qualifiedName" : "city_traffic.people@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "description" : "",
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "guid" : "55c88532-26f5-4cc7-bf3c-27d037725e6e",
                     "code" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "dataOwner" : "",
                     "dataOwnerList" : "[\"test_user\"]",
                     "dataDepartment" : null,
                     "path" : "城市交通/集团",
                     "parentId" : "1169309252771299328",
                     "level" : 2,
                     "ordinal" : 2,
                     "status" : "PUBLISHED",
                     "approvalInfo" : null,
                     "newBiz" : null,
                     "fromPublic" : false,
                     "swapOrderId" : null,
                     "levelStr" : "2",
                     "lastL2Id" : null
                   },
                   "attributes" : {
                     "alias" : "",
                     "approvalInfo" : null,
                     "code" : null,
                     "codeNum" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:18:16.000Z",
                     "dataDepartment" : null,
                     "dataOwner" : "",
                     "dataOwnerList" : [ "test_user" ],
                     "description" : "",
                     "encoding" : null,
                     "fromPublic" : false,
                     "guid" : "55c88532-26f5-4cc7-bf3c-27d037725e6e",
                     "id" : "1169309441888272384",
                     "l1" : false,
                     "l2" : true,
                     "l2Id" : null,
                     "l3" : false,
                     "l3Id" : null,
                     "lastL2Id" : null,
                     "level" : 2,
                     "levelStr" : "2",
                     "name" : "集团",
                     "nameCh" : "集团",

<!-- PDF page 1371 -->

"nameEn" : "people",
                     "nameEng" : "people",
                     "newBiz" : null,
                     "ordinal" : 2,
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "parentId" : "1169309252771299328",
                     "path" : "城市交通/集团",
                     "prefix" : null,
                     "qualifiedName" : "city_traffic.people@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "status" : "PUBLISHED",
                     "swapOrderId" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateTime" : "2023-11-01T08:18:57.000Z",
                     "versionId" : null,
                     "versionName" : null,
                     "versionTag" : null
                   },
                   "childs" : [ {
                     "id" : "1169310842425155584",
                     "name" : "供应商",
                     "qname" : "city_traffic.people.vendor@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "guid" : null,
                     "ordinal" : 1,
                     "row" : null,
                     "catalog" : {
                       "versionName" : null,
                       "versionTag" : null,
                       "versionId" : null,
                       "createBy" : "0833a573fe80d5401f6dc010a775569a",
                       "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                       "createTime" : "2023-11-01T08:23:50.000Z",
                       "updateTime" : "2023-11-01T08:25:01.000Z",
                       "l3Id" : null,
                       "l2Id" : null,
                       "alias" : "",
                       "encoding" : null,
                       "prefix" : null,
                       "codeNum" : null,
                       "id" : "1169310842425155584",
                       "nameCh" : "供应商",
                       "nameEn" : "vendor",
                       "qualifiedName" : "city_traffic.people.vendor@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "description" : "无",
                       "owner" : "0833a573fe80d5401f6dc010a775569a",
                       "guid" : "0dfb1ec3-6df6-475c-806f-36e5872346e2",
                       "code" : null,
                       "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "selfDefinedFields" : [ ],
                       "dataOwner" : "test_user",
                       "dataOwnerList" : "[\"test_user\"]",
                       "dataDepartment" : null,
                       "path" : "城市交通/集团/供应商",
                       "parentId" : "1169309441888272384",
                       "level" : 3,
                       "ordinal" : 1,
                       "status" : "PUBLISHED",
                       "approvalInfo" : null,
                       "newBiz" : null,
                       "fromPublic" : false,
                       "swapOrderId" : null,
                       "levelStr" : "3",
                       "lastL2Id" : null
                     },

<!-- PDF page 1372 -->

"attributes" : {
                       "alias" : "",
                       "approvalInfo" : null,
                       "code" : null,
                       "codeNum" : null,
                       "createBy" : "0833a573fe80d5401f6dc010a775569a",
                       "createTime" : "2023-11-01T08:23:50.000Z",
                       "dataDepartment" : null,
                       "dataOwner" : "test_user",
                       "dataOwnerList" : [ "test_user" ],
                       "description" : "无",
                       "encoding" : null,
                       "fromPublic" : false,
                       "guid" : "0dfb1ec3-6df6-475c-806f-36e5872346e2",
                       "id" : "1169310842425155584",
                       "l1" : false,
                       "l2" : true,
                       "l2Id" : null,
                       "l3" : false,
                       "l3Id" : null,
                       "lastL2Id" : null,
                       "level" : 3,
                       "levelStr" : "3",
                       "name" : "供应商",
                       "nameCh" : "供应商",
                       "nameEn" : "vendor",
                       "nameEng" : "vendor",
                       "newBiz" : null,
                       "ordinal" : 1,
                       "owner" : "0833a573fe80d5401f6dc010a775569a",
                       "parentId" : "1169309441888272384",
                       "path" : "城市交通/集团/供应商",
                       "prefix" : null,
                       "qualifiedName" : "city_traffic.people.vendor@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "selfDefinedFields" : [ ],
                       "status" : "PUBLISHED",
                       "swapOrderId" : null,
                       "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                       "updateTime" : "2023-11-01T08:25:01.000Z",
                       "versionId" : null,
                       "versionName" : null,
                       "versionTag" : null
                     },
                     "childs" : [ ],
                     "count" : 0,
                     "status" : "PUBLISHED"
                   } ],
                   "count" : 1,
                   "status" : "PUBLISHED"
                 }, {
                   "id" : "1169309513090834432",
                   "name" : "时空",
                   "qname" : "city_traffic.time_location@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "guid" : null,
                   "ordinal" : 3,
                   "row" : null,
                   "catalog" : {
                     "versionName" : null,
                     "versionTag" : null,
                     "versionId" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:18:33.000Z",
                     "updateTime" : "2023-11-01T08:18:57.000Z",
                     "l3Id" : null,

<!-- PDF page 1373 -->

"l2Id" : null,
                     "alias" : "",
                     "encoding" : null,
                     "prefix" : null,
                     "codeNum" : null,
                     "id" : "1169309513090834432",
                     "nameCh" : "时空",
                     "nameEn" : "time_location",
                     "qualifiedName" : "city_traffic.time_location@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "description" : "",
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "guid" : "5025be1c-b217-4d4e-8927-78f2acd1700f",
                     "code" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "dataOwner" : "",
                     "dataOwnerList" : "[\"test_user\"]",
                     "dataDepartment" : null,
                     "path" : "城市交通/时空",
                     "parentId" : "1169309252771299328",
                     "level" : 2,
                     "ordinal" : 3,
                     "status" : "PUBLISHED",
                     "approvalInfo" : null,
                     "newBiz" : null,
                     "fromPublic" : false,
                     "swapOrderId" : null,
                     "levelStr" : "2",
                     "lastL2Id" : null
                   },
                   "attributes" : {
                     "alias" : "",
                     "approvalInfo" : null,
                     "code" : null,
                     "codeNum" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:18:33.000Z",
                     "dataDepartment" : null,
                     "dataOwner" : "",
                     "dataOwnerList" : [ "test_user" ],
                     "description" : "",
                     "encoding" : null,
                     "fromPublic" : false,
                     "guid" : "5025be1c-b217-4d4e-8927-78f2acd1700f",
                     "id" : "1169309513090834432",
                     "l1" : false,
                     "l2" : true,
                     "l2Id" : null,
                     "l3" : false,
                     "l3Id" : null,
                     "lastL2Id" : null,
                     "level" : 2,
                     "levelStr" : "2",
                     "name" : "时空",
                     "nameCh" : "时空",
                     "nameEn" : "time_location",
                     "nameEng" : "time_location",
                     "newBiz" : null,
                     "ordinal" : 3,
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "parentId" : "1169309252771299328",
                     "path" : "城市交通/时空",
                     "prefix" : null,
                     "qualifiedName" : "city_traffic.time_location@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "status" : "PUBLISHED",
                     "swapOrderId" : null,

<!-- PDF page 1374 -->

"tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateTime" : "2023-11-01T08:18:57.000Z",
                     "versionId" : null,
                     "versionName" : null,
                     "versionTag" : null
                   },
                   "childs" : [ {
                     "id" : "1169310937660964864",
                     "name" : "时间",
                     "qname" : "city_traffic.time_location.date@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "guid" : null,
                     "ordinal" : 1,
                     "row" : null,
                     "catalog" : {
                       "versionName" : null,
                       "versionTag" : null,
                       "versionId" : null,
                       "createBy" : "0833a573fe80d5401f6dc010a775569a",
                       "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                       "createTime" : "2023-11-01T08:24:12.000Z",
                       "updateTime" : "2023-11-01T08:25:12.000Z",
                       "l3Id" : null,
                       "l2Id" : null,
                       "alias" : "",
                       "encoding" : null,
                       "prefix" : null,
                       "codeNum" : null,
                       "id" : "1169310937660964864",
                       "nameCh" : "时间",
                       "nameEn" : "date",
                       "qualifiedName" : "city_traffic.time_location.date@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "description" : "无",
                       "owner" : "0833a573fe80d5401f6dc010a775569a",
                       "guid" : "b3a35c3a-87c6-4316-ac84-76fa848f5ce6",
                       "code" : null,
                       "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "selfDefinedFields" : [ ],
                       "dataOwner" : "test_user",
                       "dataOwnerList" : "[\"test_user\"]",
                       "dataDepartment" : null,
                       "path" : "城市交通/时空/时间",
                       "parentId" : "1169309513090834432",
                       "level" : 3,
                       "ordinal" : 1,
                       "status" : "PUBLISHED",
                       "approvalInfo" : null,
                       "newBiz" : null,
                       "fromPublic" : false,
                       "swapOrderId" : null,
                       "levelStr" : "3",
                       "lastL2Id" : null
                     },
                     "attributes" : {
                       "alias" : "",
                       "approvalInfo" : null,
                       "code" : null,
                       "codeNum" : null,
                       "createBy" : "0833a573fe80d5401f6dc010a775569a",
                       "createTime" : "2023-11-01T08:24:12.000Z",
                       "dataDepartment" : null,
                       "dataOwner" : "test_user",
                       "dataOwnerList" : [ "test_user" ],
                       "description" : "无",
                       "encoding" : null,
                       "fromPublic" : false,

<!-- PDF page 1375 -->

"guid" : "b3a35c3a-87c6-4316-ac84-76fa848f5ce6",
                       "id" : "1169310937660964864",
                       "l1" : false,
                       "l2" : true,
                       "l2Id" : null,
                       "l3" : false,
                       "l3Id" : null,
                       "lastL2Id" : null,
                       "level" : 3,
                       "levelStr" : "3",
                       "name" : "时间",
                       "nameCh" : "时间",
                       "nameEn" : "date",
                       "nameEng" : "date",
                       "newBiz" : null,
                       "ordinal" : 1,
                       "owner" : "0833a573fe80d5401f6dc010a775569a",
                       "parentId" : "1169309513090834432",
                       "path" : "城市交通/时空/时间",
                       "prefix" : null,
                       "qualifiedName" : "city_traffic.time_location.date@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "selfDefinedFields" : [ ],
                       "status" : "PUBLISHED",
                       "swapOrderId" : null,
                       "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                       "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                       "updateTime" : "2023-11-01T08:25:12.000Z",
                       "versionId" : null,
                       "versionName" : null,
                       "versionTag" : null
                     },
                     "childs" : [ ],
                     "count" : 0,
                     "status" : "PUBLISHED"
                   } ],
                   "count" : 1,
                   "status" : "PUBLISHED"
                 }, {
                   "id" : "1169309574931652608",
                   "name" : "公共维度",
                   "qname" : "city_traffic.public_dimension@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "guid" : null,
                   "ordinal" : 4,
                   "row" : null,
                   "catalog" : {
                     "versionName" : null,
                     "versionTag" : null,
                     "versionId" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-01T08:18:47.000Z",
                     "updateTime" : "2023-11-01T08:18:58.000Z",
                     "l3Id" : null,
                     "l2Id" : null,
                     "alias" : "",
                     "encoding" : null,
                     "prefix" : null,
                     "codeNum" : null,
                     "id" : "1169309574931652608",
                     "nameCh" : "公共维度",
                     "nameEn" : "public_dimension",
                     "qualifiedName" : "city_traffic.public_dimension@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "description" : "",
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "guid" : "7f1038f1-66c7-4002-b53e-f9dcf429fdf9",

<!-- PDF page 1376 -->

"code" : null,
                      "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "selfDefinedFields" : [ ],
                      "dataOwner" : "",
                      "dataOwnerList" : "[\"test_user\"]",
                      "dataDepartment" : null,
                      "path" : "城市交通/公共维度",
                      "parentId" : "1169309252771299328",
                      "level" : 2,
                      "ordinal" : 4,
                      "status" : "PUBLISHED",
                      "approvalInfo" : null,
                      "newBiz" : null,
                      "fromPublic" : false,
                      "swapOrderId" : null,
                      "levelStr" : "2",
                      "lastL2Id" : null
                    },
                    "attributes" : {
                      "alias" : "",
                      "approvalInfo" : null,
                      "code" : null,
                      "codeNum" : null,
                      "createBy" : "0833a573fe80d5401f6dc010a775569a",
                      "createTime" : "2023-11-01T08:18:47.000Z",
                      "dataDepartment" : null,
                      "dataOwner" : "",
                      "dataOwnerList" : [ "test_user" ],
                      "description" : "",
                      "encoding" : null,
                      "fromPublic" : false,
                      "guid" : "7f1038f1-66c7-4002-b53e-f9dcf429fdf9",
                      "id" : "1169309574931652608",
                      "l1" : false,
                      "l2" : true,
                      "l2Id" : null,
                      "l3" : false,
                      "l3Id" : null,
                      "lastL2Id" : null,
                      "level" : 2,
                      "levelStr" : "2",
                      "name" : "公共维度",
                      "nameCh" : "公共维度",
                      "nameEn" : "public_dimension",
                      "nameEng" : "public_dimension",
                      "newBiz" : null,
                      "ordinal" : 4,
                      "owner" : "0833a573fe80d5401f6dc010a775569a",
                      "parentId" : "1169309252771299328",
                      "path" : "城市交通/公共维度",
                      "prefix" : null,
                      "qualifiedName" : "city_traffic.public_dimension@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "selfDefinedFields" : [ ],
                      "status" : "PUBLISHED",
                      "swapOrderId" : null,
                      "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                      "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                      "updateTime" : "2023-11-01T08:18:58.000Z",
                      "versionId" : null,
                      "versionName" : null,
                      "versionTag" : null
                    },
                    "childs" : [ {
                      "id" : "1169311054568800256",
                      "name" : "公共维度",
                      "qname" :
              "city_traffic.public_dimension.public_dimension@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",

<!-- PDF page 1377 -->

"guid" : null,
                      "ordinal" : 1,
                      "row" : null,
                      "catalog" : {
                        "versionName" : null,
                        "versionTag" : null,
                        "versionId" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:24:40.000Z",
                        "updateTime" : "2023-11-01T08:25:22.000Z",
                        "l3Id" : null,
                        "l2Id" : null,
                        "alias" : "",
                        "encoding" : null,
                        "prefix" : null,
                        "codeNum" : null,
                        "id" : "1169311054568800256",
                        "nameCh" : "公共维度",
                        "nameEn" : "public_dimension",
                        "qualifiedName" :
              "city_traffic.public_dimension.public_dimension@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "description" : "无",
                        "owner" : "0833a573fe80d5401f6dc010a775569a",
                        "guid" : "eb7d8e4f-1a0d-4a59-9842-429af5efef48",
                        "code" : null,
                        "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                        "selfDefinedFields" : [ ],
                        "dataOwner" : "test_user",
                        "dataOwnerList" : "[\"test_user\"]",
                        "dataDepartment" : null,
                        "path" : "城市交通/公共维度/公共维度",
                        "parentId" : "1169309574931652608",
                        "level" : 3,
                        "ordinal" : 1,
                        "status" : "PUBLISHED",
                        "approvalInfo" : null,
                        "newBiz" : null,
                        "fromPublic" : false,
                        "swapOrderId" : null,
                        "levelStr" : "3",
                        "lastL2Id" : null
                      },
                      "attributes" : {
                        "alias" : "",
                        "approvalInfo" : null,
                        "code" : null,
                        "codeNum" : null,
                        "createBy" : "0833a573fe80d5401f6dc010a775569a",
                        "createTime" : "2023-11-01T08:24:40.000Z",
                        "dataDepartment" : null,
                        "dataOwner" : "test_user",
                        "dataOwnerList" : [ "test_user" ],
                        "description" : "无",
                        "encoding" : null,
                        "fromPublic" : false,
                        "guid" : "eb7d8e4f-1a0d-4a59-9842-429af5efef48",
                        "id" : "1169311054568800256",
                        "l1" : false,
                        "l2" : true,
                        "l2Id" : null,
                        "l3" : false,
                        "l3Id" : null,
                        "lastL2Id" : null,
                        "level" : 3,
                        "levelStr" : "3",
                        "name" : "公共维度",

<!-- PDF page 1378 -->

"nameCh" : "公共维度",
                         "nameEn" : "public_dimension",
                         "nameEng" : "public_dimension",
                         "newBiz" : null,
                         "ordinal" : 1,
                         "owner" : "0833a573fe80d5401f6dc010a775569a",
                         "parentId" : "1169309574931652608",
                         "path" : "城市交通/公共维度/公共维度",
                         "prefix" : null,
                         "qualifiedName" :
              "city_traffic.public_dimension.public_dimension@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                         "selfDefinedFields" : [ ],
                         "status" : "PUBLISHED",
                         "swapOrderId" : null,
                         "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                         "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                         "updateTime" : "2023-11-01T08:25:22.000Z",
                         "versionId" : null,
                         "versionName" : null,
                         "versionTag" : null
                       },
                       "childs" : [ ],
                       "count" : 0,
                       "status" : "PUBLISHED"
                     } ],
                     "count" : 1,
                     "status" : "PUBLISHED"
                   } ],
                   "count" : 4,
                   "status" : "PUBLISHED"
                 }, {
                   "id" : "1170064658061799424",
                   "name" : "测试主题",
                   "qname" : "test_subject@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "guid" : null,
                   "ordinal" : 3,
                   "row" : null,
                   "catalog" : {
                     "versionName" : null,
                     "versionTag" : null,
                     "versionId" : null,
                     "createBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "createTime" : "2023-11-03T10:19:13.000Z",
                     "updateTime" : "2023-11-03T10:28:07.000Z",
                     "l3Id" : null,
                     "l2Id" : null,
                     "alias" : "",
                     "encoding" : null,
                     "prefix" : null,
                     "codeNum" : null,
                     "id" : "1170064658061799424",
                     "nameCh" : "测试主题",
                     "nameEn" : "test_subject",
                     "qualifiedName" : "test_subject@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "description" : "",
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "guid" : "8c930e34-0003-4999-ab79-66374435d980",
                     "code" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "dataOwner" : "",
                     "dataOwnerList" : "[\"test_user\"]",
                     "dataDepartment" : null,
                     "path" : "测试主题",

<!-- PDF page 1379 -->

"parentId" : null,
                    "level" : 1,
                    "ordinal" : 3,
                    "status" : "PUBLISHED",
                    "approvalInfo" : null,
                    "newBiz" : null,
                    "fromPublic" : false,
                    "swapOrderId" : null,
                    "levelStr" : "1",
                    "lastL2Id" : null
                  },
                  "attributes" : {
                    "alias" : "",
                    "approvalInfo" : null,
                    "code" : null,
                    "codeNum" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2023-11-03T10:19:13.000Z",
                    "dataDepartment" : null,
                    "dataOwner" : "",
                    "dataOwnerList" : [ "test_user" ],
                    "description" : "",
                    "encoding" : null,
                    "fromPublic" : false,
                    "guid" : "8c930e34-0003-4999-ab79-66374435d980",
                    "id" : "1170064658061799424",
                    "l1" : true,
                    "l2" : false,
                    "l2Id" : null,
                    "l3" : false,
                    "l3Id" : null,
                    "lastL2Id" : null,
                    "level" : 1,
                    "levelStr" : "1",
                    "name" : "测试主题",
                    "nameCh" : "测试主题",
                    "nameEn" : "test_subject",
                    "nameEng" : "test_subject",
                    "newBiz" : null,
                    "ordinal" : 3,
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "parentId" : null,
                    "path" : "测试主题",
                    "prefix" : null,
                    "qualifiedName" : "test_subject@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "status" : "PUBLISHED",
                    "swapOrderId" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateTime" : "2023-11-03T10:28:07.000Z",
                    "versionId" : null,
                    "versionName" : null,
                    "versionTag" : null
                  },
                  "childs" : [ ],
                  "count" : 0,
                  "status" : "PUBLISHED"
                }, {
                  "id" : "1170066794946420736",
                  "name" : "test_001",
                  "qname" : "test_czh.BO000000@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                  "guid" : null,
                  "ordinal" : 4,
                  "row" : null,
                  "catalog" : {
                    "versionName" : null,

<!-- PDF page 1380 -->

"versionTag" : null,
                   "versionId" : null,
                   "createBy" : "0833a573fe80d5401f6dc010a775569a",
                   "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2023-11-03T10:27:43.000Z",
                   "updateTime" : "2023-11-03T10:29:02.000Z",
                   "l3Id" : null,
                   "l2Id" : null,
                   "alias" : "",
                   "encoding" : null,
                   "prefix" : null,
                   "codeNum" : null,
                   "id" : "1170066794946420736",
                   "nameCh" : "test_001",
                   "nameEn" : "BO000000",
                   "qualifiedName" : "test_czh.BO000000@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "description" : "无",
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "guid" : "99e0ec15-8fc0-4617-b867-e17a0b4a2509",
                   "code" : null,
                   "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "selfDefinedFields" : [ ],
                   "dataOwner" : "1",
                   "dataOwnerList" : "[\"test_user\"]",
                   "dataDepartment" : null,
                   "path" : "test_001",
                   "parentId" : null,
                   "level" : 1,
                   "ordinal" : 4,
                   "status" : "PUBLISHED",
                   "approvalInfo" : null,
                   "newBiz" : null,
                   "fromPublic" : false,
                   "swapOrderId" : null,
                   "levelStr" : "1",
                   "lastL2Id" : null
                 },
                 "attributes" : {
                   "alias" : "",
                   "approvalInfo" : null,
                   "code" : null,
                   "codeNum" : null,
                   "createBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2023-11-03T10:27:43.000Z",
                   "dataDepartment" : null,
                   "dataOwner" : "1",
                   "dataOwnerList" : [ "test_user" ],
                   "description" : "无",
                   "encoding" : null,
                   "fromPublic" : false,
                   "guid" : "99e0ec15-8fc0-4617-b867-e17a0b4a2509",
                   "id" : "1170066794946420736",
                   "l1" : true,
                   "l2" : false,
                   "l2Id" : null,
                   "l3" : false,
                   "l3Id" : null,
                   "lastL2Id" : null,
                   "level" : 1,
                   "levelStr" : "1",
                   "name" : "test_001",
                   "nameCh" : "test_001",
                   "nameEn" : "BO000000",
                   "nameEng" : "BO000000",
                   "newBiz" : null,
                   "ordinal" : 4,
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "parentId" : null,

<!-- PDF page 1381 -->

"path" : "test_001",
                    "prefix" : null,
                    "qualifiedName" : "test_czh.BO000000@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "status" : "PUBLISHED",
                    "swapOrderId" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateTime" : "2023-11-03T10:29:02.000Z",
                    "versionId" : null,
                    "versionName" : null,
                    "versionTag" : null
                  },
                  "childs" : [ ],
                  "count" : 0,
                  "status" : "PUBLISHED"
                }, {
                  "id" : "1178033294286176256",
                  "name" : "我的测试",
                  "qname" : "MY_000001@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                  "guid" : null,
                  "ordinal" : 5,
                  "row" : null,
                  "catalog" : {
                    "versionName" : null,
                    "versionTag" : null,
                    "versionId" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2023-11-25T10:03:44.000Z",
                    "updateTime" : "2023-11-30T08:07:34.000Z",
                    "l3Id" : null,
                    "l2Id" : null,
                    "alias" : "",
                    "encoding" : null,
                    "prefix" : null,
                    "codeNum" : null,
                    "id" : "1178033294286176256",
                    "nameCh" : "我的测试",
                    "nameEn" : "MY_000001",
                    "qualifiedName" : "MY_000001@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "description" : "",
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "guid" : "263b2018-c360-4718-9150-3f1fc67bb97e",
                    "code" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "dataOwner" : "",
                    "dataOwnerList" : "[\"test_user\"]",
                    "dataDepartment" : null,
                    "path" : "我的测试",
                    "parentId" : null,
                    "level" : 1,
                    "ordinal" : 5,
                    "status" : "PUBLISHED",
                    "approvalInfo" : null,
                    "newBiz" : null,
                    "fromPublic" : false,
                    "swapOrderId" : null,
                    "levelStr" : "1",
                    "lastL2Id" : null
                  },
                  "attributes" : {
                    "alias" : "",
                    "approvalInfo" : null,
                    "code" : null,

<!-- PDF page 1382 -->

"codeNum" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2023-11-25T10:03:44.000Z",
                    "dataDepartment" : null,
                    "dataOwner" : "",
                    "dataOwnerList" : [ "test_user" ],
                    "description" : "",
                    "encoding" : null,
                    "fromPublic" : false,
                    "guid" : "263b2018-c360-4718-9150-3f1fc67bb97e",
                    "id" : "1178033294286176256",
                    "l1" : true,
                    "l2" : false,
                    "l2Id" : null,
                    "l3" : false,
                    "l3Id" : null,
                    "lastL2Id" : null,
                    "level" : 1,
                    "levelStr" : "1",
                    "name" : "我的测试",
                    "nameCh" : "我的测试",
                    "nameEn" : "MY_000001",
                    "nameEng" : "MY_000001",
                    "newBiz" : null,
                    "ordinal" : 5,
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "parentId" : null,
                    "path" : "我的测试",
                    "prefix" : null,
                    "qualifiedName" : "MY_000001@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "status" : "PUBLISHED",
                    "swapOrderId" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateTime" : "2023-11-30T08:07:34.000Z",
                    "versionId" : null,
                    "versionName" : null,
                    "versionTag" : null
                  },
                  "childs" : [ ],
                  "count" : 0,
                  "status" : "PUBLISHED"
                }, {
                  "id" : "1170064724101115904",
                  "name" : "test_czh2",
                  "qname" : "test_czh@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                  "guid" : null,
                  "ordinal" : 6,
                  "row" : null,
                  "catalog" : {
                    "versionName" : null,
                    "versionTag" : null,
                    "versionId" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2023-11-03T10:19:29.000Z",
                    "updateTime" : "2024-02-22T09:21:33.000Z",
                    "l3Id" : null,
                    "l2Id" : null,
                    "alias" : "",
                    "encoding" : null,
                    "prefix" : null,
                    "codeNum" : null,
                    "id" : "1170064724101115904",
                    "nameCh" : "test_czh2",
                    "nameEn" : "test_czh",

<!-- PDF page 1383 -->

"qualifiedName" : "test_czh@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "description" : "",
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "guid" : "0941628c-af28-4f82-9bdd-2f101ca70f3a",
                   "code" : null,
                   "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "selfDefinedFields" : [ ],
                   "dataOwner" : "",
                   "dataOwnerList" : "[\"test_user\"]",
                   "dataDepartment" : null,
                   "path" : "test_czh2",
                   "parentId" : null,
                   "level" : 1,
                   "ordinal" : 6,
                   "status" : "PUBLISHED",
                   "approvalInfo" : null,
                   "newBiz" : null,
                   "fromPublic" : false,
                   "swapOrderId" : null,
                   "levelStr" : "1",
                   "lastL2Id" : null
                 },
                 "attributes" : {
                   "alias" : "",
                   "approvalInfo" : null,
                   "code" : null,
                   "codeNum" : null,
                   "createBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2023-11-03T10:19:29.000Z",
                   "dataDepartment" : null,
                   "dataOwner" : "",
                   "dataOwnerList" : [ "test_user" ],
                   "description" : "",
                   "encoding" : null,
                   "fromPublic" : false,
                   "guid" : "0941628c-af28-4f82-9bdd-2f101ca70f3a",
                   "id" : "1170064724101115904",
                   "l1" : true,
                   "l2" : false,
                   "l2Id" : null,
                   "l3" : false,
                   "l3Id" : null,
                   "lastL2Id" : null,
                   "level" : 1,
                   "levelStr" : "1",
                   "name" : "test_czh2",
                   "nameCh" : "test_czh2",
                   "nameEn" : "test_czh",
                   "nameEng" : "test_czh",
                   "newBiz" : null,
                   "ordinal" : 6,
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "parentId" : null,
                   "path" : "test_czh2",
                   "prefix" : null,
                   "qualifiedName" : "test_czh@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "selfDefinedFields" : [ ],
                   "status" : "PUBLISHED",
                   "swapOrderId" : null,
                   "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                   "updateTime" : "2024-02-22T09:21:33.000Z",
                   "versionId" : null,
                   "versionName" : null,
                   "versionTag" : null
                 },
                 "childs" : [ ],

<!-- PDF page 1384 -->

"count" : 0,
                  "status" : "PUBLISHED"
                }, {
                  "id" : "1193143623198326784",
                  "name" : "test_import_l2",
                  "qname" : "test_import_l2@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                  "guid" : null,
                  "ordinal" : 7,
                  "row" : null,
                  "catalog" : {
                    "versionName" : null,
                    "versionTag" : null,
                    "versionId" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2024-01-06T02:46:47.000Z",
                    "updateTime" : "2024-01-26T03:17:43.000Z",
                    "l3Id" : null,
                    "l2Id" : null,
                    "alias" : null,
                    "encoding" : null,
                    "prefix" : null,
                    "codeNum" : null,
                    "id" : "1193143623198326784",
                    "nameCh" : "test_import_l2",
                    "nameEn" : "test_import_l2",
                    "qualifiedName" : "test_import_l2@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "description" : "ssss",
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "guid" : "800a4e28-db08-434d-8f44-877902f2eb55",
                    "code" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : null,
                    "dataOwner" : "ssss",
                    "dataOwnerList" : "[\"test_user\"]",
                    "dataDepartment" : null,
                    "path" : "test_import_l2",
                    "parentId" : null,
                    "level" : 1,
                    "ordinal" : 7,
                    "status" : "PUBLISHED",
                    "approvalInfo" : null,
                    "newBiz" : null,
                    "fromPublic" : false,
                    "swapOrderId" : null,
                    "levelStr" : "1",
                    "lastL2Id" : null
                  },
                  "attributes" : {
                    "alias" : null,
                    "approvalInfo" : null,
                    "code" : null,
                    "codeNum" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2024-01-06T02:46:47.000Z",
                    "dataDepartment" : null,
                    "dataOwner" : "ssss",
                    "dataOwnerList" : [ "test_user" ],
                    "description" : "ssss",
                    "encoding" : null,
                    "fromPublic" : false,
                    "guid" : "800a4e28-db08-434d-8f44-877902f2eb55",
                    "id" : "1193143623198326784",
                    "l1" : true,
                    "l2" : false,
                    "l2Id" : null,
                    "l3" : false,

<!-- PDF page 1385 -->

"l3Id" : null,
                    "lastL2Id" : null,
                    "level" : 1,
                    "levelStr" : "1",
                    "name" : "test_import_l2",
                    "nameCh" : "test_import_l2",
                    "nameEn" : "test_import_l2",
                    "nameEng" : "test_import_l2",
                    "newBiz" : null,
                    "ordinal" : 7,
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "parentId" : null,
                    "path" : "test_import_l2",
                    "prefix" : null,
                    "qualifiedName" : "test_import_l2@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : null,
                    "status" : "PUBLISHED",
                    "swapOrderId" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateTime" : "2024-01-26T03:17:43.000Z",
                    "versionId" : null,
                    "versionName" : null,
                    "versionTag" : null
                  },
                  "childs" : [ ],
                  "count" : 0,
                  "status" : "PUBLISHED"
                }, {
                  "id" : "1193879014310322176",
                  "name" : "test_not_publish",
                  "qname" : "test_not_publish@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                  "guid" : null,
                  "ordinal" : 8,
                  "row" : null,
                  "catalog" : {
                    "versionName" : null,
                    "versionTag" : null,
                    "versionId" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2024-01-08T03:28:58.000Z",
                    "updateTime" : "2024-01-08T08:50:51.000Z",
                    "l3Id" : null,
                    "l2Id" : null,
                    "alias" : "",
                    "encoding" : null,
                    "prefix" : null,
                    "codeNum" : null,
                    "id" : "1193879014310322176",
                    "nameCh" : "test_not_publish",
                    "nameEn" : "test_not_publish",
                    "qualifiedName" : "test_not_publish@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "description" : "",
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "guid" : "df26f160-0692-42dd-95b4-e66fcadca759",
                    "code" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "dataOwner" : "",
                    "dataOwnerList" : "[\"test_user\"]",
                    "dataDepartment" : null,
                    "path" : "test_not_publish",
                    "parentId" : null,
                    "level" : 1,
                    "ordinal" : 8,

<!-- PDF page 1386 -->

"status" : "PUBLISHED",
                    "approvalInfo" : null,
                    "newBiz" : null,
                    "fromPublic" : false,
                    "swapOrderId" : null,
                    "levelStr" : "1",
                    "lastL2Id" : null
                  },
                  "attributes" : {
                    "alias" : "",
                    "approvalInfo" : null,
                    "code" : null,
                    "codeNum" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2024-01-08T03:28:58.000Z",
                    "dataDepartment" : null,
                    "dataOwner" : "",
                    "dataOwnerList" : [ "test_user" ],
                    "description" : "",
                    "encoding" : null,
                    "fromPublic" : false,
                    "guid" : "df26f160-0692-42dd-95b4-e66fcadca759",
                    "id" : "1193879014310322176",
                    "l1" : true,
                    "l2" : false,
                    "l2Id" : null,
                    "l3" : false,
                    "l3Id" : null,
                    "lastL2Id" : null,
                    "level" : 1,
                    "levelStr" : "1",
                    "name" : "test_not_publish",
                    "nameCh" : "test_not_publish",
                    "nameEn" : "test_not_publish",
                    "nameEng" : "test_not_publish",
                    "newBiz" : null,
                    "ordinal" : 8,
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "parentId" : null,
                    "path" : "test_not_publish",
                    "prefix" : null,
                    "qualifiedName" : "test_not_publish@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "status" : "PUBLISHED",
                    "swapOrderId" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateTime" : "2024-01-08T08:50:51.000Z",
                    "versionId" : null,
                    "versionName" : null,
                    "versionTag" : null
                  },
                  "childs" : [ ],
                  "count" : 0,
                  "status" : "PUBLISHED"
                }, {
                  "id" : "1194966710038474752",
                  "name" : "test_czh_catalog",
                  "qname" : "test_czh_catalog@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                  "guid" : null,
                  "ordinal" : 9,
                  "row" : null,
                  "catalog" : {
                    "versionName" : null,
                    "versionTag" : null,
                    "versionId" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",

<!-- PDF page 1387 -->

"updateBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2024-01-11T03:31:05.000Z",
                   "updateTime" : "2024-01-11T03:31:41.000Z",
                   "l3Id" : null,
                   "l2Id" : null,
                   "alias" : "",
                   "encoding" : null,
                   "prefix" : null,
                   "codeNum" : null,
                   "id" : "1194966710038474752",
                   "nameCh" : "test_czh_catalog",
                   "nameEn" : "test_czh_catalog",
                   "qualifiedName" : "test_czh_catalog@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "description" : "",
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "guid" : "7d527cb2-9c9b-4a37-8785-04e836095cb1",
                   "code" : null,
                   "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                   "selfDefinedFields" : [ ],
                   "dataOwner" : "",
                   "dataOwnerList" : "[\"test_user\"]",
                   "dataDepartment" : null,
                   "path" : "test_czh_catalog",
                   "parentId" : null,
                   "level" : 1,
                   "ordinal" : 9,
                   "status" : "PUBLISHED",
                   "approvalInfo" : null,
                   "newBiz" : null,
                   "fromPublic" : false,
                   "swapOrderId" : null,
                   "levelStr" : "1",
                   "lastL2Id" : null
                 },
                 "attributes" : {
                   "alias" : "",
                   "approvalInfo" : null,
                   "code" : null,
                   "codeNum" : null,
                   "createBy" : "0833a573fe80d5401f6dc010a775569a",
                   "createTime" : "2024-01-11T03:31:05.000Z",
                   "dataDepartment" : null,
                   "dataOwner" : "",
                   "dataOwnerList" : [ "test_user" ],
                   "description" : "",
                   "encoding" : null,
                   "fromPublic" : false,
                   "guid" : "7d527cb2-9c9b-4a37-8785-04e836095cb1",
                   "id" : "1194966710038474752",
                   "l1" : true,
                   "l2" : false,
                   "l2Id" : null,
                   "l3" : false,
                   "l3Id" : null,
                   "lastL2Id" : null,
                   "level" : 1,
                   "levelStr" : "1",
                   "name" : "test_czh_catalog",
                   "nameCh" : "test_czh_catalog",
                   "nameEn" : "test_czh_catalog",
                   "nameEng" : "test_czh_catalog",
                   "newBiz" : null,
                   "ordinal" : 9,
                   "owner" : "0833a573fe80d5401f6dc010a775569a",
                   "parentId" : null,
                   "path" : "test_czh_catalog",
                   "prefix" : null,
                   "qualifiedName" : "test_czh_catalog@Business.0833a5737480d53b2f25c010dc1a7b88-

<!-- PDF page 1388 -->

workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "status" : "PUBLISHED",
                    "swapOrderId" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateTime" : "2024-01-11T03:31:41.000Z",
                    "versionId" : null,
                    "versionName" : null,
                    "versionTag" : null
                  },
                  "childs" : [ ],
                  "count" : 0,
                  "status" : "PUBLISHED"
                }, {
                  "id" : "1231174343611035648",
                  "name" : "test_update_catalog",
                  "qname" : "test_create_catalog@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                  "guid" : null,
                  "ordinal" : 10,
                  "row" : null,
                  "catalog" : {
                    "versionName" : null,
                    "versionTag" : null,
                    "versionId" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2024-04-20T01:27:18.000Z",
                    "updateTime" : "2024-04-20T02:09:55.000Z",
                    "l3Id" : null,
                    "l2Id" : null,
                    "alias" : "",
                    "encoding" : null,
                    "prefix" : null,
                    "codeNum" : null,
                    "id" : "1231174343611035648",
                    "nameCh" : "test_update_catalog",
                    "nameEn" : "test_create_catalog",
                    "qualifiedName" : "test_create_catalog@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "description" : "this is a update demo.",
                    "owner" : "0833a573fe80d5401f6dc010a775569a",
                    "guid" : null,
                    "code" : null,
                    "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                    "selfDefinedFields" : [ ],
                    "dataOwner" : "dataOwner",
                    "dataOwnerList" : "[\"test_user\"]",
                    "dataDepartment" : null,
                    "path" : "test_update_catalog",
                    "parentId" : null,
                    "level" : 1,
                    "ordinal" : 10,
                    "status" : "DRAFT",
                    "approvalInfo" : null,
                    "newBiz" : null,
                    "fromPublic" : false,
                    "swapOrderId" : null,
                    "levelStr" : "1",
                    "lastL2Id" : null
                  },
                  "attributes" : {
                    "alias" : "",
                    "approvalInfo" : null,
                    "code" : null,
                    "codeNum" : null,
                    "createBy" : "0833a573fe80d5401f6dc010a775569a",
                    "createTime" : "2024-04-20T01:27:18.000Z",

<!-- PDF page 1389 -->

"dataDepartment" : null,
                     "dataOwner" : "dataOwner",
                     "dataOwnerList" : [ "test_user" ],
                     "description" : "this is a update demo.",
                     "encoding" : null,
                     "fromPublic" : false,
                     "guid" : null,
                     "id" : "1231174343611035648",
                     "l1" : true,
                     "l2" : false,
                     "l2Id" : null,
                     "l3" : false,
                     "l3Id" : null,
                     "lastL2Id" : null,
                     "level" : 1,
                     "levelStr" : "1",
                     "name" : "test_update_catalog",
                     "nameCh" : "test_update_catalog",
                     "nameEn" : "test_create_catalog",
                     "nameEng" : "test_create_catalog",
                     "newBiz" : null,
                     "ordinal" : 10,
                     "owner" : "0833a573fe80d5401f6dc010a775569a",
                     "parentId" : null,
                     "path" : "test_update_catalog",
                     "prefix" : null,
                     "qualifiedName" : "test_create_catalog@Business.0833a5737480d53b2f25c010dc1a7b88-
              workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "selfDefinedFields" : [ ],
                     "status" : "DRAFT",
                     "swapOrderId" : null,
                     "tenantId" : "0833a5737480d53b2f25c010dc1a7b88-workspace-9ce2cfd08fda4f3b95faa5ba65fa5ec3",
                     "updateBy" : "0833a573fe80d5401f6dc010a775569a",
                     "updateTime" : "2024-04-20T02:09:55.000Z",
                     "versionId" : null,
                     "versionName" : null,
                     "versionTag" : null
                   },
                   "childs" : [ ],
                   "count" : 0,
                   "status" : "DRAFT"
                  }]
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

<!-- PDF page 1390 -->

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

              public class ListBusinessSolution {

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
                       ListBusinessRequest request = new ListBusinessRequest();
                       try {
                          ListBusinessResponse response = client.listBusiness(request);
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

<!-- PDF page 1391 -->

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
                   request = ListBusinessRequest()
                   response = client.list_business(request)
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

                request := &model.ListBusinessRequest{}
                response, err := client.ListBusiness(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {

<!-- PDF page 1392 -->

fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码             描述

                  200             Success，返回data数据是所有l1、l2、l3实体。

                  400             BadRequest

                  401             Unauthorized

                  403             Forbidden
