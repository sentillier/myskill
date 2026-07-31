---
service: "DataArts Studio"
kind: "api"
module: "data-integration"
section: "集群管理"
operation_id: "CreateCluster"
method: "POST"
path: "/v1.1/{project_id}/clusters"
risk_level: "write"
deprecated: false
source_pages: [150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 4.1.14 创建集群 - CreateCluster

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 150 -->

## 功能介绍
              创建集群接口。

## 调用方法
              请参见如何调用API。

<!-- PDF page 151 -->

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，当前API调用无需身份策略权限。

## URI
              POST /v1.1/{project_id}/clusters

**表 4-73 路径参数**

               参数              是否必选              参数类型             描述

               project_id      是                 String           项目ID，获取方法请参见项目ID
                                                                  和账号ID。

## 请求参数

**表 4-74 请求 Header 参数**

               参数              是否必选              参数类型             描述

               X-Auth-Token    是                 String           用户Token，使用Token认证时
                                                                  必选。通过调用IAM服务的“获
                                                                  取用户Token”接口获取响应消
                                                                  息头中X-Subject-Token的值。

               X-Language      是                 String           请求语言。

**表 4-75 请求 Body 参数**

               参数              是否必选              参数类型             描述

               cluster         是                 cluster object   集群属性。

               auto_remind     否                 Boolean          选择是否开启消息通知。开启
                                                                  后，支持配置20个手机号码或
                                                                  邮箱，作业（目前仅支持表/文
                                                                  件迁移的作业）失败或EIP异常
                                                                  时会发送短信或邮件通知。

               phone_num       否                 String           接收消息通知的手机号码。

               email           否                 String           接收消息通知的邮箱。

<!-- PDF page 152 -->

**表 4-76 cluster**
               参数                是否必选       参数类型             描述

               scheduleBoot      否          String           定时开机的时间，CDM集群会
               Time                                          在每天这个时间开机。如
                                                             “00:00:00”，表示每天0点开
                                                             机。

               isScheduleBoo     否          Boolean          选择是否启用定时开关机功能。
               tOff                                          定时开关机功能和自动关机功能
                                                             不可同时开启。

               instances         否          Array of         节点列表。
                                            instance
                                            objects

               datastore         否          Datastore        集群版本信息。
                                            object

               extended_pro      否          ExtendedPro      扩展属性。
               perties                      perties object

               scheduleOffTi     否          String           定时关机的时间，定时关机时系
               me                                            统不会等待未完成的作业执行完
                                                             成。如“10:00:00”，表示每天
                                                             10点关机。

               vpcId             是          String           指定虚拟私有云ID，用于集群网
                                                             络配置。

               name              是          String           集群名称。以字母开头，只能包
                                                             含字母，数字，中划线或者下划
                                                             线，长度不能小于4个字符且不
                                                             能大于64个字符。

               sys_tags          否          Array of         企业项目信息。
                                            sys_tags
                                            objects

               isAutoOff         否          Boolean          选择是否启用自动关机功能，自
                                                             动关机功能和定时开关机功能不
                                                             可同时开启。如果选择自动关
                                                             机，则当集群中无作业运行且无
                                                             定时作业时，等待15分钟后集
                                                             群将自动关机来帮您节约成本。

**表 4-77 instance**
               参数                是否必选       参数类型             描述

               availability_zo   是          String           集群的可用分区。获取方法请参
               ne                                            见查询所有可用区。

<!-- PDF page 153 -->

参数              是否必选       参数类型            描述

               nics            是          Array of nics   网卡列表，最多两个网卡。
                                          objects

               flavorRef       是          String          实例规格：
                                                          ● a79fd5ae-1833-448a-88e8-
                                                            3ea2b913e1f6：表示
                                                            cdm.small规格，2核CPU、
                                                            4G内存的虚拟机。适合PoC
                                                            验证和开发测试。
                                                          ● fb8fe666-6734-4b11-
                                                            bc6c-43d11db3c745：表示
                                                            cdm.medium规格，4核
                                                            CPU、8G内存的虚拟机适合
                                                            单张表规模<1000万条的场
                                                            景。
                                                          ● 5ddb1071-c5d7-40e0-
                                                            a874-8a032e81a697：表示
                                                            cdm.large规格，8核CPU、
                                                            16G内存的虚拟机。适合单
                                                            张表规模≥1000万条的场
                                                            景。
                                                          ● 6ddb1072-c5d7-40e0-
                                                            a874-8a032e81a698：表示
                                                            cdm.xlarge规格，16核
                                                            CPU、32G内存的虚拟机。需
                                                            要10GE高速带宽进行TB以上
                                                            的数据量迁移时使用。

               type            是          String          节点类型，当前只有“cdm”一
                                                          种类型。

**表 4-78 nics**
               参数              是否必选       参数类型            描述

               securityGroup   是          String          安全组ID。
               Id

               net-id          是          String          子网ID。

**表 4-79 Datastore**
               参数              是否必选       参数类型            描述

               type            否          String          类型，一般为cdm。

               version         否          String          集群版本。如“2.9.3.300”。

<!-- PDF page 154 -->

**表 4-80 ExtendedProperties**
               参数               是否必选              参数类型          描述

               workSpaceId      否                 String        工作空间ID。

               resourceId       否                 String        资源ID。

               trial            否                 String        是否是试用集群：
                                                                ● true：是试用集群。
                                                                ● false：不是试用集群。

**表 4-81 sys_tags**
               参数               是否必选              参数类型          描述

               value            是                 String        企业项目ID。

               key              是                 String        该值目前固定为
                                                                “_sys_enterprise_project_id”
                                                                。

## 响应参数
              状态码：202

**表 4-82 响应 Body 参数**
               参数                   参数类型                   描述

               name                 String                 集群名称。

               id                   String                 集群ID。

               task                 Task object            任务信息。

               datastore            Datastore object       集群版本信息。

               instances            Array of               集群的节点信息。
                                    ClusterInstance
                                    objects

**表 4-83 Task**
               参数                   参数类型                   描述

               id                   String                 任务ID。

               name                 String                 任务名称。

<!-- PDF page 155 -->

**表 4-84 Datastore**
                  参数                        参数类型                      描述

                  type                      String                    类型，一般为cdm。

                  version                   String                    集群版本。如“2.9.3.300”。

**表 4-85 ClusterInstance**
                  参数                        参数类型                      描述

                  id                        String                    节点的虚拟机ID。

                  name                      String                    节点的虚拟机名称。

                  type                      String                    节点类型，只支持一种类型“cdm”。

                  shard_id                  String                    分片ID。

## 请求示例
              创建一个1.8.10版本，集群名为cdm-ab82的CDM集群。
              POST /v1.1/1551c7f6c808414d8e9f3c514a170f2e/clusters

              {
                  "cluster" : {
                    "scheduleBootTime" : "",
                    "isScheduleBootOff" : false,
                    "instances" : [ {
                      "availability_zone" : "xx-xxx",
                      "nics" : [ {
                        "securityGroupId" : "c37852d2-2d12-41cb-af47-65c80e995c80",
                        "net-id" : "2d120298-6130-44d4-a438-454912fff901"
                      } ],
                      "flavorRef" : "5ddb1071-c5d7-40e0-a874-8a032e81a697",
                      "type" : "cdm"
                    } ],
                    "datastore" : {
                      "type" : "cdm",
                      "version" : "1.8.10"
                    },
                    "scheduleOffTime" : "",
                    "vpcId" : "67c06084-2212-4242-bcd4-d2144c2385a9",
                    "name" : "cdm-ab82",
                    "sys_tags" : [ {
                      "value" : "1ce45885-4033-40d2-bdde-d4dbaceb387d",
                      "key" : "_sys_enterprise_project_id"
                    } ],
                    "isAutoOff" : false
                  },
                  "auto_remind" : false,
                  "phone_num" : "",
                  "email" : ""
              }

## 响应示例
              状态码：202

<!-- PDF page 156 -->

Accepted。
              {
                  "id" : "befc862c-9286-46a0-a1d6-300d98b63aad",
                  "name" : "cdm-4ef213",
                  "task" : {
                    "id" : "2c9080047f1b1185017f1ef6ad0500ac",
                    "name" : "rdsCreateBackupJob"
                  },
                  "datastore" : {
                    "type" : "cdm",
                    "version" : "2.9.1.100"
                  },
                  "instances" : [ {
                    "id" : "b2672e7d-2faf-423f-96bb-0664cd743cfd",
                    "name" : "cdm-4ef213-cdm-dn-1-1",
                    "type" : "cdm",
                    "shard_id" : "dn-1"
                  }]
              }

SDK 代码示例
              SDK代码示例如下。

## Java
              创建一个1.8.10版本，集群名为cdm-ab82的CDM集群。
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

              public class CreateClusterSolution {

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
                     CreateClusterRequest request = new CreateClusterRequest();
                     CdmCreateClusterReq body = new CdmCreateClusterReq();
                     List<SysTags> listClusterSysTags = new ArrayList<>();

<!-- PDF page 157 -->

listClusterSysTags.add(
                          new SysTags()
                             .withValue("1ce45885-4033-40d2-bdde-d4dbaceb387d")
                             .withKey("_sys_enterprise_project_id")
                      );
                      Datastore datastoreCluster = new Datastore();
                      datastoreCluster.withType("cdm")
                          .withVersion("1.8.10");
                      List<Nics> listInstancesNics = new ArrayList<>();
                      listInstancesNics.add(
                          new Nics()
                             .withSecurityGroupId("c37852d2-2d12-41cb-af47-65c80e995c80")
                             .withNetId("2d120298-6130-44d4-a438-454912fff901")
                      );
                      List<Instance> listClusterInstances = new ArrayList<>();
                      listClusterInstances.add(
                          new Instance()
                             .withAvailabilityZone("xx-xxx")
                             .withNics(listInstancesNics)
                             .withFlavorRef("5ddb1071-c5d7-40e0-a874-8a032e81a697")
                             .withType("cdm")
                      );
                      CdmCreateClusterReqCluster clusterbody = new CdmCreateClusterReqCluster();
                      clusterbody.withScheduleBootTime("")
                          .withIsScheduleBootOff(false)
                          .withInstances(listClusterInstances)
                          .withDatastore(datastoreCluster)
                          .withScheduleOffTime("")
                          .withVpcId("67c06084-2212-4242-bcd4-d2144c2385a9")
                          .withName("cdm-ab82")
                          .withSysTags(listClusterSysTags)
                          .withIsAutoOff(false);
                      body.withEmail("");
                      body.withPhoneNum("");
                      body.withAutoRemind(false);
                      body.withCluster(clusterbody);
                      request.withBody(body);
                      try {
                          CreateClusterResponse response = client.createCluster(request);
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
              创建一个1.8.10版本，集群名为cdm-ab82的CDM集群。
              # coding: utf-8

              import os
              from huaweicloudsdkcore.auth.credentials import BasicCredentials
              from huaweicloudsdkcdm.v1.region.cdm_region import CdmRegion
              from huaweicloudsdkcore.exceptions import exceptions
              from huaweicloudsdkcdm.v1 import *

              if __name__ == "__main__":
                  # The AK and SK used for authentication are hard-coded or stored in plaintext, which has great security
              risks. It is recommended that the AK and SK be stored in ciphertext in configuration files or environment

<!-- PDF page 158 -->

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
                   request = CreateClusterRequest()
                   listSysTagsCluster = [
                       SysTags(
                          value="1ce45885-4033-40d2-bdde-d4dbaceb387d",
                          key="_sys_enterprise_project_id"
                       )
                   ]
                   datastoreCluster = Datastore(
                       type="cdm",
                       version="1.8.10"
                   )
                   listNicsInstances = [
                       Nics(
                          security_group_id="c37852d2-2d12-41cb-af47-65c80e995c80",
                          net_id="2d120298-6130-44d4-a438-454912fff901"
                       )
                   ]
                   listInstancesCluster = [
                       Instance(
                          availability_zone="xx-xxx",
                          nics=listNicsInstances,
                          flavor_ref="5ddb1071-c5d7-40e0-a874-8a032e81a697",
                          type="cdm"
                       )
                   ]
                   clusterbody = CdmCreateClusterReqCluster(
                       schedule_boot_time="",
                       is_schedule_boot_off=False,
                       instances=listInstancesCluster,
                       datastore=datastoreCluster,
                       schedule_off_time="",
                       vpc_id="67c06084-2212-4242-bcd4-d2144c2385a9",
                       name="cdm-ab82",
                       sys_tags=listSysTagsCluster,
                       is_auto_off=False
                   )
                   request.body = CdmCreateClusterReq(
                       email="",
                       phone_num="",
                       auto_remind=False,
                       cluster=clusterbody
                   )
                   response = client.create_cluster(request)
                   print(response)
                except exceptions.ClientRequestException as e:
                   print(e.status_code)
                   print(e.request_id)
                   print(e.error_code)
                   print(e.error_msg)

## Go
              创建一个1.8.10版本，集群名为cdm-ab82的CDM集群。

<!-- PDF page 159 -->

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
                   SafeBuild()

                if err != nil {
                    fmt.Println(err)
                    return
                }

                client := cdm.NewCdmClient(hcClient)

                request := &model.CreateClusterRequest{}
                var listSysTagsCluster = []model.SysTags{
                   {
                       Value: "1ce45885-4033-40d2-bdde-d4dbaceb387d",
                       Key: "_sys_enterprise_project_id",
                   },
                }
                typeDatastore:= "cdm"
                versionDatastore:= "1.8.10"
                datastoreCluster := &model.Datastore{
                   Type: &typeDatastore,
                   Version: &versionDatastore,
                }
                var listNicsInstances = []model.Nics{
                   {
                       SecurityGroupId: "c37852d2-2d12-41cb-af47-65c80e995c80",
                       NetId: "2d120298-6130-44d4-a438-454912fff901",
                   },
                }
                var listInstancesCluster = []model.Instance{
                   {
                       AvailabilityZone: "xx-xxx",
                       Nics: listNicsInstances,
                       FlavorRef: "5ddb1071-c5d7-40e0-a874-8a032e81a697",
                       Type: "cdm",

<!-- PDF page 160 -->

},
                  }
                  scheduleBootTimeCluster:= ""
                  isScheduleBootOffCluster:= false
                  scheduleOffTimeCluster:= ""
                  isAutoOffCluster:= false
                  clusterbody := &model.CdmCreateClusterReqCluster{
                      ScheduleBootTime: &scheduleBootTimeCluster,
                      IsScheduleBootOff: &isScheduleBootOffCluster,
                      Instances: &listInstancesCluster,
                      Datastore: datastoreCluster,
                      ScheduleOffTime: &scheduleOffTimeCluster,
                      VpcId: "67c06084-2212-4242-bcd4-d2144c2385a9",
                      Name: "cdm-ab82",
                      SysTags: &listSysTagsCluster,
                      IsAutoOff: &isAutoOffCluster,
                  }
                  emailCdmCreateClusterReq:= ""
                  phoneNumCdmCreateClusterReq:= ""
                  autoRemindCdmCreateClusterReq:= false
                  request.Body = &model.CdmCreateClusterReq{
                      Email: &emailCdmCreateClusterReq,
                      PhoneNum: &phoneNumCdmCreateClusterReq,
                      AutoRemind: &autoRemindCdmCreateClusterReq,
                      Cluster: clusterbody,
                  }
                  response, err := client.CreateCluster(request)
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

                  202          Accepted。

                  400          请求错误。

                  401          鉴权失败。

                  403          没有操作权限。

                  404          找不到资源。

                  500          服务内部接口异常。

                  503          服务不可用。

## 错误码
              请参见错误码。
