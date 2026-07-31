---
service: "DataArts Studio"
kind: "api"
module: "data-development-v2"
section: "脚本开发API"
operation_id: "ListFactoryScripts"
method: "GET"
path: "/v2/{project_id}/factory/scripts"
risk_level: "read"
deprecated: false
source_pages: [518, 519, 520, 521, 522, 523, 524]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 6.1.1 查询脚本列表 - ListFactoryScripts

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 518 -->

## 功能介绍
              此接口用来查询脚本列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              GET /v2/{project_id}/factory/scripts

**表 6-1 路径参数**

               参数               是否必选             参数类型       描述

               project_id       是                String     项目ID，获取方法请参见项目ID
                                                            和账号ID。

<!-- PDF page 519 -->

**表 6-2 Query 参数**
               参数             是否必选            参数类型           描述

               limit          否               Integer        分页返回结果，指定每页最大记
                                                             录数，范围[1,100]。
                                                             默认值：10。

               offset         否               Integer        分页的起始页，默认值为0。取
                                                             值范围大于等于0。

               script_name    否               String         脚本名称

## 请求参数

**表 6-3 请求 Header 参数**
               参数             是否必选            参数类型           描述

               workspace      是               String         工作空间ID，获取方法请参见实
                                                             例ID和工作空间ID。

               X-Auth-Token   否               String         IAM Token，通过调用IAM服务
                                                             获取用户Token接口获取（响应
                                                             消息头中X-Subject-Token的
                                                             值），使用Token认证时必选，
                                                             最小长度：0，最大长度：
                                                             4096。

               X-Project-Id   否               String         project_id，项目编号。获取方
                                                             法请参见项目ID和账号ID，
                                                             多project场景采用AK/SK认证的
                                                             接口请求，则该字段必选。

## 响应参数
              状态码：200

**表 6-4 响应 Body 参数**
               参数                 参数类型                  描述

               total              Integer               总的脚本个数

               scripts            Array of              脚本列表
                                  ScriptInfo objects

<!-- PDF page 520 -->

**表 6-5 ScriptInfo**
               参数                参数类型       描述

               name              String     脚本名称，只能包含五种字符：英文字
                                            母、数字、中文、中划线和点号，且长
                                            度小于等于128个字符。脚本名称不能重
                                            复。

               type              String     脚本类型
                                            ● FlinkSQL: Flink SQL
                                            ● DLISQL：DLI SQL
                                            ● SparkSQL: MRS Spark SQL
                                            ● HiveSQL: MRS Hive SQL
                                            ● DWSSQL: DWS SQL
                                            ● RDSSQL: RDS SQL
                                            ● Shell: Shell 脚本
                                            ● PYTHON：Python 脚本
                                            ● PRESTO: MRS Presto SQL
                                            ● ClickHouseSQL: MRS ClickHouse
                                              SQL
                                            ● HetuEngineSQL: MRS HetuEngine
                                              SQL
                                            ● ImpalaSQL: MRS Impala SQL
                                            ● SparkPython: MRS Spark Python脚
                                              本

               directory         String     脚本所在目录路径
                                            通过DataArts Studio管理控制台 > 数据
                                            开发，左侧列表选择“数据开发 > 脚本
                                            开发”。在脚本的目录树上，可以查看
                                            到当前已经创建的目录，默认在根目
                                            录/。

               id                String     脚本id。

               create_user       String     脚本创建人

               connection_name   String     脚本关联的连接名称。当type参数值为
                                            DLISQL、SparkSQL、HiveSQL、
                                            DWSSQL、Shell、PRESTO、
                                            ClickHouseSQL、ImpalaSQL、
                                            HetuEngineSQL、RDSSQL其中之一时，
                                            这个参数是必选的。用户可以通过查询
                                            连接列表（待下线）接口获取当前系统
                                            中已经存在的连接。默认值为空。

<!-- PDF page 521 -->

