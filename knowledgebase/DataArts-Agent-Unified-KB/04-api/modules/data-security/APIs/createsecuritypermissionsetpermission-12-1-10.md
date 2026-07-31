---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "CreateSecurityPermissionSetPermission"
method: "POST"
path: "/v1/{project_id}/security/permission-sets/{permission_set_id}/permissions"
risk_level: "write"
deprecated: false
source_pages: [3765, 3766, 3767, 3768, 3769, 3770, 3771, 3772]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.10 添加权限集的权限 - CreateSecurityPermissionSetPermission

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3765 -->

## 功能介绍
              添加权限集的权限。

## 调用方法
              请参见如何调用API。

<!-- PDF page 3766 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/permission-sets/{permission_set_id}/permissions

**表 12-44 路径参数**

               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

               permission_se   是               String           权限集id。
               t_id

## 请求参数

**表 12-45 请求 Header 参数**

               参数              是否必选            参数类型             描述

               workspace       是               String           工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               X-Auth-Token    是               String           IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值）使用Token认证时必选。

**表 12-46 请求 Body 参数**

               参数              是否必选            参数类型             描述

               dw_id           否               String           数据连接id。获取方法请参见查
                                                                询数据连接列表。

               permission_ty   否               String           权限类型, DENY, ALLOW
               pe

               permission_ac   否               Array of         权限操作列表。
               tions                           strings

               cluster_id      否               String           集群id。

<!-- PDF page 3767 -->

参数                是否必选             参数类型            描述

               cluster_name      否                String          集群名称。

               datasource_ty     否                String          数据源类型
               pe                                                 ● HIVE数据源
                                                                  ● DWS数据源
                                                                  ● DLI数据源

               database_na       否                String          数据库名称。
               me

               schema_name       否                String          模式名称。

               namespace         否                String          命名空间。无效参数，待下线。

               table_name        否                String          表名称。

               column_name       否                String          列名称。

               row_level_sec     否                String          行级策略。无效参数，待下线。
               urity

               url               否                String          url路径名称, MRS存算分离或者
                                                                  HIVE指定location场景下使用。

               auto_sync         否                Boolean         是否自动触发同步, 默认false

## 响应参数
              状态码：200

**表 12-47 响应 Body 参数**

               参数                    参数类型                   描述

               id                    String                 id。

               permission_set_id     String                 权限集id。

               project_id            String                 项目id。

               instance_id           String                 实例id。

               permission_type       String                 权限类型, DENY, ALLOW

               permission_action     String                 权限操作列表。

               permission_action     Array of strings       权限操作列表。
               s

               permission_action     Integer                权限操作编码, 位图。
               _code

               cluster_id            String                 集群id。

<!-- PDF page 3768 -->

参数                       参数类型                      描述

                  cluster_name             String                    集群名称。

                  datasource_type          String                    数据源类型
                                                                     ● HIVE数据源
                                                                     ● DWS数据源
                                                                     ● DLI数据源

                  database_name            String                    数据库名称。

                  schema_name              String                    模式名称。

                  namespace                String                    命名空间。

                  table_name               String                    表名称。

                  column_name              String                    列名称。

                  row_level_security       String                    行级策略。

                  sync_status              String                    同步状
                                                                     态,UNKNOWN,NOT_SYNC,SYNCING,SY
                                                                     NC_SUCCESS,SYNC_FAIL

                  sync_msg                 String                    同步信息。

                  url                      String                    url路径名称。

              状态码：400

**表 12-48 响应 Body 参数**

                  参数                       参数类型                      描述

                  error_code               String                    错误码。

                  error_msg                String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-sets/fea96c90024711b8bf8d6886407b814b/
              permissions

              {
                  "permission_type" : "ALLOW",
                  "cluster_id" : "4367f185-79d4-41ae-afd5-54d55176aa68",
                  "cluster_name" : "mrs_3x_autotest_do_not_del",
                  "datasource_type" : "HIVE",
                  "database_name" : "default",
                  "dw_id" : "88055a9005194bdfa4377714ca166369",
                  "permission_actions" : [ "SELECT" ],
                  "table_name" : "*",
                  "column_name" : "*"
              }

<!-- PDF page 3769 -->

