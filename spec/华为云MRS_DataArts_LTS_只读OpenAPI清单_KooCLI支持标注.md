# 华为云 MRS / DataArts / LTS 只读 OpenAPI 清单

> 筛选标准：仅包含不产生数据写操作的 API（GET 方法，或功能为查询/获取/展示/导出/列表/搜索/查看）
> API 名称列已替换为 SDK 实际接口函数名（PascalCase）
> 数据来源：huaweicloud-sdk-go-v3 SDK model request 文件
> 生成时间：2026-07-24
> **KooCLI 支持状态**：基于 KooCLI v7.2.12 已注册 API 比对，2026-07-25 更新

---

## 总览

| 服务 | 全部 API | 只读 API | 占比 | KooCLI 支持数 | KooCLI 支持率 |
|------|----------|----------|------|--------------|--------------|
| MRS | 50+ | 28 | ~56% | 27 | 96% |
| DataArts Studio | 300+ | 180+ | ~60% | 154 | 77% |
| LTS | 60+ | 18 | ~30% | 18 | 100% |
| **合计** | **410+** | **226+** | **~55%** | **199** | **81%** |

---

## 一、MRS 只读 API（28 个）

### V2 接口（18 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 1 | 集群管理 | `ListSecurityRuleStatus` | 获取集群通信安全授权状态 | 是 |
| 2 | 集群管理 | `ListClusterManagerAuthState` | 查询集群界面授权状态 | 是 |
| 3 | 集群管理 | `ListNodes` | 查询集群节点列表 | 是 |
| 4 | 作业对象 | `ShowJobList` | 查询作业列表信息 | 是 |
| 5 | 作业对象 | `ShowSingleJob` | 查询单个作业信息 | 是 |
| 6 | 作业对象 | `ShowSqlResultWithJob` | 获取SQL结果 | 是 |
| 7 | 弹性伸缩 | `ShowAutoScalingPolicy` | 查看弹性伸缩策略 | 是 |
| 8 | HDFS文件 | `ShowHdfsFileList` | 获取指定目录文件列表 | 是 |
| 9 | SQL | `ShowSqlResult` | 查询SQL结果 | 是 |
| 10 | 委托管理 | `ShowAgencyMapping` | 查询用户(组)与IAM委托映射关系 | 是 |
| 11 | 数据连接 | `ListDataConnector` | 查询数据连接列表 | 是 |
| 12 | 版本元数据 | `ShowMrsVersionList` | 展示MRS版本列表 | 是 |
| 13 | 版本元数据 | `ShowMrsFlavors` | 查询版本可用规格 | 是 |
| 14 | IAM同步 | `ListClusterSyncTaskStatus` | 查询IAM同步进行状态 | 是 |
| 15 | IAM同步 | `ListClusterSyncStatus` | 查询指定集群IAM同步情况 | 是 |
| 16 | IAM同步 | `ShowSyncIamUser` | 获取已同步IAM用户和用户组 | 是 |
| 17 | 标签管理 | `ShowDefaultTagStatus` | 查询默认标签状态 | 是 |
| 18 | 标签管理 | `ShowTagQuota` | 查询标签配额 | 是 |

### V1.1 接口（10 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 19 | 集群管理 | `ListClusters` | 查询集群列表 | 是 |
| 20 | 集群管理 | `ShowClusterDetails` | 查询集群详情 | 是 |
| 21 | 集群管理 | `ListHosts` | 查询主机列表 | 是 |
| 22 | 集群管理 | `ListAgencyTaskStatus` | 查询切换委托任务状态 | 否 |
| 23 | 集群管理 | `ListClusterSshState` | 查询集群节点授权状态 | 是 |
| 24 | 可用区 | `ListAvailableZones` | 查询可用区信息 | 是 |
| 25 | 版本元数据 | `ShowMrsVersionMetadata` | 查询版本元数据 | 是 |
| 26 | 标签管理 | `ListClusterTags` | 查询集群标签 | 是 |
| 27 | 标签管理 | `ListAllTags` | 查询所有标签 | 是 |
| 28 | 标签管理 | `ListClustersByTags` | 查询特定标签的集群列表 | 是 |