参数                      参数类型                     描述

               database                String                   执行SQL语句所关联的数据库，当type参
                                                                数值为DLISQL、SparkSQL、HiveSQL、
                                                                DWSSQL、PRESTO、ClickHouseSQL、
                                                                ImpalaSQL、HetuEngineSQL、RDSSQL
                                                                其中之一时，才支持此参数。
                                                                ● type为DLISQL时，可以通过查看所有
                                                                  数据库接口获取数据库信息。
                                                                ● type为其他类型的时候，需要通过
                                                                  JDBC方式连上集群，查询数据库信
                                                                  息。默认值为空。

               queue_name              String                   DLI资源队列名称，当type参数值为
                                                                DLISQL时，才支持此参数。可以通过查
                                                                询队列列表接口获取队列信息。默认值
                                                                为空。

               configuration           Object                   用户定义适用于此作业的配置参数，当
                                                                type参数值为DLISQL时存在。当前支持
                                                                的配置项列表请参考DLI的conf参数说
                                                                明。默认值为空。

               description             String                   描述，长度不能超过255个字符。

               modify_time             Long                     脚本修改时间，13位时间戳。

               owner                   String                   脚本责任人。

               version                 Integer                  脚本版本号。

              状态码：400

**表 6-6 响应 Body 参数**
               参数                      参数类型                     描述

               error_code              String                   错误码。

               error_msg               String                   错误描述。

## 请求示例
              查询脚本列表。
              GET /v2/b384b9e9ab9b4ee8994c8633aabc9505/factory/scripts

## 响应示例
              状态码：200
              查询成功，返回脚本列表信息。

<!-- PDF page 522 -->

{
                  "scripts" : [ {
                    "connection_name" : "mrs_spark_feng",
                    "create_user" : "ei_dlf_l00341563",
                    "database" : "",
                    "description" : "mrs_spark_feng",
                    "directory" : "/",
                    "id" : "8abfdb5a8ee187b9018ee18ccba10004",
                    "modify_time" : 1758590777464,
                    "name" : "11112234344444",
                    "owner" : "ei_dlf_l00341563",
                    "type" : "SparkSQL",
                    "version" : 4
                  }, {
                    "connection_name" : "spark_api_1216",
                    "create_user" : "ei_dlf_l00341563",
                    "database" : "",
                    "description" : "",
                    "directory" : "/0000",
                    "id" : "8a2c3d05984ede3701984ee8643a0000",
                    "modify_time" : 1765856926096,
                    "name" : "12121121",
                    "owner" : "ei_dlf_l00341563",
                    "type" : "SparkSQL",
                    "version" : 2
                  } ],
                  "total" : 2
              }

              状态码：400
              查询失败，返回错误信息。
              {
                  "error_code" : "DLF.3051",
                  "error_msg" : "The request parameter is invalid."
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

              public class ListFactoryScriptsSolution {

                 public static void main(String[] args) {
                    // The AK and SK used for authentication are hard-coded or stored in plaintext, which has great
              security risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or
              environment variables and decrypted during use to ensure security.
                    // In this example, AK and SK are stored in environment variables for authentication. Before running
              this example, set environment variables CLOUD_SDK_AK and CLOUD_SDK_SK in the local environment
                    String ak = System.getenv("CLOUD_SDK_AK");
                    String sk = System.getenv("CLOUD_SDK_SK");
                    String projectId = "{project_id}";

<!-- PDF page 523 -->

ICredential auth = new BasicCredentials()
                           .withProjectId(projectId)
                           .withAk(ak)
                           .withSk(sk);

                      DataArtsStudioClient client = DataArtsStudioClient.newBuilder()
                            .withCredential(auth)
                            .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                            .build();
                      ListFactoryScriptsRequest request = new ListFactoryScriptsRequest();
                      try {
                         ListFactoryScriptsResponse response = client.listFactoryScripts(request);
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
                     request = ListFactoryScriptsRequest()
                     response = client.list_factory_scripts(request)
                     print(response)
                  except exceptions.ClientRequestException as e:
                     print(e.status_code)
                     print(e.request_id)
                     print(e.error_code)
                     print(e.error_msg)

## Go
              package main

              import (

<!-- PDF page 524 -->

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

                  auth, err := basic.NewCredentialsBuilder().
                    WithAk(ak).
                    WithSk(sk).
                    WithProjectId(projectId).
                    SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  hcClient, err := dataartsstudio.DataArtsStudioClientBuilder().
                     WithRegion(region.ValueOf("<YOUR REGION>")).
                     WithCredential(auth).
                     SafeBuild()

                  if err != nil {
                      fmt.Println(err)
                      return
                  }

                  client := dataartsstudio.NewDataArtsStudioClient(hcClient)

                  request := &model.ListFactoryScriptsRequest{}
                  response, err := client.ListFactoryScripts(request)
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
                  状态码             描述

                  200             查询成功，返回脚本列表信息。

                  400             查询失败，返回错误信息。
