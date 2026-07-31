---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "权限管理接口"
operation_id: "BatchCreateSecurityPermissionSetPermissions"
method: "POST"
path: "/v1/{project_id}/security/permission-sets/{permission_set_id}/permissions/"
risk_level: "write"
deprecated: false
source_pages: [3778, 3779, 3780, 3781, 3782, 3783, 3784, 3785, 3786]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.1.12 批量添加权限集的权限 - BatchCreateSecurityPermissionSetPermissions

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3778 -->

## 功能介绍
              批量添加权限集的权限

<!-- PDF page 3779 -->

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/permission-sets/{permission_set_id}/permissions/
              batch-append

**表 12-55 路径参数**

               参数              是否必选             参数类型            描述

               project_id      是                String          项目ID，获取方法请参见项目ID
                                                                和账号ID。

               permission_se   是                String          权限集id。
               t_id

## 请求参数

**表 12-56 请求 Header 参数**

               参数              是否必选             参数类型            描述

               workspace       是                String          工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               X-Auth-Token    是                String          IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值）使用Token认证时必选。

**表 12-57 请求 Body 参数**

               参数              是否必选             参数类型            描述

               dw_id           否                String          数据连接id。获取方法请参见查
                                                                询数据连接列表。

               permission_ty   否                String          权限类型, DENY, ALLOW
               pe

<!-- PDF page 3780 -->

参数              是否必选             参数类型             描述

               permission_ac   否                Array of         权限操作列表。
               tions                            strings

               cluster_id      否                String           集群id。

               cluster_name    否                String           集群名称。

               datasource_ty   否                String           数据源类型
               pe                                                ● HIVE数据源
                                                                 ● DWS数据源
                                                                 ● DLI数据源

               database_na     否                String           数据库名称。
               me

               schema_name     否                String           模式名称。

               namespace       否                String           命名空间。无效参数，待下线。

               table_name      否                String           表名称。

               column_name     否                String           列名称。

               row_level_sec   否                String           行级策略。无效参数，待下线。
               urity

               url             否                String           url路径名称, MRS存算分离或者
                                                                 HIVE指定location场景下使用。

               auto_sync       否                Boolean          是否自动触发同步, 默认false

## 响应参数
              状态码：200

**表 12-58 响应 Body 参数**

               参数                  参数类型                    描述

               total               Integer                 总条数。

               permissions         Array of                权限列表。
                                   PermissionSetPer
                                   mission objects

**表 12-59 PermissionSetPermission**

               参数                  参数类型                    描述

               id                  String                  id。

<!-- PDF page 3781 -->

参数                   参数类型               描述

               permission_set_id    String             权限集id。

               project_id           String             项目id。

               instance_id          String             实例id。

               permission_type      String             权限类型, DENY, ALLOW

               permission_action    String             权限操作列表。

               permission_action    Array of strings   权限操作列表。
               s

               permission_action    Integer            权限操作编码, 位图。
               _code

               cluster_id           String             集群id。

               cluster_name         String             集群名称。

               datasource_type      String             数据源类型
                                                       ● HIVE数据源
                                                       ● DWS数据源
                                                       ● DLI数据源

               database_name        String             数据库名称。

               schema_name          String             模式名称。

               namespace            String             命名空间。

               table_name           String             表名称。

               column_name          String             列名称。

               row_level_security   String             行级策略。

               sync_status          String             同步状
                                                       态,UNKNOWN,NOT_SYNC,SYNCING,SY
                                                       NC_SUCCESS,SYNC_FAIL

               sync_msg             String             同步信息。

               url                  String             url路径名称。

              状态码：400

**表 12-60 响应 Body 参数**
               参数                   参数类型               描述

               error_code           String             错误码。

<!-- PDF page 3782 -->

参数                       参数类型                      描述

                  error_msg                String                    错误描述。

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-sets/fea96c90024711b8bf8d6886407b814b/
              permissions

              {
                  "permission_type" : "ALLOW",
                  "cluster_id" : "4367f185-79d4-41ae-afd5-54d55176aa68",
                  "cluster_name" : "mrs_3x_autotest_do_not_del",
                  "datasource_type" : "HIVE",
                  "database_name" : "default,dataarts",
                  "dw_id" : "88055a9005194bdfa4377714ca166369",
                  "permission_actions" : [ "SELECT" ],
                  "table_name" : "*",
                  "column_name" : "*"
              }