## 响应示例
              状态码：200
              OK
              {
                  "cluster_id" : "4367f185-79d4-41ae-afd5-54d55176aa68",
                  "cluster_name" : "mrs_3x_autotest_do_not_del",
                  "column_name" : "*",
                  "database_name" : "default",
                  "datasource_type" : "HIVE",
                  "id" : "511fe36e2cc0e33a094a8bdaa4b73e55",
                  "instance_id" : "dd97167b873d4a79b2aad54d4370a3bc",
                  "namespace" : null,
                  "permission_action" : "SELECT",
                  "permission_action_code" : 2,
                  "permission_actions" : [ "SELECT" ],
                  "permission_set_id" : "fea96c90024711b8bf8d6886407b814b",
                  "permission_type" : "ALLOW",
                  "project_id" : "0833a5737480d53b2f25c010dc1a7b88",
                  "row_level_security" : null,
                  "schema_name" : null,
                  "sync_msg" : null,
                  "sync_status" : "NOT_SYNC",
                  "table_name" : "*",
                  "url" : null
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

              import java.util.List;
              import java.util.ArrayList;

              public class CreateSecurityPermissionSetPermissionSolution {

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

<!-- PDF page 3770 -->

.withCredential(auth)
                         .withRegion(DataArtsStudioRegion.valueOf("<YOUR REGION>"))
                         .build();
                   CreateSecurityPermissionSetPermissionRequest request = new
              CreateSecurityPermissionSetPermissionRequest();
                   request.withPermissionSetId("{permission_set_id}");
                   PermissionSetPermissionCreateDTO body = new PermissionSetPermissionCreateDTO();
                   List<PermissionSetPermissionCreateDTO.PermissionActionsEnum> listbodyPermissionActions = new
              ArrayList<>();

              listbodyPermissionActions.add(PermissionSetPermissionCreateDTO.PermissionActionsEnum.fromValue("SELE
              CT"));
                    body.withColumnName("*");
                    body.withTableName("*");
                    body.withDatabaseName("default");

              body.withDatasourceType(PermissionSetPermissionCreateDTO.DatasourceTypeEnum.fromValue("HIVE"));
                   body.withClusterName("mrs_3x_autotest_do_not_del");
                   body.withClusterId("4367f185-79d4-41ae-afd5-54d55176aa68");
                   body.withPermissionActions(listbodyPermissionActions);

              body.withPermissionType(PermissionSetPermissionCreateDTO.PermissionTypeEnum.fromValue("ALLOW"));
                    body.withDwId("88055a9005194bdfa4377714ca166369");
                    request.withBody(body);
                    try {
                       CreateSecurityPermissionSetPermissionResponse response =
              client.createSecurityPermissionSetPermission(request);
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

<!-- PDF page 3771 -->

try:
                   request = CreateSecurityPermissionSetPermissionRequest()
                   request.permission_set_id = "{permission_set_id}"
                   listPermissionActionsbody = [
                       "SELECT"
                   ]
                   request.body = PermissionSetPermissionCreateDTO(
                       column_name="*",
                       table_name="*",
                       database_name="default",
                       datasource_type="HIVE",
                       cluster_name="mrs_3x_autotest_do_not_del",
                       cluster_id="4367f185-79d4-41ae-afd5-54d55176aa68",
                       permission_actions=listPermissionActionsbody,
                       permission_type="ALLOW",
                       dw_id="88055a9005194bdfa4377714ca166369"
                   )
                   response = client.create_security_permission_set_permission(request)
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

                request := &model.CreateSecurityPermissionSetPermissionRequest{}
                request.PermissionSetId = "{permission_set_id}"
                var listPermissionActionsbody = []model.PermissionSetPermissionCreateDtoPermissionActions{
                   model.GetPermissionSetPermissionCreateDtoPermissionActionsEnum().SELECT,
                }
                columnNamePermissionSetPermissionCreateDto:= "*"
                tableNamePermissionSetPermissionCreateDto:= "*"
                databaseNamePermissionSetPermissionCreateDto:= "default"
                datasourceTypePermissionSetPermissionCreateDto:=
              model.GetPermissionSetPermissionCreateDtoDatasourceTypeEnum().HIVE

<!-- PDF page 3772 -->

clusterNamePermissionSetPermissionCreateDto:= "mrs_3x_autotest_do_not_del"
                clusterIdPermissionSetPermissionCreateDto:= "4367f185-79d4-41ae-afd5-54d55176aa68"
                permissionTypePermissionSetPermissionCreateDto:=
              model.GetPermissionSetPermissionCreateDtoPermissionTypeEnum().ALLOW
                dwIdPermissionSetPermissionCreateDto:= "88055a9005194bdfa4377714ca166369"
                request.Body = &model.PermissionSetPermissionCreateDto{
                    ColumnName: &columnNamePermissionSetPermissionCreateDto,
                    TableName: &tableNamePermissionSetPermissionCreateDto,
                    DatabaseName: &databaseNamePermissionSetPermissionCreateDto,
                    DatasourceType: &datasourceTypePermissionSetPermissionCreateDto,
                    ClusterName: &clusterNamePermissionSetPermissionCreateDto,
                    ClusterId: &clusterIdPermissionSetPermissionCreateDto,
                    PermissionActions: &listPermissionActionsbody,
                    PermissionType: &permissionTypePermissionSetPermissionCreateDto,
                    DwId: &dwIdPermissionSetPermissionCreateDto,
                }
                response, err := client.CreateSecurityPermissionSetPermission(request)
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

               200            OK

               400            Bad Request
