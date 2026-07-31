---
service: "DataArts Studio"
kind: "api"
module: "data-service"
section: "API管理接口"
operation_id: "ListApis"
method: "GET"
path: "/v1/{project_id}/service/apis"
risk_level: "read"
deprecated: false
source_pages: [3380, 3381, 3382, 3383, 3384, 3385, 3386, 3387, 3388]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 11.1.2 查询API列表 - ListApis

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3380 -->

## 功能介绍
              查询API列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v1/{project_id}/service/apis

<!-- PDF page 3381 -->

**表 11-15 路径参数**
               参数            是否必选       参数类型       描述

               project_id    是          String     项目ID，获取方法请参见项目ID
                                                   和账号ID。

**表 11-16 Query 参数**
               参数            是否必选       参数类型       描述

               offset        否          Integer    查询起始坐标, 即跳过前X条数
                                                   据。仅支持0或limit的整数倍，
                                                   不满足则向下取整。

               limit         否          Integer    查询条数限制。

               name          否          String     根据API名称模糊查询。

               description   否          String     根据API描述信息模糊查询。

               create_user   否          String     根据API创建用户模糊查询。

               start_time    否          String     根据API创建时间过滤，开始时
                                                   间，格式遵循RFC3339,精确到
                                                   秒，UTC时区，如
                                                   2024-02-24T16:00:00.000Z。

               end_time      否          String     根据API创建时间过滤，结束时
                                                   间，格式遵循RFC3339,精确到
                                                   秒，UTC时区，如
                                                   2024-04-05T15:59:59.998Z。

               tags          否          Array of   标签。
                                        strings

               api_type      否          String     API类型。
                                                   枚举值：
                                                   ● API_SPECIFIC_TYPE_CONFI
                                                     GURATION: 配置类API
                                                   ● API_SPECIFIC_TYPE_SCRIPT:
                                                     脚本类API
                                                   ● API_SPECIFIC_TYPE_MYBATI
                                                     S: MyBatis类API
                                                   ● API_SPECIFIC_TYPE_GROOV
                                                     Y: Groovy类API
                                                   ● API_SPECIFIC_TYPE_REGIST
                                                     ER：注册类API
                                                   ● API_SPECIFIC_TYPE_ORCHE
                                                     STRATE：编排类API

<!-- PDF page 3382 -->

参数               是否必选       参数类型     描述

               publish_status   否          String   API发布状态。
                                                    枚举值：
                                                    ● PUBLISHED：已发布
                                                    ● NOT_PUBLISHED：未发布

               table_name       否          String   根据API用到的数据库表名模糊
                                                    查询。

               authorization    否          String   授权状态。
               _status                              枚举值：
                                                    ● NO_AUTHORIZATION_REQ
                                                      UIRED: 无需授权
                                                    ● UNAUTHORIZED: 未授权
                                                    ● AUTHORIZED: 已授权

## 请求参数

**表 11-17 请求 Header 参数**
               参数               是否必选       参数类型     描述

               X-Auth-Token     是          String   用户Token，使用Token认证时
                                                    必选。通过调用IAM服务的“获
                                                    取用户Token”接口获取响应消
                                                    息头中X-Subject-Token的值。

               workspace        是          String   工作空间ID，获取方法请参见实
                                                    例ID和工作空间ID。

               Dlm-Type         否          String   数据服务的版本类型，指定
                                                    SHARED共享版或EXCLUSIVE专
                                                    享版。

               Content-Type     是          String   消息体的类型（格式），有
                                                    Body体的情况下必选，没有
                                                    Body体无需填写。如果请求消
                                                    息体中含有中文字符，则需要通
                                                    过charset=utf8指定中文字符
                                                    集，例如取值为：application/
                                                    json;charset=utf8。

               x-return-        否          String   是否返回专享版API的发布信
               publish-                             息。
               messages

<!-- PDF page 3383 -->

## 响应参数
              状态码：200

**表 11-18 响应 Body 参数**
               参数               参数类型          描述

               total            Integer       API总数量。

               records          Array of      API列表。
                                ApiOverview
                                objects

**表 11-19 ApiOverview**
               参数               参数类型          描述

               id               String        API ID。

               name             String        API名称。

               group_id         String        API分组ID（共享版）。

               description      String        API描述。

               status           String        API的状态（共享版）。
                                              枚举值：
                                              ● API_STATUS_CREATED：API创建状
                                                态
                                              ● API_STATUS_PUBLISH_WAIT_REVIE
                                                W：发布审核状态
                                              ● API_STATUS_PUBLISH_REJECT：驳
                                                回状态
                                              ● API_STATUS_PUBLISHED：已发布状
                                                态
                                              ● API_STATUS_WAITING_STOP：停用
                                                审核状态
                                              ● API_STATUS_STOPPED：已停用状态
                                              ● API_STATUS_RECOVER_WAIT_REVIE
                                                W：恢复审核状态
                                              ● API_STATUS_WAITING_OFFLINE：
                                                下线审核状态
                                              ● API_STATUS_OFFLINE：已下线
                                              ● API_STATUS_OFFLINE_WAIT_REVIE
                                                W：下线待审核状态