## 响应示例
              状态码：200
              OK
              {
                  "permissions" : [ {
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
                    "table_name" : "*"
                  }, {
                    "cluster_id" : "4367f185-79d4-41ae-afd5-54d55176aa68",
                    "cluster_name" : "mrs_3x_autotest_do_not_del",
                    "column_name" : "*",
                    "database_name" : "dataarts",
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

<!-- PDF page 3783 -->

"sync_msg" : null,
                    "sync_status" : "NOT_SYNC",
                    "table_name" : "*"
                  } ],
                  "total" : 2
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

              public class BatchCreateSecurityPermissionSetPermissionsSolution {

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
                   BatchCreateSecurityPermissionSetPermissionsRequest request = new
              BatchCreateSecurityPermissionSetPermissionsRequest();
                   request.withPermissionSetId("{permission_set_id}");
                   PermissionSetPermissionCreateDTO body = new PermissionSetPermissionCreateDTO();
                   List<PermissionSetPermissionCreateDTO.PermissionActionsEnum> listbodyPermissionActions = new
              ArrayList<>();

              listbodyPermissionActions.add(PermissionSetPermissionCreateDTO.PermissionActionsEnum.fromValue("SELE
              CT"));
                    body.withColumnName("*");
                    body.withTableName("*");
                    body.withDatabaseName("default,dataarts");

              body.withDatasourceType(PermissionSetPermissionCreateDTO.DatasourceTypeEnum.fromValue("HIVE"));
                   body.withClusterName("mrs_3x_autotest_do_not_del");
                   body.withClusterId("4367f185-79d4-41ae-afd5-54d55176aa68");
                   body.withPermissionActions(listbodyPermissionActions);

              body.withPermissionType(PermissionSetPermissionCreateDTO.PermissionTypeEnum.fromValue("ALLOW"));
                   body.withDwId("88055a9005194bdfa4377714ca166369");

<!-- PDF page 3784 -->

request.withBody(body);
                    try {
                       BatchCreateSecurityPermissionSetPermissionsResponse response =
              client.batchCreateSecurityPermissionSetPermissions(request);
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
                   request = BatchCreateSecurityPermissionSetPermissionsRequest()
                   request.permission_set_id = "{permission_set_id}"
                   listPermissionActionsbody = [
                       "SELECT"
                   ]
                   request.body = PermissionSetPermissionCreateDTO(
                       column_name="*",
                       table_name="*",
                       database_name="default,dataarts",
                       datasource_type="HIVE",
                       cluster_name="mrs_3x_autotest_do_not_del",
                       cluster_id="4367f185-79d4-41ae-afd5-54d55176aa68",
                       permission_actions=listPermissionActionsbody,
                       permission_type="ALLOW",
                       dw_id="88055a9005194bdfa4377714ca166369"
                   )
                   response = client.batch_create_security_permission_set_permissions(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)

<!-- PDF page 3785 -->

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

                request := &model.BatchCreateSecurityPermissionSetPermissionsRequest{}
                request.PermissionSetId = "{permission_set_id}"
                var listPermissionActionsbody = []model.PermissionSetPermissionCreateDtoPermissionActions{
                    model.GetPermissionSetPermissionCreateDtoPermissionActionsEnum().SELECT,
                }
                columnNamePermissionSetPermissionCreateDto:= "*"
                tableNamePermissionSetPermissionCreateDto:= "*"
                databaseNamePermissionSetPermissionCreateDto:= "default,dataarts"
                datasourceTypePermissionSetPermissionCreateDto:=
              model.GetPermissionSetPermissionCreateDtoDatasourceTypeEnum().HIVE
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
                response, err := client.BatchCreateSecurityPermissionSetPermissions(request)
                if err == nil {
                    fmt.Printf("%+v\n", response)
                } else {
                    fmt.Println(err)

<!-- PDF page 3786 -->

}
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

## 状态码
                  状态码          描述

                  200          OK

                  400          Bad Request