---

## 二、DataArts Studio 只读 API（180+ 个）

### 2.1 数据集成 CDM（10 个）

> SDK 包：`services/cdm/v1`

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 1 | 集群管理 | `ShowClusterDetail` | 查询CDM集群详情 | 是 |
| 2 | 集群管理 | `ShowAvailabilityZones` | 查询CDM集群可用区 | 是 |
| 3 | 集群管理 | `ShowDatastores` | 查询CDM集群支持的版本 | 是 |
| 4 | 集群管理 | `ShowFlavors` | 按版本ID查询兼容规格 | 是 |
| 5 | 集群管理 | `ShowFlavorDetail` | 查询指定规格ID详情 | 是 |
| 6 | 集群管理 | `ListClusters` | 查询集群列表 | 是 |
| 7 | 作业管理 | `ShowJobs` | 查询作业 | 是 |
| 8 | 作业管理 | `ShowJobStatus` | 查询作业状态 | 是 |
| 9 | 作业管理 | `ShowSubmissions` | 查询作业执行历史 | 是 |
| 10 | 连接管理 | `ShowLink` | 查询连接 | 是 |

### 2.2 数据开发 V1（13 个）

> SDK 包：`services/dataartsstudio/v1`

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 11 | 脚本开发 | `ShowScript` | 查询脚本定义 | 否 |
| 12 | 脚本开发 | `ListScripts` | 查询脚本列表 | 否 |
| 13 | 脚本开发 | `ShowScriptInstanceResult` | 获取脚本实例执行状态和结果 | 否 |
| 14 | 资源管理 | `ListResources` | 查询资源列表 | 否 |
| 15 | 资源管理 | `ShowResource` | 查询资源详情 | 否 |
| 16 | 作业开发 | `ListJobs` | 查询作业列表 | 否 |
| 17 | 作业开发 | `ShowJobDetail` | 查询作业详情 | 否 |
| 18 | 作业开发 | `ExportJobs` | 导出作业 | 否 |
| 19 | 作业开发 | `BatchExportJobs` | 批量导出作业 | 否 |
| 20 | 作业开发 | `ShowRealTimeJobStatus` | 查询实时作业运行状态 | 否 |
| 21 | 作业开发 | `ListJobInstances` | 查询作业实例列表 | 否 |
| 22 | 作业开发 | `ShowJobInstance` | 查询作业实例详情 | 否 |
| 23 | 作业开发 | `ShowSystemTask` | 查询异步任务详情 | 否 |

### 2.3 数据开发 V2（19 个）

> SDK 包：`services/dataartsstudio/v1`（factory_* 前缀）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 24 | 脚本开发 | `ListFactoryScripts` | 查询指定版本脚本信息 | 是 |
| 25 | 作业开发 | `ListFactorySupplementDataInstance` | 查询补数据实例列表 | 否 |
| 26 | 作业开发 | `ListFactoryPendingItems` | 查询待发布包列表 | 是 |
| 27 | 作业开发 | `ListFactoryReleasePackages` | 查询发布包列表 | 是 |
| 28 | 作业开发 | `ShowFactoryReleasePackage` | 查询发布包详情 | 否 |
| 29 | 作业开发 | `ListFactoryAlarmInfo` | 查询告警通知记录 | 是 |
| 30 | 作业开发 | `ListFactoryTaskOverview` | 查询实例运行状态 | 是 |
| 31 | 作业开发 | `ListFactoryTaskCompletion` | 查询任务完成情况 | 是 |
| 32 | 作业开发 | `ListFactoryJobInstancesByName` | 精确查询作业实例列表 | 是 |
| 33 | 作业开发 | `SearchFactoryGlobal` | 全局搜索 | 否 |
| 34 | 作业开发 | `ShowFactoryJobTableReference` | 查询表被作业引用详情 | 否 |
| 35 | 作业开发 | `ShowFactoryJobInputOutputTables` | 查询作业输入输出表 | 否 |
| 36 | 作业开发 | `ShowFactoryTableJobReferenceCount` | 查询表的作业引用数量 | 否 |
| 37 | 作业开发 | `ListFactoryJobs` | 查询作业列表清单 | 否 |
| 38 | 通知管理 | `ListFactoryAlarmRules` | 找工作空间配置信息 | 是 |
| 39 | 基线运维 | `ListSearchFactoryEvents` | 查询事件列表 | 是 |
| 40 | 基线运维 | `ListSearchFactoryBaselines` | 查询基线任务列表 | 是 |
| 41 | 基线运维 | `ShowFactoryBaseline` | 查询基线任务详情 | 否 |
| 42 | 审批管理 | `ListFactoryWorkspacesApproval` | 审批管理中心列表 | 是 |