<!-- PDF page 3384 -->

参数                   参数类型            描述

               debug_status         String          API调试状态（共享版）。
                                                    枚举值：
                                                    ● API_DEBUG_WAITING：等待调试
                                                    ● API_DEBUG_FAILED：调试失败
                                                    ● API_DEBUG_SUCCESS：调试成功

               publish_messages     Array of        发布信息列表（专享版）。
                                    ApiPublishDTO
                                    objects

               type                 String          API类型。
                                                    枚举值：
                                                    ● API_SPECIFIC_TYPE_CONFIGURATIO
                                                      N: 配置类API
                                                    ● API_SPECIFIC_TYPE_SCRIPT: 脚本类
                                                      API
                                                    ● API_SPECIFIC_TYPE_REGISTER：注册
                                                      类API

               manager              String          API审核人。

               create_user          String          API创建者。

               create_time          Long            API创建时间。

               authorization_stat   String          授权状态。
               us                                   枚举值：
                                                    ● NO_AUTHORIZATION_REQUIRED:
                                                      无需授权
                                                    ● UNAUTHORIZED: 未授权
                                                    ● AUTHORIZED: 已授权

**表 11-20 ApiPublishDTO**
               参数                   参数类型            描述

               id                   String          发布编号。

               api_id               String          API编号。

               instance_id          String          集群ID编号。

               instance_name        String          集群名称。

<!-- PDF page 3385 -->

参数                        参数类型               描述

                  api_status                String             API的状态。
                                                               枚举值：
                                                               ● API_STATUS_CREATED：API创建状
                                                                 态
                                                               ● API_STATUS_PUBLISH_WAIT_REVIE
                                                                 W：发布审核状态
                                                               ● API_STATUS_PUBLISH_REJECT：驳
                                                                 回状态
                                                               ● API_STATUS_PUBLISHED：已发布状
                                                                 态
                                                               ● API_STATUS_WAITING_STOP：停用
                                                                 审核状态
                                                               ● API_STATUS_STOPPED：已停用状态
                                                               ● API_STATUS_RECOVER_WAIT_REVIE
                                                                 W：恢复审核状态
                                                               ● API_STATUS_WAITING_OFFLINE：
                                                                 下线审核状态
                                                               ● API_STATUS_OFFLINE：已下线

                  api_debug                 String             API调试状态。
                                                               枚举值：
                                                               ● API_DEBUG_WAITING：等待调试
                                                               ● API_DEBUG_FAILED：调试失败
                                                               ● API_DEBUG_SUCCESS：调试成功

              状态码：400

**表 11-21 响应 Body 参数**
                  参数                        参数类型               描述

                  error_code                String             错误码。

                  error_msg                 String             错误描述。

## 请求示例
              查询ADMIN创建的已发布的脚本类API信息。
              /v1/0833a5737480d53b2f250010d01a7b88/service/apis?
              api_type=API_SPECIFIC_TYPE_SCRIPT&publish_status=PUBLISHED&create_user=admin&description=测试

              {
                  "api_type" : "API_SPECIFIC_TYPE_SCRIPT",
                  "publish_status" : "PUBLISHED",

<!-- PDF page 3386 -->

"create_user" : "admin",
                  "description" : "测试"
              }

## 响应示例
              状态码：200
              Success。
              {
                  "total" : 1,
                  "records" : [ {
                    "id" : "27f451f07a2de703e79298e1d5d6ffbe",
                    "name" : "test",
                    "create_time" : 1742956118000,
                    "create_user" : "test_name",
                    "manager" : "test_name",
                    "type" : "API_SPECIFIC_TYPE_CONFIGURATION",
                    "description" : "",
                    "group_id" : null,
                    "status" : "API_STATUS_PUBLISHED",
                    "debug_status" : null,
                    "publish_messages" : null,
                    "authorization_status" : "NO_AUTHORIZATION_REQUIRED"
                  }]
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              查询ADMIN创建的已发布的脚本类API信息。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.dataartsstudio.v1.region.DataArtsStudioRegion;
              import com.huaweicloud.sdk.dataartsstudio.v1.*;
              import com.huaweicloud.sdk.dataartsstudio.v1.model.*;

              public class ListApisSolution {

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

<!-- PDF page 3387 -->

.withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ListApisRequest request = new ListApisRequest();
                      try {
                         ListApisResponse response = client.listApis(request);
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
              查询ADMIN创建的已发布的脚本类API信息。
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
                     request = ListApisRequest()
                     response = client.list_apis(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              查询ADMIN创建的已发布的脚本类API信息。
              package main

              import (
                "fmt"

<!-- PDF page 3388 -->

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

                  request := &model.ListApisRequest{}
                  response, err := client.ListApis(request)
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

                  200            Success。

                  400            BadRequest。
