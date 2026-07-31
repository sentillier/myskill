---
service: "DataArts Studio"
kind: "api"
module: "management-center"
section: "购买实例"
operation_id: "PayForDgcOneKey"
method: "POST"
path: "/v1/{project_id}/instances/onekey-purchase"
risk_level: "write"
deprecated: false
source_pages: [709, 710, 711, 712, 713, 714, 715]
source_document_version: "01"
source_publication_date: "2026-07-30"
---

# 7.2.1 DataArtsStudio实例一键购买接口 - PayForDgcOneKey

> 元数据中的模块、读写风险和关联关系属于 Agent 导航增强；接口事实正文忠实转写自原 PDF。

<!-- PDF page 709 -->

## 功能介绍
              DataArtsStudio实例一键购买接口。

## 调用方法
              请参见如何调用API。

## 授权信息
              账号具备所有API的调用权限，如果使用账号下的IAM用户调用当前API，该IAM用户需
              具备调用API所需的权限。

              ●   如果使用角色与策略授权，具体权限要求请参见权限和授权项。
              ●   如果使用身份策略授权，需具备如下身份策略权限。

                     授权项           访问      资源类型       条件键            别名   依赖的授权
                                   级别      （*为必                           项
                                           须）

                     DataArtsSt    Write   instance   -              -    -
                     udio:instan           *
                     ce:create
                                           -          ● g:Request
                                                        Tag/<tag-
                                                        key>
                                                      ● g:TagKeys

## URI
              POST /v1/{project_id}/instances/onekey-purchase

**表 7-34 路径参数**

               参数                  是否必选          参数类型           描述

               project_id          是             String         项目ID，获取方法请参见项目ID
                                                                和账号ID。

<!-- PDF page 710 -->

## 请求参数

**表 7-35 请求 Header 参数**
               参数                是否必选       参数类型      描述

               X-Auth-Token      是          String    用户Token，使用Token认证时
                                                      必选。通过调用IAM服务的“获
                                                      取用户Token”接口获取响应消
                                                      息头中X-Subject-Token的值。

**表 7-36 请求 Body 参数**
               参数                是否必选       参数类型      描述

               region_id         是          String    通过调用IAM服务的“查询区域
                                                      列表”接口获取响应消息中的区
                                                      域ID。

               commodity_id      否          String    订单Id。

               product_id        否          String    产品Id。

               period_type       是          Integer   购买周期类型。
                                                      枚举值：
                                                      ● 2：月
                                                      ● 3：年。

               period_num        是          Integer   购买周期数，大于0。

               availability_zo   是          String    可用区。
               ne

               vpc_id            是          String    虚拟网卡Id。

               security_grou     是          String    安全组id，可在当前安全组列表
               p_id                                   中获取。

               net_id            是          String    子网id，可在当前虚拟私有云列
                                                      表中获取。

               instance_nam      是          String    实例名。
               e

               eps_id            是          String    企业项目ID，获取方法请参见项
                                                      目ID和账号ID。

               is_auto_renew     是          Integer   是否续订。

               promotion_inf     否          String    促销信息。
               o

<!-- PDF page 711 -->

参数               是否必选         参数类型          描述

               binding_insta    否            String        DataArts Studio实例ID，获取
               nce_id                                      方法请参见实例ID和工作空间
                                                           ID。

               cdm_version      否            String        cdm版本号。

               resource_spec    是            String        产品规格编码(即实例类型编
               _code                                       码)，例如dayu.starter，
                                                           dayu.basic，dayu.advanced
                                                           等。可通过查询其他实例信息进
                                                           行获取。

               tags             否            Array of      tms标签。
                                             TmsTagDTO
                                             objects

               resource_type    否            String        资源类型。功能暂未开放，无需
                                                           填写。

               cloud_service_   否            String        云服务类型。功能暂未开放，无
               type                                        需填写。

               extesion_pack    否            String        实例附加增量包类型。功能暂未
               age_type                                    开放，无需填写。

**表 7-37 TmsTagDTO**
               参数               是否必选         参数类型          描述

               key              是            String        key值。

               value            是            String        value值。

## 响应参数
              状态码：200

**表 7-38 响应 Body 参数**
               参数                   参数类型              描述

               order_id             String            订单Id。

               resource_id          String            实例Id。

              状态码：400

<!-- PDF page 712 -->

**表 7-39 响应 Body 参数**
                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

              状态码：500

**表 7-40 响应 Body 参数**
                  参数                          参数类型                        描述

                  error_msg                   String                      返回的错误信息。

                  error_code                  String                      返回的错误码。

## 请求示例
              {
                  "region_id" : "xxxxxx",
                  "period_type" : 2,
                  "period_num" : 1,
                  "availability_zone" : "xxxxxx",
                  "vpc_id" : "000aaa00-8ece-44c0-963c-b6ed0e105c34",
                  "net_id" : "5a6411c1-1487-420c-8c97-c264a6dae12e",
                  "security_group_id" : "01263337-b511-4de3-ab2d-f57d9af67d1e",
                  "eps_id" : "9dc0e37c-c117-48c7-8c6d-ac4b27cfc8a8",
                  "instance_name" : "DGC-0722",
                  "resource_spec_code" : "dayu.nb.professional",
                  "is_auto_renew" : 0,
                  "promotion_info" : ""
              }

## 响应示例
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

<!-- PDF page 713 -->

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

              public class PayForDgcOneKeySolution {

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
                      PayForDgcOneKeyRequest request = new PayForDgcOneKeyRequest();
                      try {
                         PayForDgcOneKeyResponse response = client.payForDgcOneKey(request);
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

<!-- PDF page 714 -->

ak = os.environ["CLOUD_SDK_AK"]
                sk = os.environ["CLOUD_SDK_SK"]
                projectId = "{project_id}"

                credentials = BasicCredentials(ak, sk, projectId)

                client = DataArtsStudioClient.new_builder() \
                   .with_credentials(credentials) \
                   .with_region(DataArtsStudioRegion.value_of("<YOUR REGION>")) \
                   .build()

                try:
                   request = PayForDgcOneKeyRequest()
                   response = client.pay_for_dgc_one_key(request)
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

                request := &model.PayForDgcOneKeyRequest{}
                response, err := client.PayForDgcOneKey(request)

<!-- PDF page 715 -->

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

                  200            返回实例Id和订单Id。

                  400            BadRequest。

                  500            Internal Server Error。