### 2.4 管理中心（12 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 43 | 数据连接 | `ListDataconnections` | 查询数据连接列表 | 是 |
| 44 | 数据连接 | `ShowDataconnection` | 查询单个数据连接信息 | 是 |
| 45 | 工作空间 | `ListWorkspaces` | 获取工作空间列表 | 是 |
| 46 | 工作空间 | `ListManagerWorkSpaces` | 获取单个工作空间信息 | 是 |
| 47 | 工作空间 | `ListWorkspacesForUser` | 获取用户有权限的工作空间 | 是 |
| 48 | 实例管理 | `ListDataArtsStudioInstances` | 获取实例列表 | 是 |
| 49 | 用户管理 | `ListWorkspaceRoles` | 获取工作空间用户角色 | 是 |
| 50 | 用户管理 | `ListWorkspaceusers` | 获取工作空间用户信息 | 是 |
| 51 | 元数据 | `ListDatabases` | 获取数据库列表 | 是 |
| 52 | 元数据 | `ListSchemas` | 获取schemas | 是 |
| 53 | 元数据 | `ListAllTables` | 获取数据源中的表 | 是 |
| 54 | 元数据 | `ListColumns` | 获取数据源中表的字段 | 是 |

### 2.5 数据架构（60+ 个）

| 领域 | API 接口名 | 说明 | KooCLI中是否支持 |
|------|-----------|------|------------------|
| 概览统计 | `CountOverviews` | 总览统计信息 | 是 |
| 概览统计 | `CountAllModels` | 模型统计信息 | 是 |
| 概览统计 | `CountTableModels` | 关系建模统计信息 | 是 |
| 概览统计 | `CountStandards` | 标准覆盖率统计信息 | 是 |
| 信息架构 | `SearchDwByType` | 查询多种类型的表信息 | 是 |
| 数据标准 | `ListAllStandards` | 获取数据标准 | 是 |
| 数据源 | `ListDataconnections` | 获取数据连接信息 | 是 |
| 码表管理 | `SearchCodeTables` | 查询码表 | 是 |
| 码表管理 | `SearchCodeTableValues` | 查看码表字段值 | 是 |
| 流程架构 | `ListCatalogTree` | 获取目录树 | 是 |
| 流程架构 | `SearchCatalogs` | 查询流程架构 | 是 |
| 数据标准模板 | `SearchCustomizedFields` | 查询模板 | 是 |
| 审批管理 | `SearchApprovals` | 获取审批单 | 是 |
| 审批管理 | `ListApprovers` | 查询审批人 | 是 |
| 主题管理 | `SearchSubjectNew` | 查找主题 | 是 |
| 主题层级 | `ListSubjectLevels` | 获取主题层级 | 是 |
| 目录管理 | `ListCatalogList` | 获取目录 | 是 |
| 原子指标 | `SearchAtomicIndexes` | 查找原子指标 | 是 |
| 衍生指标 | `ListDerivativeIndexes` | 查找衍生指标 | 是 |
| 复合指标 | `ListCompoundMetrics` | 查找复合指标 | 是 |
| 维度 | `ListDimensions` | 查找维度 | 是 |
| 维度 | `ListDimensionGroups` | 查看维度颗粒度 | 是 |
| 限定 | `ListCondition` | 查找业务限定 | 是 |
| 维度表 | `ListDimensionLogicTables` | 查找维度表 | 是 |
| 事实表 | `ListFactLogicTables` | 查找事实表 | 是 |
| 汇总表 | `ListAggregationLogicTables` | 查找汇总表 | 是 |
| 业务指标 | `ListBizMetrics` | 查询业务指标 | 是 |
| 业务指标 | `ListBizMetricDimensions` | 查看指标维度 | 是 |
| 业务指标 | `ListBizMetricOwners` | 查看指标责任人 | 是 |
| 版本信息 | `SearchVersions` | 查找版本信息 | 是 |
| 版本信息 | `CompareDesignVersions` | 比较版本信息 | 是 |
| 关系建模 | `ListTableModels` | 查找表模型 | 是 |
| 关系建模 | `ListTableModelRelations` | 查询表模型关系 | 是 |
| 关系建模 | `ListRelations` | 获取模型关系 | 是 |
| 关系建模 | `ExportDesignModelTableDdl` | 导出DDL | 是 |
| 导入导出 | `ImportResult` | 查询导入结果 | 是 |
| 导入导出 | `ExportDesignResult` | 获取excel导出结果 | 是 |
| 自定义项 | `SearchCustomizedFields` | 查询自定义项 | 是 |

