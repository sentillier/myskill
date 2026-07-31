---
service: "DataArts Studio"
kind: "api"
module: "data-security"
section: "数据权限查询接口"
operation_id: "ListSecurityRoleActions"
method: "POST"
path: "/v1/{project_id}/security/permission-sets/datasource/role/batch-actions"
risk_level: "read"
deprecated: false
source_pages: [3916, 3917, 3918, 3919, 3920, 3921]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 12.4.1 查询角色对一组库、表的可配置操作权限信息 - ListSecurityRoleActions

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 3916 -->

## 功能介绍
              查询角色对一组库、表的可配置操作权限信息。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1/{project_id}/security/permission-sets/datasource/role/batch-actions

**表 12-191 路径参数**
               参数              是否必选            参数类型             描述

               project_id      是               String           项目ID，获取方法请参见项目ID
                                                                和账号ID。

## 请求参数

**表 12-192 请求 Header 参数**
               参数              是否必选            参数类型             描述

               workspace       是               String           工作空间ID，获取方法请参见实
                                                                例ID和工作空间ID。

               X-Auth-Token    是               String           IAM Token，通过调用IAM服务
                                                                获取用户Token接口获取（响应
                                                                消息头中X-Subject-Token的
                                                                值）使用Token认证时必选。

<!-- PDF page 3917 -->

**表 12-193 请求 Body 参数**
               参数              是否必选             参数类型            描述

               parent_permis   是                String          父权限集id。
               sion_set_id

               cluster_id      是                String          集群id。

               datasource_ty   是                String          数据源类型, HIVE
               pe

               database_na     是                Array of        目前批量授权只支持单库下的多
               mes                              strings         表授权，或同一集群下的多库授
                                                                权，区分这两类可通过 传参中
                                                                tables是否为空来判断。

               schemas         否                Array of        dws权限涉及 schema，预留字
                                                strings         段，在做DWS批量授权时应保
                                                                持单schema下的批量授权，或
                                                                者对单库下schema批量授权。

               table_names     否                Array of        数据表列表。
                                                strings

               column_name     否                Array of        数据字段列表。
               s                                strings

## 响应参数
              状态码：200

**表 12-194 响应 Body 参数**
               参数                  参数类型                    描述

               permission_action   Array of strings        权限操作列表。
               s

              状态码：400

**表 12-195 响应 Body 参数**
               参数                  参数类型                    描述

               error_code          String                  错误码。

               error_msg           String                  错误描述。

<!-- PDF page 3918 -->

## 请求示例
              /v1/0833a5737480d53b2f25c010dc1a7b88/security/permission-sets/datasource/role/batch-actions

              {
                  "parent_permission_set_id" : "24dd53c92ddbb12fe762f9d9d42a031a",
                  "cluster_id" : "dc425074-26b3-479c-9e2f-b103c0cdd90f",
                  "datasource_type" : "HIVE",
                  "database_names" : [ "default" ],
                  "table_names" : [ "auto_test_qwaw" ],
                  "column_names" : [ ]
              }

## 响应示例
              状态码：200
              OK
              {
                "permission_actions" : [ "ALL", "SELECT", "UPDATE", "CREATE", "DROP", "ALTER", "INDEX", "READ",
              "WRITE" ]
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

              public class ListSecurityRoleActionsSolution {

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
                     ListSecurityRoleActionsRequest request = new ListSecurityRoleActionsRequest();
                     RoleActionQueryDTO body = new RoleActionQueryDTO();

<!-- PDF page 3919 -->

List<String> listbodyTableNames = new ArrayList<>();
                      listbodyTableNames.add("auto_test_qwaw");
                      List<String> listbodyDatabaseNames = new ArrayList<>();
                      listbodyDatabaseNames.add("default");
                      body.withTableNames(listbodyTableNames);
                      body.withDatabaseNames(listbodyDatabaseNames);
                      body.withDatasourceType(RoleActionQueryDTO.DatasourceTypeEnum.fromValue("HIVE"));
                      body.withClusterId("dc425074-26b3-479c-9e2f-b103c0cdd90f");
                      body.withParentPermissionSetId("24dd53c92ddbb12fe762f9d9d42a031a");
                      request.withBody(body);
                      try {
                          ListSecurityRoleActionsResponse response = client.listSecurityRoleActions(request);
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
                     request = ListSecurityRoleActionsRequest()
                     listTableNamesbody = [
                         "auto_test_qwaw"
                     ]
                     listDatabaseNamesbody = [
                         "default"
                     ]
                     request.body = RoleActionQueryDTO(
                         table_names=listTableNamesbody,
                         database_names=listDatabaseNamesbody,
                         datasource_type="HIVE",
                         cluster_id="dc425074-26b3-479c-9e2f-b103c0cdd90f",
                         parent_permission_set_id="24dd53c92ddbb12fe762f9d9d42a031a"
                     )

<!-- PDF page 3920 -->

response = client.list_security_role_actions(request)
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

                  request := &model.ListSecurityRoleActionsRequest{}
                  var listTableNamesbody = []string{
                      "auto_test_qwaw",
                  }
                  var listDatabaseNamesbody = []string{
                      "default",
                  }
                  request.Body = &model.RoleActionQueryDto{
                      TableNames: &listTableNamesbody,
                      DatabaseNames: listDatabaseNamesbody,
                      DatasourceType: model.GetRoleActionQueryDtoDatasourceTypeEnum().HIVE,
                      ClusterId: "dc425074-26b3-479c-9e2f-b103c0cdd90f",
                      ParentPermissionSetId: "24dd53c92ddbb12fe762f9d9d42a031a",
                  }
                  response, err := client.ListSecurityRoleActions(request)
                  if err == nil {
                      fmt.Printf("%+v\n", response)
                  } else {
                      fmt.Println(err)
                  }
              }

## 更多
              更多编程语言的SDK代码示例，请参见API Explorer的代码示例页签，可生成自动对应
              的SDK代码示例。

<!-- PDF page 3921 -->

## 状态码
               状态码          描述

               200          OK

               400          Bad Request
