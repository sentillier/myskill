---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "集群管理接口"
operation_id: "UpdateDataServiceInstanceObsLog"
method: "PUT"
path: "/v1/{project_id}/service/instances/{instance_id}/obs-log-dump"
risk_level: "write"
deprecated: false
source_pages: [3712, 3713, 3714]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.10.5 开启数据服务集群OBS日志转储 - UpdateDataServiceInstanceObsLog

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3712 -->

## 功能介绍
              开启数据服务集群OBS日志转储。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3713 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              PUT /v1/{project_id}/service/instances/{instance_id}/obs-log-dump

**表 11-346 路径参数**
               参数              是否必选            参数类型            描述

               project_id      是               String          项目ID，获取方法请参见项目ID
                                                               和账号ID。

               instance_id     是               String          集群ID编号。

## 请求参数

**表 11-347 请求 Header 参数**
               参数              是否必选            参数类型            描述

               X-Auth-Token    是               String          用户Token，使用Token认证时
                                                               必选。通过调用IAM服务的“获
                                                               取用户Token”接口获取响应消
                                                               息头中X-Subject-Token的值。

               workspace       是               String          工作空间ID，获取方法请参见实
                                                               例ID和工作空间ID。

               Dlm-Type        否               String          数据服务的版本类型，指定
                                                               SHARED共享版或EXCLUSIVE专
                                                               享版。

               Content-Type    否               String          消息体的类型（格式），有
                                                               Body体的情况下必选，没有
                                                               Body体无需填写。如果请求消
                                                               息体中含有中文字符，则需要通
                                                               过charset=utf8指定中文字符
                                                               集，例如取值为：application/
                                                               json;charset=utf8。

<!-- PDF page 3714 -->

**表 11-348 请求 Body 参数**
                  参数                  是否必选           参数类型                描述

                  log_dump            否              Boolean             是否开启Obs日志转储功能，
                                                                         true表示开启，false表示关闭。

## 响应参数
              状态码：204
              Success。
              状态码：400

**表 11-349 响应 Body 参数**
                  参数                      参数类型                 描述

                  error_code              String               错误码。

                  error_msg               String               错误描述。

## 请求示例
              开启id为4f9366ce3e87860934c36d0ac027ad6a的集群OBS日志转储功能。
              /v1/0833a5737480d53b2f250010d01a7b88/service/instances/4f9366ce3e87860934c36d0ac027ad6a/obs-log-
              dump

              {
                  "log_dump" : true
              }

## 响应示例
              无

## 状态码
                  状态码            描述

                  204            Success。

                  400            BadRequest。