### 2.6 数据质量 DQC（20 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 55 | 目录 | `ListDirectives` | 获取作业目录 | 否 |
| 56 | 规则模板 | `ListQualityTemplates` | 分页获取规则模板列表 | 是 |
| 57 | 规则模板 | `ShowQualityTemplate` | 获取规则模板详情 | 否 |
| 58 | 质量作业 | `ListQualityTaskLists` | 批量查询质量作业 | 是 |
| 59 | 质量作业 | `ListQualityTask` | 获取质量作业列表 | 是 |
| 60 | 质量作业 | `ShowQualityTask` | 获取质量作业详情 | 是 |
| 61 | 对账作业 | `ListConsistencyTask` | 获取对账作业列表 | 是 |
| 62 | 对账作业 | `ShowConsistencyTask` | 获取对账作业详情 | 是 |
| 63 | 运维管理 | `ListFactoryTaskOverview` | 获取任务执行结果列表 | 是 |
| 64 | 运维管理 | `ShowInstanceResult` | 获取实例结果 | 是 |
| 65 | 质量报告 | `ShowQualityReportScoreSystem` | 获取评分体系 | 否 |
| 66 | 质量报告 | `ShowQualityReportOverview` | 获取报告概览 | 否 |
| 67 | 质量报告 | `ShowQualityReportTrend` | 获取报告趋势 | 否 |
| 68 | 质量报告 | `ShowQualityReportRuleScore` | 获取规则评分 | 否 |
| 69 | 质量报告 | `ShowQualityReportSubRuleFieldScore` | 获取子规则字段评分 | 否 |
| 70 | 质量报告 | `ShowQualityReportTechnicalReport` | 获取技术报告数据 | 否 |
| 71 | 质量报告 | `ShowQualityReportBusinessReport` | 获取业务报告数据 | 否 |
| 72 | 导入导出 | `ExportDesignModels` | 导出质量作业/对账作业等资源 | 是 |
| 73 | 导入导出 | `ImportResult` | 获取导出导入任务进度 | 是 |
| 74 | 导入导出 | `ExportDesignResult` | 下载资源文件 | 是 |

