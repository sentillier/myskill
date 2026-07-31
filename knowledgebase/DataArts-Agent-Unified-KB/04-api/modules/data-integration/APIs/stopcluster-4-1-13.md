---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "集群管理"
operation_id: "StopCluster"
method: "POST"
path: "/v1.1/{project_id}/clusters/{cluster_id}/action"
risk_level: "write"
deprecated: true
source_pages: [148, 149, 150]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.1.13 停止集群（待下线） - StopCluster

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 148 -->

## 功能介绍
              停止集群接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1.1/{project_id}/clusters/{cluster_id}/action

**表 4-68 路径参数**
               参数               是否必选             参数类型                描述

               project_id       是                String              项目ID，获取方法请参见项目ID
                                                                     和账号ID。

               cluster_id       是                String              集群ID，获取方法请参见获取集
                                                                     群列表。

<!-- PDF page 149 -->

## 请求参数

**表 4-69 请求 Header 参数**
               参数             是否必选             参数类型           描述

               X-Auth-Token   是                String         用户Token，使用Token认证时
                                                              必选。通过调用IAM服务的“获
                                                              取用户Token”接口获取响应消
                                                              息头中X-Subject-Token的值。

**表 4-70 请求 Body 参数**
               参数             是否必选             参数类型           描述

               stop           是                stop object    集群停止操作，定义集群停止标
                                                              识。

**表 4-71 stop**
               参数             是否必选             参数类型           描述

               stopMode       是                String         关机类型：
                                                              ● IMMEDIATELY：立即关机。
                                                              ● GRACEFULLY：优雅关机。

               delayTime      否                Integer        关机时延，仅在stopMode为
                                                              “GRACEFULLY”生效，单位：
                                                              秒。该值为-1时，表示等待所有
                                                              作业完成，并停止接受新作业。
                                                              该值为大于0的任意值表示等待
                                                              该时长后关机，并停止接受新作
                                                              业。

## 响应参数
              状态码：200

**表 4-72 响应 Body 参数**
               参数                 参数类型                   描述

               jobId              Array of strings       作业ID。

<!-- PDF page 150 -->

## 请求示例
              停止集群
              POST /v1.1/1551c7f6c808414d8e9f3c514a170f2e/clusters/bae65496-643e-47ca-84af-948672de7eeb/action

              {
                  "stop" : {
                    "stopMode" : "GRACEFULLY",
                    "delayTime" : -1
                  }
              }

## 响应示例
              状态码：200

              OK。
              {
                  "jobId" : [ "ff8080815e59d92d015e5b27ccb0004d" ]
              }

## 状态码
                  状态码            描述

                  200            OK。

                  400            请求错误。

                  401            鉴权失败。

                  403            没有操作权限。

                  404            找不到资源。

                  500            服务内部错误，具体返回错误码请参考错误码。

                  503            服务不可用。

## 错误码
              请参见错误码。
