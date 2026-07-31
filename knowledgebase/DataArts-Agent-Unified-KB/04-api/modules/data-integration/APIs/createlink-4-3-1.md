---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "连接管理"
operation_id: "CreateLink"
method: "POST"
path: "/v1.1/{project_id}/clusters/{cluster_id}/cdm/link"
risk_level: "write"
deprecated: false
source_pages: [260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.3.1 创建连接 - CreateLink

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 260 -->

## 功能介绍
              创建连接接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●      如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●      如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1.1/{project_id}/clusters/{cluster_id}/cdm/link

<!-- PDF page 261 -->

**表 4-167 路径参数**

               参数              是否必选       参数类型             描述

               project_id      是          String           项目ID，获取方法请参见项目ID
                                                           和账号ID。

               cluster_id      是          String           集群ID，获取方法请参见获取集
                                                           群列表。

**表 4-168 Query 参数**

               参数              是否必选       参数类型             描述

               validate        否          String           是否只执行参数校验。为
                                                           “true”时，此API仅校验参数
                                                           是否正确，不创建连接。为
                                                           “false”时，会校验并创建连
                                                           接。

## 请求参数

**表 4-169 请求 Header 参数**

               参数              是否必选       参数类型             描述

               X-Auth-Token    是          String           用户Token，使用Token认证时
                                                           必选。通过调用IAM服务的“获
                                                           取用户Token”接口获取响应消
                                                           息头中X-Subject-Token的值。

**表 4-170 请求 Body 参数**

               参数              是否必选       参数类型             描述

               links           是          Array of links   连接列表。
                                          objects

**表 4-171 links**

               参数              是否必选       参数类型             描述

               link-config-    是          link-config-     连接参数配置。
               values                     values object

               creation-user   否          String           创建连接的用户。

<!-- PDF page 262 -->

参数              是否必选        参数类型             描述

               name            是           String           连接名称。只能包含数字、字
                                                            母、中划线、下划线，且首字符
                                                            不能是中划线，长度不能超过
                                                            240个字符。

               id              否           Integer          连接ID。

               creation-date   否           Long             创建连接的时间，单位：毫秒。

               connector-      是           String           连接器名称，对应的连接参数如
               name                                         下：generic-jdbc-connector：
                                                            关系数据库连接。obs-
                                                            connector：OBS连接。hdfs-
                                                            connector：HDFS连接。hbase-
                                                            connector：HBase连接、
                                                            CloudTable连接。hive-
                                                            connector：Hive连接。ftp-
                                                            connector/sftp-connector：
                                                            FTP/SFTP连接。mongodb-
                                                            connector：MongoDB连接。
                                                            redis-connector：Redis/DCS连
                                                            接。kafka-connector：Kafka连
                                                            接。dis-connector：DIS连接。
                                                            elasticsearch-connector：
                                                            Elasticsearch/云搜索服务连
                                                            接。dli-connector：DLI连接。
                                                            http-connector：HTTP/HTTPS
                                                            连接，该连接暂无连接参数。
                                                            dms-kafka-connector：
                                                            DMSKafka连接。

               update-date     否           Long             更新连接的时间。

               enabled         否           Boolean          是否激活连接，默认为
                                                            “true”。

               update-user     否           String           更新连接的用户。

**表 4-172 link-config-values**
               参数              是否必选        参数类型             描述

               configs         是           Array of         连接配置参数数据结构。
                                           configs
                                           objects

               extended-       否           extended-        扩展配置。扩展配置暂不对外开
               configs                     configs object   放，用户无需填写。

               validators      否           Array of         校验器。校验器配置暂不对外开
                                           strings          放，用户无需填写

<!-- PDF page 263 -->

**表 4-173 configs**
               参数               是否必选       参数类型            描述

               inputs           是          Array of        输入参数列表，列表中的每个参
                                           Input objects   数为“name,value”结构。在
                                                           “from-config-values”数据结
                                                           构中，不同的源连接类型有不同
                                                           的“inputs”参数列表，请参见
                                                           源端作业参数说明下的章节。在
                                                           “to-config-values”数据结构
                                                           中，不同的目的连接类型有不同
                                                           的“inputs”参数列表，请参见
                                                           目的端作业参数说明下面的子章
                                                           节。在“driver-config-values”
                                                           数据结构中，“inputs”具体参
                                                           数请参见作业任务参数说明。

               name             是          String          配置名称：源端作业的配置名称
                                                           为“fromJobConfig”。目的端
                                                           作业的配置名称为
                                                           “toJobConfig”，连接的配置
                                                           名称固定为“linkConfig”。

               id               否          Integer         配置ID，由系统生成，用户无需
                                                           填写。

               type             否          String          配置类型，由系统生成，用户无
                                                           需填写。值为LINK或者JOB，如
                                                           果是连接管理API，则为LINK；
                                                           如果是作业管理API，则为
                                                           JOB。

<!-- PDF page 264 -->

**表 4-174 Input**
               参数             是否必选         参数类型          描述

               name           是            String        参数名:
                                                         ● 如果是连接管理API，则以
                                                           “linkConfig.”开头，对于
                                                           不同连接类型有不同的参
                                                           数，具体可参见连接参数说
                                                           明下相应连接的参数说明。
                                                         ● 如果是作业管理API，对于源
                                                           端连接参数，则以
                                                           “fromJobConfig.”开头，
                                                           具体可参见源端作业参数说
                                                           明下相应的源端参数说明；
                                                           对于目的端连接参数，则以
                                                           “toJobConfig.”开头，具体
                                                           可参见目的端作业参数说明
                                                           下相应的目的端参数说明；
                                                           对于作业任务参数，请参见
                                                           作业任务参数说明下相应的
                                                           任务参数说明。

               value          是            Object        参数值，参数名对应的值，必须
                                                         填写为字符串。

               type           否            String        值类型，如STRING、
                                                         INTEGER，由系统设定，用户无
                                                         需填写。

**表 4-175 extended-configs**
               参数             是否必选         参数类型          描述

               name           否            String        配置名称。

               value          否            String        配置值。

## 响应参数
              状态码：200

**表 4-176 响应 Body 参数**
               参数                 参数类型              描述

               name               String            连接名称。

<!-- PDF page 265 -->

参数                  参数类型               描述

               validation-result   Array of           校验连接结果列表。如果创建连接失
                                   validationResult   败，将返回失败原因。如果创建连接成
                                   objects            功，返回空对象列表。

**表 4-177 validationResult**

               参数                  参数类型               描述

               linkConfig          Array of           创建或更新连接校验结果。
                                   validationLinkCo
                                   nfig objects

**表 4-178 validationLinkConfig**

               参数                  参数类型               描述

               message             String             错误描述。

               status              String             错误级别，如：ERROR、WARNING。

              状态码：400

**表 4-179 响应 Body 参数**

               参数                  参数类型               描述

               code                String             返回编码。

               errCode             String             错误码。

               message             String             报错信息。

               externalMessage     String             附加信息。

              状态码：500

**表 4-180 响应 Body 参数**

               参数                  参数类型               描述

               message             String             错误描述。

               status              String             错误级别，如：ERROR、WARNING。

<!-- PDF page 266 -->

## 请求示例
              创建一个名为mysql_link的数据连接。
              POST /v1.1/1551c7f6c808414d8e9f3c514a170f2e/clusters/6ec9a0a4-76be-4262-8697-e7af1fac7920/cdm/link

              {
                  "links" : [ {
                    "link-config-values" : {
                      "configs" : [ {
                       "inputs" : [ {
                         "name" : "linkConfig.databaseType",
                         "value" : "MYSQL"
                       }, {
                         "name" : "linkConfig.host",
                         "value" : "100.94.8.163"
                       }, {
                         "name" : "linkConfig.port",
                         "value" : "3306"
                       }, {
                         "name" : "linkConfig.database",
                         "value" : "DB_name"
                       }, {
                         "name" : "linkConfig.username",
                         "value" : "username"
                       }, {
                         "name" : "linkConfig.password",
                         "value" : "DB_password"
                       }, {
                         "name" : "linkConfig.fetchSize",
                         "value" : "100000"
                       }, {
                         "name" : "linkConfig.usingNative",
                         "value" : "false"
                       } ],
                       "name" : "linkConfig"
                      }]
                    },
                    "name" : "mysql_link",
                    "creation-date" : 1496654788622,
                    "connector-name" : "generic-jdbc-connector",
                    "update-date" : 1496654788622,
                    "enabled" : true
                  }]
              }

## 响应示例
              状态码：200

              OK。
              {
                  "name" : "rdb_link",
                  "validation-result" : [ { } ]
              }

              状态码：400

              请求错误。
              {
                  "code" : "Cdm.0315",
                  "errCode" : "Cdm.0315",
                  "message" : "Link name [ftp_link] already exist or created by other user.",
                  "externalMessage" : "Link name [ftp_link] already exist or created by other user."
              }

<!-- PDF page 267 -->

状态码：500
              服务内部错误，具体返回错误码请参考错误码。
              {
                "validation-result" : [ {
                 "linkConfig" : [ {
                   "message" : "Can''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''t connect to the database with given credentials: The
              authentication type 12 is not supported. Check that you have configured the pg_hba.conf file to include the
              client''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''s IP address or subnet, and that it is using an authentication scheme
              supported by the driver.",
                   "status" : "ERROR"
                 }]
                }]
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              创建一个名为mysql_link的数据连接。
              package com.huaweicloud.sdk.test;

              import com.huaweicloud.sdk.core.auth.ICredential;
              import com.huaweicloud.sdk.core.auth.BasicCredentials;
              import com.huaweicloud.sdk.core.exception.ConnectionException;
              import com.huaweicloud.sdk.core.exception.RequestTimeoutException;
              import com.huaweicloud.sdk.core.exception.ServiceResponseException;
              import com.huaweicloud.sdk.cdm.v1.region.CdmRegion;
              import com.huaweicloud.sdk.cdm.v1.*;
              import com.huaweicloud.sdk.cdm.v1.model.*;

              import java.util.List;
              import java.util.ArrayList;

              public class CreateLinkSolution {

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

                     CdmClient client = CdmClient.newBuilder()
                           .withCredential(auth)
                           .withRegion(CdmRegion.valueOf("<YOUR REGION>"))
                           .build();
                     CreateLinkRequest request = new CreateLinkRequest();
                     request.withClusterId("{cluster_id}");
                     CdmCreateAndUpdateLinkReq body = new CdmCreateAndUpdateLinkReq();
                     List<Input> listConfigsInputs = new ArrayList<>();
                     listConfigsInputs.add(
                         new Input()
                           .withName("linkConfig.databaseType")
                           .withValue("MYSQL")

<!-- PDF page 268 -->

);
                 listConfigsInputs.add(
                     new Input()
                        .withName("linkConfig.host")
                        .withValue("100.94.8.163")
                 );
                 listConfigsInputs.add(
                     new Input()
                        .withName("linkConfig.port")
                        .withValue("3306")
                 );
                 listConfigsInputs.add(
                     new Input()
                        .withName("linkConfig.database")
                        .withValue("DB_name")
                 );
                 listConfigsInputs.add(
                     new Input()
                        .withName("linkConfig.username")
                        .withValue("username")
                 );
                 listConfigsInputs.add(
                     new Input()
                        .withName("linkConfig.password")
                        .withValue("DB_password")
                 );
                 listConfigsInputs.add(
                     new Input()
                        .withName("linkConfig.fetchSize")
                        .withValue("100000")
                 );
                 listConfigsInputs.add(
                     new Input()
                        .withName("linkConfig.usingNative")
                        .withValue("false")
                 );
                 List<Configs> listLinkConfigValuesConfigs = new ArrayList<>();
                 listLinkConfigValuesConfigs.add(
                     new Configs()
                        .withInputs(listConfigsInputs)
                        .withName("linkConfig")
                 );
                 LinksLinkconfigvalues linkConfigValuesLinks = new LinksLinkconfigvalues();
                 linkConfigValuesLinks.withConfigs(listLinkConfigValuesConfigs);
                 List<Links> listbodyLinks = new ArrayList<>();
                 listbodyLinks.add(
                     new Links()
                        .withLinkConfigValues(linkConfigValuesLinks)
                        .withName("mysql_link")
                        .withCreationDate(1496654788622L)
                        .withConnectorName("generic-jdbc-connector")
                        .withUpdateDate(1496654788622L)
                        .withEnabled(true)
                 );
                 body.withLinks(listbodyLinks);
                 request.withBody(body);
                 try {
                     CreateLinkResponse response = client.createLink(request);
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

<!-- PDF page 269 -->

}
                  }
              }

## Python
              创建一个名为mysql_link的数据连接。
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkcdm.v1.region.cdm_region import CdmRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkcdm.v1 import *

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

                  client = CdmClient.new_builder() \
                     .with_credentials(credentials) \
                     .with_region(CdmRegion.value_of("<YOUR REGION>")) \
                     .build()

                  try:
                     request = CreateLinkRequest()
                     request.cluster_id = "{cluster_id}"
                     listInputsConfigs = [
                         Input(
                            name="linkConfig.databaseType",
                            value="MYSQL"
                         ),
                         Input(
                            name="linkConfig.host",
                            value="100.94.8.163"
                         ),
                         Input(
                            name="linkConfig.port",
                            value="3306"
                         ),
                         Input(
                            name="linkConfig.database",
                            value="DB_name"
                         ),
                         Input(
                            name="linkConfig.username",
                            value="username"
                         ),
                         Input(
                            name="linkConfig.password",
                            value="DB_password"
                         ),
                         Input(
                            name="linkConfig.fetchSize",
                            value="100000"
                         ),
                         Input(
                            name="linkConfig.usingNative",
                            value="false"
                         )

<!-- PDF page 270 -->

]
                   listConfigsLinkConfigValues = [
                       Configs(
                          inputs=listInputsConfigs,
                          name="linkConfig"
                       )
                   ]
                   linkConfigValuesLinks = LinksLinkconfigvalues(
                       configs=listConfigsLinkConfigValues
                   )
                   listLinksbody = [
                       Links(
                          link_config_values=linkConfigValuesLinks,
                          name="mysql_link",
                          creation_date=1496654788622,
                          connector_name="generic-jdbc-connector",
                          update_date=1496654788622,
                          enabled=True
                       )
                   ]
                   request.body = CdmCreateAndUpdateLinkReq(
                       links=listLinksbody
                   )
                   response = client.create_link(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              创建一个名为mysql_link的数据连接。
              package main

              import (
                "fmt"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/core/auth/basic"
                cdm "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1"
                "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/model"
                region "github.com/huaweicloud/huaweicloud-sdk-go-v3/services/cdm/v1/region"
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

                hcClient, err := cdm.CdmClientBuilder().
                   WithRegion(region.ValueOf("<YOUR REGION>")).
                   WithCredential(auth).

<!-- PDF page 271 -->

SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

                client := cdm.NewCdmClient(hcClient)

                request := &model.CreateLinkRequest{}
                request.ClusterId = "{cluster_id}"
                valueInputs:= "MYSQL"
                var valueInputsInterface interface{} = valueInputs
                valueInputs1:= "100.94.8.163"
                var valueInputsInterface1 interface{} = valueInputs1
                valueInputs2:= "3306"
                var valueInputsInterface2 interface{} = valueInputs2
                valueInputs3:= "DB_name"
                var valueInputsInterface3 interface{} = valueInputs3
                valueInputs4:= "username"
                var valueInputsInterface4 interface{} = valueInputs4
                valueInputs5:= "DB_password"
                var valueInputsInterface5 interface{} = valueInputs5
                valueInputs6:= "100000"
                var valueInputsInterface6 interface{} = valueInputs6
                valueInputs7:= "false"
                var valueInputsInterface7 interface{} = valueInputs7
                var listInputsConfigs = []model.Input{
                   {
                       Name: "linkConfig.databaseType",
                       Value: &valueInputsInterface,
                   },
                   {
                       Name: "linkConfig.host",
                       Value: &valueInputsInterface1,
                   },
                   {
                       Name: "linkConfig.port",
                       Value: &valueInputsInterface2,
                   },
                   {
                       Name: "linkConfig.database",
                       Value: &valueInputsInterface3,
                   },
                   {
                       Name: "linkConfig.username",
                       Value: &valueInputsInterface4,
                   },
                   {
                       Name: "linkConfig.password",
                       Value: &valueInputsInterface5,
                   },
                   {
                       Name: "linkConfig.fetchSize",
                       Value: &valueInputsInterface6,
                   },
                   {
                       Name: "linkConfig.usingNative",
                       Value: &valueInputsInterface7,
                   },
                }
                var listConfigsLinkConfigValues = []model.Configs{
                   {
                       Inputs: listInputsConfigs,
                       Name: "linkConfig",
                   },
                }
                linkConfigValuesLinks := &model.LinksLinkconfigvalues{

<!-- PDF page 272 -->

Configs: listConfigsLinkConfigValues,
                  }
                  creationDateLinks:= int64(1496654788622)
                  updateDateLinks:= int64(1496654788622)
                  enabledLinks:= true
                  var listLinksbody = []model.Links{
                      {
                         LinkConfigValues: linkConfigValuesLinks,
                         Name: "mysql_link",
                         CreationDate: &creationDateLinks,
                         ConnectorName: "generic-jdbc-connector",
                         UpdateDate: &updateDateLinks,
                         Enabled: &enabledLinks,
                      },
                  }
                  request.Body = &model.CdmCreateAndUpdateLinkReq{
                      Links: listLinksbody,
                  }
                  response, err := client.CreateLink(request)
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
                  状态码          描述

                  200          OK。

                  400          请求错误。

                  401          鉴权失败。

                  403          没有操作权限。

                  404          找不到资源。

                  500          服务内部错误，具体返回错误码请参考错误码。

                  503          服务不可用。

## 错误码
              请参见错误码。