### 2.7 数据目录 DMAP（25+ 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 75 | 业务资产 | `ListBusiness` | 查询业务资产 | 是 |
| 76 | 业务资产 | `ListCategoriesTree` | 查询业务资产目录树 | 是 |
| 77 | 指标资产 | `ListCatalogTree` | 查询指标资产目录树 | 是 |
| 78 | 指标资产 | `ListBizMetrics` | 查询指标资产 | 是 |
| 79 | 统计资产 | `CountOverviews` | 获取技术资产统计信息 | 是 |
| 80 | 统计资产 | `CountAllModels` | 获取业务资产统计信息 | 是 |
| 81 | 资产管理 | `SearchDwByType` | 查询技术资产 | 是 |
| 82 | 资产信息 | `ListEntityDetails` | 根据guid获取资产详情 | 是 |
| 83 | 资产信息 | `ShowAssetBrief` | 查询资产概要 | 否 |
| 84 | 资产信息 | `ShowAssetFieldBrief` | 指定字段采集概要 | 否 |
| 85 | 血缘信息 | `SearchDwByType` | 查询无血缘关系的表 | 是 |
| 86 | 血缘信息 | `ListRelations` | 查询血缘关系 | 是 |
| 87 | 元数据采集 | `QueryTask` | 查询采集任务列表 | 否 |
| 88 | 元数据采集 | `JobLog` | 获取采集任务日志 | 否 |
| 89 | 标签 | `ListCategory` | 查询标签列表 | 是 |
| 90 | 数据地图 | `OpenEntitySearch` | 资产搜索（邀测） | 否 |
| 91 | 数据地图 | `ListEntityDetails` | 资产详情（邀测） | 是 |
| 92 | 数据地图 | `ListRelations` | 资产血缘（邀测） | 是 |
| 93 | 数据地图 | `BatchSyncMetadata` | 批量血缘（邀测） | 是 |
| 94 | 数据地图 | `ListAllTables` | 表关联作业算子列表（邀测） | 是 |
| 95 | 数据地图 | `ShowAssetBrief` | 产出信息（邀测） | 否 |
| 96 | 数据地图 | `ListEntityDetails` | 批量获取资产信息（邀测） | 是 |
| 97 | 数据地图 | `ListCatalogTree` | 空间资产目录树（邀测） | 是 |
| 98 | 数据地图 | `ListLogicEntities` | 获取目录下逻辑实体（邀测） | 是 |
| 99 | 数据地图 | `ListCategory` | 标签分页展示（邀测） | 是 |

### 2.8 数据服务（25+ 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 100 | API管理 | `ListApis` | 查询API列表 | 是 |
| 101 | API管理 | `SearchPublishInfo` | 查看API发布信息 | 是 |
| 102 | API管理 | `SearchDebugInfo` | 查看API调试信息 | 是 |
| 103 | API管理 | `ExportDataServiceExcelTemplate` | 下载API模板 | 是 |
| 104 | 申请管理 | `ListApply` | 查询申请列表 | 是 |
| 105 | 申请管理 | `ShowApply` | 获取申请详情 | 是 |
| 106 | 消息管理 | `ListMessage` | 查询消息列表 | 是 |
| 107 | 消息管理 | `ShowMessage` | 获取消息详情 | 是 |
| 108 | 授权管理 | `SearchBindApi` | 查询API已授权的APP | 是 |
| 109 | 授权管理 | `SearchAuthorizeApp` | 查询APP已拥有授权的API | 是 |
| 110 | 服务目录 | `ListApiCatalogList` | 获取目录下类型列表 | 是 |
| 111 | 服务目录 | `ListDataServiceMarketApis` | 获取目录下API列表 | 是 |
| 112 | 服务目录 | `ListCatalogList` | 获取目录下目录列表 | 是 |
| 113 | 服务目录 | `ListApiCatalogList` | 查询服务目录 | 是 |
| 114 | 服务目录 | `SearchIdByPath` | 通过路径获取ID | 是 |
| 115 | 服务目录 | `SearchIdByPath` | 通过ID获取路径 | 是 |
| 116 | 网关管理 | `ListApicInstances` | 获取网关实例(专享版) | 是 |
| 117 | 网关管理 | `ListApicGroups` | 获取网关分组 | 是 |
| 118 | 应用管理 | `ListApps` | 查询应用列表 | 是 |
| 119 | 应用管理 | `ShowApp` | 查询应用详情 | 是 |
| 120 | 总览 | `ListApisTop` | 查询开发指标 | 是 |
| 121 | 总览 | `ListAppsTop` | 查询调用指标 | 是 |
| 122 | 总览 | `ListApiTopN` | 查询API服务TopN | 是 |
| 123 | 总览 | `ListAppsTop` | 查询APP服务TopN | 是 |
| 124 | 总览 | `ListApis` | 查询API统计数据详情 | 是 |
| 125 | 总览 | `ListApps` | 查询APP统计数据详情 | 是 |
| 126 | 总览 | `ListApis` | 查询API仪表板数据详情 | 是 |
| 127 | 总览 | `ListApps` | 查询APP仪表板数据详情 | 是 |
| 128 | 集群管理 | `ListDataServiceInstancesOverview` | 查询集群概览 | 是 |
| 129 | 集群管理 | `ListDataServiceInstancesDetail` | 查询集群详情 | 是 |
| 130 | 集群管理 | `ListDataServiceInstancesDetail` | 查询指定集群详情 | 是 |
| 131 | 集群管理 | `ListDataServiceInstanceAccesslogs` | 查询访问日志 | 否 |

