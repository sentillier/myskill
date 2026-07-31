---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "实例管理"
operation_id: "ListDataArtsStudioInstances"
method: "GET"
path: "/v1/{project_id}/instances"
risk_level: "read"
deprecated: false
source_pages: [747, 748, 749, 750, 751, 752, 753]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.4.1 获取实例列表 - ListDataArtsStudioInstances

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 747 -->

## 功能介绍
              获取实例列表。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，需具备如下身份策略权限。
                     授权项           访问      资源类型       条件键        别名           依赖的授权
                                   级别      （*为必                               项
                                           须）

                     DataArtsSt    List    instance   -          dgc:worksp   -
                     udio:instan           *                     ace:list
                     ce:list

## URI
              GET /v1/{project_id}/instances

**表 7-79 路径参数**
               参数                  是否必选          参数类型       描述

               project_id          是             String     项目ID，获取方法请参见项目ID
                                                            和账号ID。

<!-- PDF page 748 -->

**表 7-80 Query 参数**

               参数              是否必选          参数类型           描述

               limit           否             Integer        每次查询的数据连接条数的限制
                                                            量，默认20。

               offset          否             Integer        每次查询的数据连接条数的分页
                                                            页码，默认0。

## 请求参数

**表 7-81 请求 Header 参数**

               参数              是否必选          参数类型           描述

               X-Auth-Token    是             String         用户Token，使用Token认证时
                                                            必选。通过调用IAM服务的“获
                                                            取用户Token”接口获取响应消
                                                            息头中X-Subject-Token的值。

## 响应参数
              状态码：200

**表 7-82 响应 Body 参数**

               参数                  参数类型                描述

               billing_check       Boolean             是否需要账单。

               count               Integer             返回记录总数。

               commodity_orders    Array of            返回实例列表。
                                   ApigCommodity
                                   Order objects

**表 7-83 ApigCommodityOrder**

               参数                  参数类型                描述

               project_id          String              实例所属项目ID，获取方法请参见项目
                                                       ID和账号ID。

               order_id            String              CBC订单id。

               region_id           String              通过调用IAM服务的“查询区域列表”接
                                                       口获取响应消息中的区域ID。

<!-- PDF page 749 -->

参数                  参数类型       描述

               resource_id         String     实例id。

               resource_name       String     实例名称。

               subscription_id     String     CBC订购id。

               resource_type       String     资源类型，hws.resource.type.dayu。

               resource_spec_cod   String     产品规格编码(即实例类型编码)，例如
               e                              dayu.starter，dayu.basic，
                                              dayu.advanced等。可通过查询其他实例
                                              信息进行获取。

               product_id          String     CBC产品id，未安装CBC的环境无需这个
                                              值。

               order_type          String     订单类型标识符。

               charge_type         String     支付选项，留空。

               is_auto_renew       Integer    自动续费标识，当前实例为按需支付时
                                              必填，0代表不续费，1代表自动续费。

               status              Integer    实例状态，1未生效2生效中3已删除=退
                                              订4保留期=冻结5宽限期6删除中。

               vpc_id              String     虚拟私有云id，可在当前虚拟私有云列表
                                              中获取。

               security_group_id   String     安全组id，可在当前安全组列表中获取。

               eps_id              String     企业项目ID，获取方法请参见项目ID和
                                              账号ID。

               effective_time      Number     生效时间点，包周期实例有效。

               expire_days         String     过期时间天数，包周期实例有效。

               expire_time         Number     过期时间点，包周期有效。

               lock_check_endpoi   String     CBC锁定节点域名。
               nt

               create_user         String     创建用户。

               create_time         Number     创建时间点。

               domain_id           String     用户domain id。

               is_trial_order      Integer    是否试用订单。

               work_space_mode     String     工作空间模式说明。

              状态码：400

<!-- PDF page 750 -->

**表 7-84 响应 Body 参数**
                  参数                       参数类型                    描述

                  error_msg                String                  返回的错误信息。

                  error_code               String                  返回的错误码。

              状态码：500

**表 7-85 响应 Body 参数**
                  参数                       参数类型                    描述

                  error_msg                String                  返回的错误信息。

                  error_code               String                  返回的错误码。

## 请求示例
              无

## 响应示例
              状态码：200
              Success，返回DataArtsStudio实例列表。
              {
                  "count" : 1,
                  "billing_check" : true,
                  "commodity_orders" : [ {
                   "status" : 2,
                   "availability_zone" : "xxxxxx",
                   "vpc_id" : "f35aee01-c4a3-47c1-8d92-9df430537de4",
                   "project_id" : "62099355b894428e8916573ae635f1f9",
                   "region_id" : "xxxxxx",
                   "order_id" : "CS2006221939HG86T",
                   "resource_id" : "117962bba58643d9b1a873e3cb3b2311",
                   "resource_name" : "DAYU-default",
                   "subscription_id" : "01154-95000037-0",
                   "resource_type" : "hws.resource.type.dayu",
                   "resource_spec_code" : "dayu.advanced",
                   "order_type" : "PERIOD",
                   "product_id" : "00301-496008-0--0",
                   "is_auto_renew" : 1,
                   "effective_time" : 1578469113000,
                   "expire_time" : 1686239999000,
                   "expire_days" : "1015",
                   "create_user" : "user_example",
                   "create_date" : 1578469080295,
                   "domain_id" : "61c2cde19d9c47cfb2123d4c8ec0d1e8",
                   "is_trial_order" : 0,
                   "eps_id" : "0",
                   "security_group_id" : "560a3642-ddb1-4e93-a4bb-e484ae975127",
                   "net_id" : "2fe7cc80-5fa8-4a29-9b2e-9c6962cdda29",
                   "work_space_mode" : "PRIVATE"
                  }]
              }

<!-- PDF page 751 -->

状态码：400
              BadRequest。
              {
                  "error_code" : "DAYU.4402",
                  "error_msg" : "The operation failed， detail msg {0}."
              }

              状态码：500
              Internal Server Error。
              {
                  "error_code" : "DAYU.3531",
                  "error_msg" : "Internal server error: {0}"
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

              public class ListDataArtsStudioInstancesSolution {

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
                      ListDataArtsStudioInstancesRequest request = new ListDataArtsStudioInstancesRequest();
                      try {
                         ListDataArtsStudioInstancesResponse response = client.listDataArtsStudioInstances(request);
                         System.out.println(response.toString());
                      } catch (ConnectionException e) {
                         e.printStackTrace();
                      } catch (RequestTimeoutException e) {
                         e.printStackTrace();
                      } catch (ServiceResponseException e) {
                         e.printStackTrace();
                         System.out.println(e.getHttpStatusCode());

<!-- PDF page 752 -->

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
                     request = ListDataArtsStudioInstancesRequest()
                     response = client.list_data_arts_studio_instances(request)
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

                  auth, err := basic.NewCredentialsBuilder().
                    WithAk(ak).
                    WithSk(sk).

<!-- PDF page 753 -->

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

                  request := &model.ListDataArtsStudioInstancesRequest{}
                  response, err := client.ListDataArtsStudioInstances(request)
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

                  200             Success，返回DataArtsStudio实例列表。

                  400             BadRequest。

                  500             Internal Server Error。