### 2.9 数据安全 DLS（30+ 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 132 | 权限管理 | `ListSecurityPermissionSets` | 查询权限集列表 | 是 |
| 133 | 权限管理 | `ListSecurityPermissionSetMembers` | 查询权限集成员 | 是 |
| 134 | 权限管理 | `ListSecurityPermissionSetPermissions` | 查询权限集权限 | 是 |
| 135 | 权限管理 | `ListSecurityDatasourceConfigurations` | 查询数据源可配置权限 | 是 |
| 136 | 权限管理 | `ListSecurityDatasourceUrls` | 查询权限集URL信息 | 是 |
| 137 | 权限管理 | `ListSecurityDatasourceActions` | 查询数据操作信息 | 是 |
| 138 | 权限管理 | `ListSecurityUserTablePermission` | 查询用户对表的权限 | 是 |
| 139 | 权限管理 | `ListSecurityMemberTablePermission` | 查询用户表权限清单 | 是 |
| 140 | 权限管理 | `ListSecurityMemberPermission` | 查询当前用户权限 | 是 |
| 141 | 识别规则 | `ListSecurityDataClassificationRules` | 查询识别规则列表 | 是 |
| 142 | 识别规则 | `ListSecurityDataClassificationRules` | 查询特定识别规则 | 是 |
| 143 | 规则分组 | `ListSecurityDataClassificationRuleGroups` | 查询规则组列表 | 是 |
| 144 | 数据权限查询 | `ListSecurityRoleActions` | 查询角色对库表的可配置操作权限 | 是 |
| 145 | 数据密级 | `ListSecuritySecrecyLevels` | 获取数据密级 | 是 |
| 146 | 数据密级 | `ListSecuritySecrecyLevels` | 查询数据密级列表 | 是 |
| 147 | 权限应用 | `ListSecurityDlfDataWareHouses` | 查询数据开发细粒度连接列表 | 是 |
| 148 | 敏感数据分布 | `ListSecuritySensitiveDataOverviews` | 查询敏感数据发现概览结果 | 是 |
| 149 | 敏感数据分布 | `ListSecuritySensitiveDataDetails` | 查询敏感数据发现详情 | 是 |
| 150 | 用户同步 | `ListSecurityMemberSyncTasks` | 查询用户同步列表 | 是 |
| 151 | 用户同步 | `ListSecurityMemberSyncTasks` | 查询单个用户同步任务 | 是 |
| 152 | 队列权限 | `ListSecurityAssignedQueues` | 查询队列资源 | 是 |
| 153 | 数据分类 | `ListSecurityDataCategories` | 查询数据分类列表 | 是 |
| 154 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询不合理权限配置 | 是 |
| 155 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询数据权限控制模块诊断结果 | 是 |
| 156 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询敏感数据保护模块诊断结果 | 是 |
| 157 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询数据源防护模块诊断结果 | 是 |
| 158 | 安全诊断 | `ListSecurityDynamicMaskingPolicies` | 查询未进行静态脱敏任务的表信息 | 是 |
| 159 | 空间资源权限 | `ListSecurityResourcePermissions` | 查询资源权限策略 | 是 |
| 160 | 安全管理员 | `ShowSecurityAdmin` | 查看安全管理员 | 是 |
| 161 | 动态脱敏 | `ListSecurityDynamicMaskingPolicies` | 查询动态数据脱敏策略列表 | 是 |
| 162 | 权限审批 | `ListSecurityTableApprovers` | 获取表权限审批人列表 | 是 |
| 163 | 权限审批 | `ListSecurityApprovals` | 获取审批工单列表 | 是 |

---

## 三、LTS 只读 API（18 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 |
|---|------|-----------|------|------------------|
| 1 | 日志组管理 | `ListLogGroups` | 查询日志组列表 | 是 |
| 2 | 日志流管理 | `ListLogStream` | 查询日志流列表 | 是 |
| 3 | 日志流管理 | `ListLogStreamIndex` | 查询日志流索引 | 是 |
| 4 | 日志查询 | `ListLogs` | 查询日志内容 | 是 |
| 5 | 日志查询 | `ListLogContext` | 查询日志上下文 | 是 |
| 6 | 日志查询 | `ListLogHistogram` | 查询日志直方图 | 是 |
| 7 | 日志查询 | `ListQueryStructuredLogs` | 查询结构化日志 | 是 |
| 8 | 搜索条件 | `ListSearchCriterias` | 查询搜索条件 | 是 |
| 9 | 主机组管理 | `ListHostGroup` | 查询主机组列表 | 是 |
| 10 | 主机组管理 | `ListHost` | 查询主机列表 | 是 |
| 11 | 日志接入配置 | `ListAccessConfig` | 查询日志接入配置 | 是 |
| 12 | 日志转储 | `ListTransfers` | 查询日志转储配置 | 是 |
| 13 | 结构化配置 | `ListStructTemplate` | 查询结构化模板 | 是 |
| 14 | 通知模板 | `ListNotificationTemplate` | 查询通知模板列表 | 是 |
| 15 | 通知模板 | `ShowNotificationTemplate` | 查看通知模板详情 | 是 |
| 16 | 其他 | `GetAdminConfig` | 获取管理员配置 | 是 |
| 17 | 日志汇聚 | `GetLogConvergeConfig` | 获取日志汇聚配置 | 是 |
| 18 | 日志汇聚 | `GetMemberGroupAndStream` | 获取成员组和日志流 | 是 |

---

## 四、按观测用途分类汇总

### 作业状态与运行监控（Agent 巡检核心）

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 |
|-----------|------|------|------------------|
| `ListFactoryTaskOverview` | DataArts V2 | 作业任务统计概览 | 是 |
| `ListFactoryJobs` | DataArts V2 | 作业列表清单 | 否 |
| `ListFactoryJobInstancesByName` | DataArts V2 | 按作业名查实例详情 | 是 |
| `ShowJobList` | MRS V2 | MRS 作业列表 | 是 |
| `ShowSingleJob` | MRS V2 | MRS 单作业详情 | 是 |
| `ShowSqlResultWithJob` | MRS V2 | MRS SQL 结果 | 是 |
| `ShowJobStatus` | DataArts CDM | CDM 作业状态 | 是 |
| `ShowSubmissions` | DataArts CDM | CDM 作业执行历史 | 是 |
| `ListFactoryTaskOverview` | DataArts V2 | 实例运行状态 | 是 |
| `ShowRealTimeJobStatus` | DataArts V1 | 实时作业运行状态 | 否 |

### 告警与通知

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 |
|-----------|------|------|------------------|
| `ListFactoryAlarmInfo` | DataArts V2 | 告警信息 | 是 |
| `ListFactoryAlarmRules` | DataArts V2 | 通知规则配置 | 是 |
| `ListSearchFactoryEvents` | DataArts V2 | 基线事件 | 是 |

### 集群与节点监控

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 |
|-----------|------|------|------------------|
| `ListClusters` | MRS V1.1 | 集群列表 | 是 |
| `ShowClusterDetails` | MRS V1.1 | 集群详情 | 是 |
| `ListNodes` | MRS V2 | 节点列表 | 是 |
| `ListHosts` | MRS V1.1 | 主机列表 | 是 |
| `ShowAutoScalingPolicy` | MRS V2 | 弹性伸缩策略 | 是 |
| `ListClusters` | DataArts CDM | CDM 集群列表 | 是 |
| `ShowClusterDetail` | DataArts CDM | CDM 集群详情 | 是 |

### 日志查询

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 |
|-----------|------|------|------------------|
| `ListLogs` | LTS | 日志内容查询 | 是 |
| `ListLogContext` | LTS | 日志上下文查询 | 是 |
| `ListLogHistogram` | LTS | 日志直方图 | 是 |
| `ListQueryStructuredLogs` | LTS | 结构化日志查询 | 是 |
| `ListDataServiceInstanceAccesslogs` | DataArts 数据服务 | API 访问日志 | 否 |
| `JobLog` | DataArts DMAP | 元数据采集任务日志 | 否 |

### 数据质量与报告

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 |
|-----------|------|------|------------------|
| `ShowQualityReportOverview` | DataArts DQC | 质量报告概览 | 否 |
| `ShowQualityReportTrend` | DataArts DQC | 质量趋势 | 否 |
| `ShowQualityReportRuleScore` | DataArts DQC | 规则评分 | 否 |
| `ShowQualityReportTechnicalReport` | DataArts DQC | 技术报告 | 否 |
| `ShowQualityReportBusinessReport` | DataArts DQC | 业务报告 | 否 |

### 资产与血缘

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 |
|-----------|------|------|------------------|
| `SearchDwByType` | DataArts DMAP | 技术资产 | 是 |
| `ListBusiness` | DataArts DMAP | 业务资产 | 是 |
| `ListRelations` | DataArts DMAP | 血缘关系 | 是 |
| `OpenEntitySearch` | DataArts DMAP | 资产搜索（邀测） | 否 |
| `ListEntityDetails` | DataArts DMAP | 资产详情（邀测） | 是 |

---

## 五、鉴权方式

| 服务 | 鉴权 | 凭证 | KooCLI中是否支持 |
|------|------|------|------------------|
| MRS 公有云 API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| DataArts Studio API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| LTS API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |

> 所有只读 API 均使用华为云 IAM AK/SK 鉴权，无需 MRS Manager Basic Auth。

---

## 六、SDK 包对应关系

| 服务 | SDK 包路径 | Go 模块 | KooCLI 服务名 |
|------|-----------|---------|--------------|
| MRS | `services/mrs/v1` `services/mrs/v2` | `huaweicloud-sdk-go-v3/services/mrs` | MRS |
| DataArts Studio | `services/dataartsstudio/v1` | `huaweicloud-sdk-go-v3/services/dataartsstudio` | DataArtsStudio |
| CDM | `services/cdm/v1` | `huaweicloud-sdk-go-v3/services/cdm` | CDM |
| LTS | `services/lts/v2` | `huaweicloud-sdk-go-v3/services/lts` | LTS |

> SDK 源码：https://github.com/huaweicloud/huaweicloud-sdk-go-v3

---

## 附录：SDK 与 KooCLI 命名差异对照

| 文档中 SDK 名称 | KooCLI 对应操作名 | 服务 | 说明 |
|----------------|-------------------|------|------|
| `ShowJobList` | `ShowJobExeListNew` | MRS | 作业列表查询 |
| `ShowSingleJob` | `ShowSingleJobExe` | MRS | 单作业详情查询 |
| `ListClusterSyncTaskStatus` | `ListAsyncTaskStatus` | MRS | IAM同步任务状态 |
| `ListClusterSyncStatus` | `ListSyncStatus` | MRS | 集群IAM同步情况 |
| `ShowDefaultTagStatus` | `ShowTagStatus` | MRS | 默认标签状态 |
| `ShowQualityTask` | `ShowQualityTaskDetail` | DataArtsStudio | 质量作业详情 |
| `ShowConsistencyTask` | `ShowConsistencyTaskDetail` | DataArtsStudio | 对账作业详情 |
| `ShowApply` | `ShowApplyDetail` | DataArtsStudio | 申请详情 |
| `ShowMessage` | `ShowMessageDetail` | DataArtsStudio | 消息详情 |
| `ShowApp` | `ShowAppInfo` | DataArtsStudio | 应用详情 |
| `ListSearchCriterias` | `ListQueryAllSearchCriterias` | LTS | 搜索条件查询 |
| `GetAdminConfig` | `ShowAdminConfig` | LTS | Get→Show 命名差异 |
| `GetLogConvergeConfig` | `ShowLogConvergeConfig` | LTS | Get→Show 命名差异 |
| `GetMemberGroupAndStream` | `ShowMemberGroupAndStream` | LTS | Get→Show 命名差异 |
