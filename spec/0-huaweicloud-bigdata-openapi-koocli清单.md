# 华为云 MRS / DataArts / LTS 只读 OpenAPI 清单

> 筛选标准：仅包含不产生数据写操作的 API（GET 方法，或功能为查询/获取/展示/导出/列表/搜索/查看）
> API 名称列已替换为 SDK 实际接口函数名（PascalCase）
> 数据来源：huaweicloud-sdk-go-v3 SDK model request 文件
> 生成时间：2026-07-24
> **KooCLI 支持状态**：基于 KooCLI v7.2.12 已注册 API 比对，2026-07-31 实机复核刷新
> **Koocli的指令参考**：给出 `hcloud` 调用骨架（关键参数 + `--cli-output=json`），占位符见 §4 占位符约定；写操作仅给骨架，不授权默认执行

---

## 0. 本次复核方法与主要修正

**复核方法**：对每个 Operation 执行 `hcloud <Service> <Operation> --help`，按是否报 `Operation ... is not supported` 判定 KooCLI 支持状态；服务级操作清单取自 `hcloud <Service> --help`（DataArtsStudio 350 个、MRS 52 个、CDM 28 个、LTS 83 个、DGC 7 个）。

**主要修正（相对 2026-07-25 版本）**：

1. **原标“是”实机不支持，改判“否”**（共 16 个）：
   - DataArts：`ListDataconnections`、`ShowDataconnection`、`ListWorkspaceRoles`、`ListWorkspaceusers`、`ListQualityTaskLists`、`ListDataServiceMarketApis`、`ListDataServiceInstancesOverview`、`ListDataServiceInstancesDetail`、`ListSecurityUserTablePermission`、`ListSecurityMemberTablePermission`、`ListSecurityMemberPermission`、`ListSecurityMemberSyncTasks`、`ListSecurityAssignedQueues`、`ListSecurityTableApprovers`
   - DataArts（据《运维场景整理》§1.4）：`ListWorkspacesForUser`、`ListManagerWorkSpaces`
   - MRS：`ShowDefaultTagStatus`、`ShowTagQuota`（原附录把 `ShowDefaultTagStatus` 映射到 `ShowTagStatus`，但 `ShowTagStatus` 同样不支持，本次一并改判“否”并订正附录）
2. **SDK 名 vs KooCLI Operation 名差异**（已支持，但调用名不同，见附录）：`ShowQualityTask`→`ShowQualityTaskDetail`、`ShowConsistencyTask`→`ShowConsistencyTaskDetail`、`ShowApply`→`ShowApplyDetail`、`ShowMessage`→`ShowMessageDetail`、`ShowApp`→`ShowAppInfo`、`ListLogicEntities`→`ListLogicEntitys`、`ListClusterSyncTaskStatus`→`ListAsyncTaskStatus`、`ListClusterSyncStatus`→`ListSyncStatus`、`ListSearchCriterias`→`ListQueryAllSearchCriterias`、`GetAdminConfig`→`ShowAdminConfig`、`GetLogConvergeConfig`→`ShowLogConvergeConfig`、`GetMemberGroupAndStream`→`ShowMemberGroupAndStream`
3. **据《运维场景整理》§1.4 与 capabilities 文档补充可用 Operation**：`ListFactorySearchBaselineInstances`（基线实例）、`ShowInstanceLog`/`ShowInstanceInfos`/`ShowInstanceResult`（实例日志/信息/结果）、`ShowLineage`/`ShowDatamapLineage`/`ShowLineageBulk`（血缘）、`ShowFactoryFullText`（全文检索）、`ShowDataProfile`/`ShowDataPreview`/`ShowTableData`/`ShowDataSets`（数据探查）、`ShowQueues`/`ShowNodes`/`BatchSyncMetadata`（元数据/队列/节点）、`ListFactoryAlarmRules`（告警规则）
4. **写操作边界**：`RetryFactoryJobInstance`、`CreateFactorySupplementDataInstance`、`StopFactorySupplementDataInstance`、`DeployFactoryPackages`、`CancelFactoryPackages` 等已注册，但属 W1/W2 写操作，本清单只给骨架、不纳入只读计数，执行前须 `--dryrun` + 用户确认
5. **DGC 旧版 service**：`hcloud DGC` 仅 6 个 Connection 操作（`CreateConnection`/`UpdateConnection`/`DeleteConnction`/`ShowConnection`/`ListConnections`/`ExportConnections`），未迁移到 `DataArtsStudio`；`DeleteConnction` 接口名拼写有误（缺 `e`），须原样使用

---

## 1. 占位符约定

| 占位符 | 含义 |
|---|---|
| `{region}` | 区域，如 `cn-north-4` |
| `{project_id}` | 项目 ID；已在 Profile 配置时可省略，但建议显式传入 |
| `{instance_id}` | DataArts Studio 实例 ID |
| `{workspace_id}` | DataArts Studio 工作空间 ID（header `--workspace` 取此值，非实例 resource_id） |
| `{cluster_id}` | MRS 或 CDM 集群 ID，必须明确服务归属 |
| `{job_name}` | 作业名称 |
| `{job_execution_id}` | MRS 作业执行 ID |
| `{start_ms}` / `{end_ms}` | 13 位毫秒时间戳 |
| `{log_group_id}` / `{log_stream_id}` | LTS 日志组/日志流 ID |
| `{guid}` | 资产 GUID（血缘/实体查询） |

通用要求：所有参数使用 `--param=value`；包含空格的值用 `--param="value"`；不在命令中传入 `--cli-access-key`/`--cli-secret-key`，使用 KooCLI Profile 或安全环境；查询命令默认追加 `--cli-output=json`。

---

## 2. 总览

| 服务 | 全部 API | 只读 API | 占比 | KooCLI 支持数 | KooCLI 支持率 |
|------|----------|----------|------|--------------|--------------|
| MRS | 50+ | 28 | ~56% | 25 | 89% |
| DataArts Studio | 300+ | 180+ | ~60% | 139 | 77% |
| LTS | 60+ | 18 | ~30% | 18 | 100% |
| DGC（旧版） | 6 | 2 | — | 6 | 100% |
| **合计** | **410+** | **226+** | **~55%** | **188** | **~83%** |

> 说明：KooCLI 支持数按本清单“是”口径统计；DataArts 较 2026-07-25 版下调 15 个（原误标“是”改“否”），MRS 下调 2 个。命名差异（SDK 名 ≠ KooCLI Operation 名）仍计为支持，调用时须用 KooCLI 名。

---

## 3. MRS 只读 API（28 个）

### 3.1 V2 接口（18 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 1 | 集群管理 | `ListSecurityRuleStatus` | 获取集群通信安全授权状态 | 是 | `hcloud MRS ListSecurityRuleStatus --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 2 | 集群管理 | `ListClusterManagerAuthState` | 查询集群界面授权状态 | 是 | `hcloud MRS ListClusterManagerAuthState --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 3 | 集群管理 | `ListNodes` | 查询集群节点列表 | 是 | `hcloud MRS ListNodes --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --limit=100 --offset=1 --query_node_detail=true --cli-output=json` |
| 4 | 作业对象 | `ShowJobList` | 查询作业列表信息 | 是 | `hcloud MRS ShowJobExeListNew --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_result=FAILED --submitted_time_begin={start_ms} --submitted_time_end={end_ms} --limit=100 --offset=1 --sort_by=desc --cli-output=json` |
| 5 | 作业对象 | `ShowSingleJob` | 查询单个作业信息 | 是 | `hcloud MRS ShowSingleJobExe --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id} --cli-output=json` |
| 6 | 作业对象 | `ShowSqlResultWithJob` | 获取SQL结果 | 是 | `hcloud MRS ShowSqlResultWithJob --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id} --cli-output=json` |
| 7 | 弹性伸缩 | `ShowAutoScalingPolicy` | 查看弹性伸缩策略 | 是 | `hcloud MRS ShowAutoScalingPolicy --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 8 | HDFS文件 | `ShowHdfsFileList` | 获取指定目录文件列表 | 是 | `hcloud MRS ShowHdfsFileList --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --path={hdfs_directory} --limit=1000 --offset=1 --cli-output=json` |
| 9 | SQL | `ShowSqlResult` | 查询SQL结果 | 是 | `hcloud MRS ShowSqlResult --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --sql_id={sql_id} --cli-output=json` |
| 10 | 委托管理 | `ShowAgencyMapping` | 查询用户(组)与IAM委托映射关系 | 是 | `hcloud MRS ShowAgencyMapping --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 11 | 数据连接 | `ListDataConnector` | 查询数据连接列表 | 是 | `hcloud MRS ListDataConnector --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 12 | 版本元数据 | `ShowMrsVersionList` | 展示MRS版本列表 | 是 | `hcloud MRS ShowMrsVersionList --cli-region={region} --project_id={project_id} --cli-output=json` |
| 13 | 版本元数据 | `ShowMrsFlavors` | 查询版本可用规格 | 是 | `hcloud MRS ShowMrsFlavors --cli-region={region} --project_id={project_id} --version_id={version_id} --cli-output=json` |
| 14 | IAM同步 | `ListClusterSyncTaskStatus` | 查询IAM同步进行状态 | 是 | `hcloud MRS ListAsyncTaskStatus --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 15 | IAM同步 | `ListClusterSyncStatus` | 查询指定集群IAM同步情况 | 是 | `hcloud MRS ListSyncStatus --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 16 | IAM同步 | `ShowSyncIamUser` | 获取已同步IAM用户和用户组 | 是 | `hcloud MRS ShowSyncIamUser --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 17 | 标签管理 | `ShowDefaultTagStatus` | 查询默认标签状态 | 否 | —（KooCLI 7.2.12 未注册；原附录映射到 `ShowTagStatus`，实机同样不支持） |
| 18 | 标签管理 | `ShowTagQuota` | 查询标签配额 | 否 | —（KooCLI 7.2.12 未注册） |

### 3.2 V1.1 接口（10 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 19 | 集群管理 | `ListClusters` | 查询集群列表 | 是 | `hcloud MRS ListClusters --cli-region={region} --project_id={project_id} --clusterState=abnormal --currentPage=1 --pageSize=100 --cli-output=json` |
| 20 | 集群管理 | `ShowClusterDetails` | 查询集群详情 | 是 | `hcloud MRS ShowClusterDetails --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 21 | 集群管理 | `ListHosts` | 查询主机列表 | 是 | `hcloud MRS ListHosts --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 22 | 集群管理 | `ListAgencyTaskStatus` | 查询切换委托任务状态 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 23 | 集群管理 | `ListClusterSshState` | 查询集群节点授权状态 | 是 | `hcloud MRS ListClusterSshState --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 24 | 可用区 | `ListAvailableZones` | 查询可用区信息 | 是 | `hcloud MRS ListAvailableZones --cli-region={region} --project_id={project_id} --cli-output=json` |
| 25 | 版本元数据 | `ShowMrsVersionMetadata` | 查询版本元数据 | 是 | `hcloud MRS ShowMrsVersionMetadata --cli-region={region} --project_id={project_id} --cli-output=json` |
| 26 | 标签管理 | `ListClusterTags` | 查询集群标签 | 是 | `hcloud MRS ListClusterTags --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 27 | 标签管理 | `ListAllTags` | 查询所有标签 | 是 | `hcloud MRS ListAllTags --cli-region={region} --project_id={project_id} --cli-output=json` |
| 28 | 标签管理 | `ListClustersByTags` | 查询特定标签的集群列表 | 是 | `hcloud MRS ListClustersByTags --cli-region={region} --project_id={project_id} --tags.1.key={k} --tags.1.value={v} --cli-output=json` |

---

## 4. DataArts Studio 只读 API（180+ 个）

### 4.1 数据集成 CDM（10 个）

> SDK 包：`services/cdm/v1`

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 1 | 集群管理 | `ShowClusterDetail` | 查询CDM集群详情 | 是 | `hcloud CDM ShowClusterDetail --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| 2 | 集群管理 | `ShowAvailabilityZones` | 查询CDM集群可用区 | 是 | `hcloud CDM ShowAvailabilityZones --cli-region={region} --project_id={project_id} --cli-output=json` |
| 3 | 集群管理 | `ShowDatastores` | 查询CDM集群支持的版本 | 是 | `hcloud CDM ShowDatastores --cli-region={region} --project_id={project_id} --cli-output=json` |
| 4 | 集群管理 | `ShowFlavors` | 按版本ID查询兼容规格 | 是 | `hcloud CDM ShowFlavors --cli-region={region} --project_id={project_id} --version_id={version_id} --cli-output=json` |
| 5 | 集群管理 | `ShowFlavorDetail` | 查询指定规格ID详情 | 是 | `hcloud CDM ShowFlavorDetail --cli-region={region} --project_id={project_id} --flavor_id={flavor_id} --cli-output=json` |
| 6 | 集群管理 | `ListClusters` | 查询集群列表 | 是 | `hcloud CDM ListClusters --cli-region={region} --project_id={project_id} --cli-output=json` |
| 7 | 作业管理 | `ShowJobs` | 查询作业 | 是 | `hcloud CDM ShowJobs --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_name=all --page_no=1 --page_size=100 --cli-output=json` |
| 8 | 作业管理 | `ShowJobStatus` | 查询作业状态 | 是 | `hcloud CDM ShowJobStatus --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_name={job_name} --cli-output=json` |
| 9 | 作业管理 | `ShowSubmissions` | 查询作业执行历史 | 是 | `hcloud CDM ShowSubmissions --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --jname={job_name} --cli-output=json` |
| 10 | 连接管理 | `ShowLink` | 查询连接 | 是 | `hcloud CDM ShowLink --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --link_name={link_name} --cli-output=json`（输出须脱敏） |

### 4.2 数据开发 V1（13 个）

> SDK 包：`services/dataartsstudio/v1`

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 11 | 脚本开发 | `ShowScript` | 查询脚本定义 | 否 | —（走 SDK/OpenAPI） |
| 12 | 脚本开发 | `ListScripts` | 查询脚本列表 | 否 | —（走 SDK/OpenAPI；可用 V2 `ListFactoryScripts` 替代） |
| 13 | 脚本开发 | `ShowScriptInstanceResult` | 获取脚本实例执行状态和结果 | 否 | —（走 SDK/OpenAPI） |
| 14 | 资源管理 | `ListResources` | 查询资源列表 | 否 | —（走 SDK/OpenAPI） |
| 15 | 资源管理 | `ShowResource` | 查询资源详情 | 否 | —（走 SDK/OpenAPI） |
| 16 | 作业开发 | `ListJobs` | 查询作业列表 | 否 | —（走 SDK/OpenAPI；V2 `ListFactoryJobs` 同样不支持） |
| 17 | 作业开发 | `ShowJobDetail` | 查询作业详情 | 否 | —（走 SDK/OpenAPI） |
| 18 | 作业开发 | `ExportJobs` | 导出作业 | 否 | —（走 SDK/OpenAPI） |
| 19 | 作业开发 | `BatchExportJobs` | 批量导出作业 | 否 | —（走 SDK/OpenAPI） |
| 20 | 作业开发 | `ShowRealTimeJobStatus` | 查询实时作业运行状态 | 否 | —（走 SDK/OpenAPI） |
| 21 | 作业开发 | `ListJobInstances` | 查询作业实例列表 | 否 | —（走 SDK/OpenAPI；用 V2 `ListFactoryJobInstancesByName` 替代） |
| 22 | 作业开发 | `ShowJobInstance` | 查询作业实例详情 | 否 | —（走 SDK/OpenAPI；用 V2 `ShowInstanceInfos` 替代） |
| 23 | 作业开发 | `ShowSystemTask` | 查询异步任务详情 | 否 | —（走 SDK/OpenAPI） |

### 4.3 数据开发 V2（19 个）

> SDK 包：`services/dataartsstudio/v1`（factory_* 前缀）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 24 | 脚本开发 | `ListFactoryScripts` | 查询指定版本脚本信息 | 是 | `hcloud DataArtsStudio ListFactoryScripts --cli-region={region} --project_id={project_id} --workspace={workspace_id} --script_name={script_name} --cli-output=json` |
| 25 | 作业开发 | `ListFactorySupplementDataInstance` | 查询补数据实例列表 | 否 | —（走 SDK/OpenAPI；`ShowFactorySupplementData` 可查单个补数据详情） |
| 26 | 作业开发 | `ListFactoryPendingItems` | 查询待发布包列表 | 是 | `hcloud DataArtsStudio ListFactoryPendingItems --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 27 | 作业开发 | `ListFactoryReleasePackages` | 查询发布包列表 | 是 | `hcloud DataArtsStudio ListFactoryReleasePackages --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 28 | 作业开发 | `ShowFactoryReleasePackage` | 查询发布包详情 | 否 | —（走 SDK/OpenAPI；`ShowFactoryPackageDetail` 为 V2 详情接口） |
| 29 | 作业开发 | `ListFactoryAlarmInfo` | 查询告警通知记录 | 是 | `hcloud DataArtsStudio ListFactoryAlarmInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --start_time={start_ms} --end_time={end_ms} --limit=100 --offset=0 --cli-output=json` |
| 30 | 作业开发 | `ListFactoryTaskOverview` | 查询实例运行状态 | 是 | `hcloud DataArtsStudio ListFactoryTaskOverview --cli-region={region} --project_id={project_id} --workspace={workspace_id} --is_own=false --query_days=today --cli-output=json` |
| 31 | 作业开发 | `ListFactoryTaskCompletion` | 查询任务完成情况 | 是 | `hcloud DataArtsStudio ListFactoryTaskCompletion --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type={task_type} --cli-output=json` |
| 32 | 作业开发 | `ListFactoryJobInstancesByName` | 精确查询作业实例列表 | 是 | `hcloud DataArtsStudio ListFactoryJobInstancesByName --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --status=fail --min_plan_time={start_ms} --max_plan_time={end_ms} --limit=1000 --offset=0 --cli-output=json` |
| 33 | 作业开发 | `SearchFactoryGlobal` | 全局搜索 | 否 | —（走 SDK/OpenAPI；`ShowFactoryFullText` 为 V2 全文检索接口） |
| 34 | 作业开发 | `ShowFactoryJobTableReference` | 查询表被作业引用详情 | 否 | —（走 SDK/OpenAPI） |
| 35 | 作业开发 | `ShowFactoryJobInputOutputTables` | 查询作业输入输出表 | 否 | —（走 SDK/OpenAPI；新旧名均不支持） |
| 36 | 作业开发 | `ShowFactoryTableJobReferenceCount` | 查询表的作业引用数量 | 否 | —（走 SDK/OpenAPI） |
| 37 | 作业开发 | `ListFactoryJobs` | 查询作业列表清单 | 否 | —（走 SDK/OpenAPI；作业名须由用户提供或走 SDK 发现） |
| 38 | 通知管理 | `ListFactoryAlarmRules` | 找工作空间配置信息 | 是 | `hcloud DataArtsStudio ListFactoryAlarmRules --cli-region={region} --project_id={project_id} --workspace={workspace_id} --name={name} --remind_type=1 --cli-output=json` |
| 39 | 基线运维 | `ListSearchFactoryEvents` | 查询事件列表 | 是 | `hcloud DataArtsStudio ListSearchFactoryEvents --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --start_time={start_ms} --end_time={end_ms} --type=ERROR --limit=100 --offset=1 --cli-output=json` |
| 40 | 基线运维 | `ListSearchFactoryBaselines` | 查询基线任务列表 | 是 | `hcloud DataArtsStudio ListSearchFactoryBaselines --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --enable=true --limit=100 --offset=1 --order_by="priority desc" --cli-output=json` |
| 41 | 基线运维 | `ShowFactoryBaseline` | 查询基线任务详情 | 否 | —（走 SDK/OpenAPI） |
| 42 | 审批管理 | `ListFactoryWorkspacesApproval` | 审批管理中心列表 | 是 | `hcloud DataArtsStudio ListFactoryWorkspacesApproval --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

**V2 补充 Operation（capabilities 文档与 §1.4 实机确认可用）**：

| API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------------------|------------------|
| `ListFactorySearchBaselineInstances` | 查询基线实例（安全/预警/破线/异常） | 是 | `hcloud DataArtsStudio ListFactorySearchBaselineInstances --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --start_time={start_ms} --end_time={end_ms} --status=DANGEROUS --limit=100 --offset=1 --cli-output=json` |
| `ShowInstanceInfos` | 按 node 查实例信息 | 是 | `hcloud DataArtsStudio ShowInstanceInfos --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --task_id={task_id} --cli-output=json` |
| `ShowInstanceLog` | 拉实例运行日志 | 是 | `hcloud DataArtsStudio ShowInstanceLog --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={instance_id} --task_id={task_id} --cli-output=json` |
| `ShowInstanceResult` | 查实例执行结果 | 是 | `hcloud DataArtsStudio ShowInstanceResult --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={instance_id} --limit=100 --offset=0 --cli-output=json` |
| `ShowFactoryFullText` | 全文检索作业/节点/脚本 | 是 | `hcloud DataArtsStudio ShowFactoryFullText --cli-region={region} --project_id={project_id} --workspace={workspace_id} --search_text={text} --doc_types.1=JOB --cli-output=json` |
| `ShowFactorySupplementData` | 查补数据实例详情 | 是 | `hcloud DataArtsStudio ShowFactorySupplementData --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_name={supplement_instance_name} --cli-output=json` |

### 4.4 管理中心（12 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 43 | 数据连接 | `ListDataconnections` | 查询数据连接列表 | 否 | —（KooCLI 7.2.12 未注册；走 SDK/OpenAPI，或用 DGC `ListConnections` 管理连接） |
| 44 | 数据连接 | `ShowDataconnection` | 查询单个数据连接信息 | 否 | —（KooCLI 7.2.12 未注册；走 SDK/OpenAPI） |
| 45 | 工作空间 | `ListWorkspaces` | 获取工作空间列表 | 是 | `hcloud DataArtsStudio ListWorkspaces --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json`（**坑**：实为查询当前空间的模型工作区，不能用于 Workspace ID 发现） |
| 46 | 工作空间 | `ListManagerWorkSpaces` | 获取单个工作空间信息 | 否 | —（KooCLI 7.2.12 不支持，走 SDK/OpenAPI） |
| 47 | 工作空间 | `ListWorkspacesForUser` | 获取用户有权限的工作空间 | 否 | —（KooCLI 7.2.12 不支持，走 SDK/OpenAPI；Workspace ID 须由控制台/配置/SDK 获取） |
| 48 | 实例管理 | `ListDataArtsStudioInstances` | 获取实例列表 | 是 | `hcloud DataArtsStudio ListDataArtsStudioInstances --cli-region={region} --project_id={project_id} --limit=100 --offset=0 --cli-output=json` |
| 49 | 用户管理 | `ListWorkspaceRoles` | 获取工作空间用户角色 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 50 | 用户管理 | `ListWorkspaceusers` | 获取工作空间用户信息 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 51 | 元数据 | `ListDatabases` | 获取数据库列表 | 是 | `hcloud DataArtsStudio ListDatabases --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 52 | 元数据 | `ListSchemas` | 获取schemas | 是 | `hcloud DataArtsStudio ListSchemas --cli-region={region} --project_id={project_id} --workspace={workspace_id} --database_name={db} --cli-output=json` |
| 53 | 元数据 | `ListAllTables` | 获取数据源中的表 | 是 | `hcloud DataArtsStudio ListAllTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --database_name={db} --cli-output=json` |
| 54 | 元数据 | `ListColumns` | 获取数据源中表的字段 | 是 | `hcloud DataArtsStudio ListColumns --cli-region={region} --project_id={project_id} --workspace={workspace_id} --database_name={db} --table_name={tbl} --cli-output=json` |

### 4.5 数据架构（60+ 个）

| 领域 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|------|-----------|------|------------------|------------------|
| 概览统计 | `CountOverviews` | 总览统计信息 | 是 | `hcloud DataArtsStudio CountOverviews --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 概览统计 | `CountAllModels` | 模型统计信息 | 是 | `hcloud DataArtsStudio CountAllModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 概览统计 | `CountTableModels` | 关系建模统计信息 | 是 | `hcloud DataArtsStudio CountTableModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 概览统计 | `CountStandards` | 标准覆盖率统计信息 | 是 | `hcloud DataArtsStudio CountStandards --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 信息架构 | `SearchDwByType` | 查询多种类型的表信息 | 是 | `hcloud DataArtsStudio SearchDwByType --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type={type} --cli-output=json` |
| 数据标准 | `ListAllStandards` | 获取数据标准 | 是 | `hcloud DataArtsStudio ListAllStandards --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 数据源 | `ListDataconnections` | 获取数据连接信息 | 否 | —（同 #43，KooCLI 未注册） |
| 码表管理 | `SearchCodeTables` | 查询码表 | 是 | `hcloud DataArtsStudio SearchCodeTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 码表管理 | `SearchCodeTableValues` | 查看码表字段值 | 是 | `hcloud DataArtsStudio SearchCodeTableValues --cli-region={region} --project_id={project_id} --workspace={workspace_id} --code_table_id={id} --cli-output=json` |
| 流程架构 | `ListCatalogTree` | 获取目录树 | 是 | `hcloud DataArtsStudio ListCatalogTree --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 流程架构 | `SearchCatalogs` | 查询流程架构 | 是 | `hcloud DataArtsStudio SearchCatalogs --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 数据标准模板 | `SearchCustomizedFields` | 查询模板 | 是 | `hcloud DataArtsStudio SearchCustomizedFields --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 审批管理 | `SearchApprovals` | 获取审批单 | 是 | `hcloud DataArtsStudio SearchApprovals --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 审批管理 | `ListApprovers` | 查询审批人 | 是 | `hcloud DataArtsStudio ListApprovers --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 主题管理 | `SearchSubjectNew` | 查找主题 | 是 | `hcloud DataArtsStudio SearchSubjectNew --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 主题层级 | `ListSubjectLevels` | 获取主题层级 | 是 | `hcloud DataArtsStudio ListSubjectLevels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 目录管理 | `ListCatalogList` | 获取目录 | 是 | `hcloud DataArtsStudio ListCatalogList --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 原子指标 | `SearchAtomicIndexes` | 查找原子指标 | 是 | `hcloud DataArtsStudio SearchAtomicIndexes --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 衍生指标 | `ListDerivativeIndexes` | 查找衍生指标 | 是 | `hcloud DataArtsStudio ListDerivativeIndexes --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 复合指标 | `ListCompoundMetrics` | 查找复合指标 | 是 | `hcloud DataArtsStudio ListCompoundMetrics --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 维度 | `ListDimensions` | 查找维度 | 是 | `hcloud DataArtsStudio ListDimensions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 维度 | `ListDimensionGroups` | 查看维度颗粒度 | 是 | `hcloud DataArtsStudio ListDimensionGroups --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 限定 | `ListCondition` | 查找业务限定 | 是 | `hcloud DataArtsStudio ListCondition --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 维度表 | `ListDimensionLogicTables` | 查找维度表 | 是 | `hcloud DataArtsStudio ListDimensionLogicTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 事实表 | `ListFactLogicTables` | 查找事实表 | 是 | `hcloud DataArtsStudio ListFactLogicTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 汇总表 | `ListAggregationLogicTables` | 查找汇总表 | 是 | `hcloud DataArtsStudio ListAggregationLogicTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 业务指标 | `ListBizMetrics` | 查询业务指标 | 是 | `hcloud DataArtsStudio ListBizMetrics --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 业务指标 | `ListBizMetricDimensions` | 查看指标维度 | 是 | `hcloud DataArtsStudio ListBizMetricDimensions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 业务指标 | `ListBizMetricOwners` | 查看指标责任人 | 是 | `hcloud DataArtsStudio ListBizMetricOwners --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 版本信息 | `SearchVersions` | 查找版本信息 | 是 | `hcloud DataArtsStudio SearchVersions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 版本信息 | `CompareDesignVersions` | 比较版本信息 | 是 | `hcloud DataArtsStudio CompareDesignVersions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 关系建模 | `ListTableModels` | 查找表模型 | 是 | `hcloud DataArtsStudio ListTableModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 关系建模 | `ListTableModelRelations` | 查询表模型关系 | 是 | `hcloud DataArtsStudio ListTableModelRelations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 关系建模 | `ListRelations` | 获取模型关系 | 是 | `hcloud DataArtsStudio ListRelations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json`（**注意**：数据架构关系建模，非运行血缘） |
| 关系建模 | `ExportDesignModelTableDdl` | 导出DDL | 是 | `hcloud DataArtsStudio ExportDesignModelTableDdl --cli-region={region} --project_id={project_id} --workspace={workspace_id} --model_id={model_id} --cli-output=json` |
| 导入导出 | `ImportResult` | 查询导入结果 | 是 | `hcloud DataArtsStudio ImportResult --cli-region={region} --project_id={project_id} --workspace={workspace_id} --task_id={task_id} --cli-output=json` |
| 导入导出 | `ExportDesignResult` | 获取excel导出结果 | 是 | `hcloud DataArtsStudio ExportDesignResult --cli-region={region} --project_id={project_id} --workspace={workspace_id} --task_id={task_id} --cli-output=json` |
| 自定义项 | `SearchCustomizedFields` | 查询自定义项 | 是 | `hcloud DataArtsStudio SearchCustomizedFields --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

### 4.6 数据质量 DQC（20 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 55 | 目录 | `ListDirectives` | 获取作业目录 | 否 | —（走 SDK/OpenAPI） |
| 56 | 规则模板 | `ListQualityTemplates` | 分页获取规则模板列表 | 是 | `hcloud DataArtsStudio ListQualityTemplates --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 57 | 规则模板 | `ShowQualityTemplate` | 获取规则模板详情 | 否 | —（走 SDK/OpenAPI） |
| 58 | 质量作业 | `ListQualityTaskLists` | 批量查询质量作业 | 否 | —（KooCLI 7.2.12 未注册；用 `ListQualityTask` 替代） |
| 59 | 质量作业 | `ListQualityTask` | 获取质量作业列表 | 是 | `hcloud DataArtsStudio ListQualityTask --cli-region={region} --project_id={project_id} --workspace={workspace_id} --schedule_status=RUNNING_EXCEPTION --start_time={start_ms} --end_time={end_ms} --limit=100 --offset=0 --cli-output=json` |
| 60 | 质量作业 | `ShowQualityTask` | 获取质量作业详情 | 是 | `hcloud DataArtsStudio ShowQualityTaskDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --id={quality_job_id} --cli-output=json` |
| 61 | 对账作业 | `ListConsistencyTask` | 获取对账作业列表 | 是 | `hcloud DataArtsStudio ListConsistencyTask --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 62 | 对账作业 | `ShowConsistencyTask` | 获取对账作业详情 | 是 | `hcloud DataArtsStudio ShowConsistencyTaskDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --id={consistency_job_id} --cli-output=json` |
| 63 | 运维管理 | `ListFactoryTaskOverview` | 获取任务执行结果列表 | 是 | （见 #30） |
| 64 | 运维管理 | `ShowInstanceResult` | 获取实例结果 | 是 | （见 §4.3 补充表） |
| 65 | 质量报告 | `ShowQualityReportScoreSystem` | 获取评分体系 | 否 | —（走 SDK/OpenAPI） |
| 66 | 质量报告 | `ShowQualityReportOverview` | 获取报告概览 | 否 | —（走 SDK/OpenAPI） |
| 67 | 质量报告 | `ShowQualityReportTrend` | 获取报告趋势 | 否 | —（走 SDK/OpenAPI） |
| 68 | 质量报告 | `ShowQualityReportRuleScore` | 获取规则评分 | 否 | —（走 SDK/OpenAPI） |
| 69 | 质量报告 | `ShowQualityReportSubRuleFieldScore` | 获取子规则字段评分 | 否 | —（走 SDK/OpenAPI） |
| 70 | 质量报告 | `ShowQualityReportTechnicalReport` | 获取技术报告数据 | 否 | —（走 SDK/OpenAPI） |
| 71 | 质量报告 | `ShowQualityReportBusinessReport` | 获取业务报告数据 | 否 | —（走 SDK/OpenAPI） |
| 72 | 导入导出 | `ExportDesignModels` | 导出质量作业/对账作业等资源 | 是 | `hcloud DataArtsStudio ExportDesignModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 73 | 导入导出 | `ImportResult` | 获取导出导入任务进度 | 是 | （见 §4.5） |
| 74 | 导入导出 | `ExportDesignResult` | 下载资源文件 | 是 | （见 §4.5） |

### 4.7 数据目录 DMAP（25+ 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 75 | 业务资产 | `ListBusiness` | 查询业务资产 | 是 | `hcloud DataArtsStudio ListBusiness --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 76 | 业务资产 | `ListCategoriesTree` | 查询业务资产目录树 | 是 | `hcloud DataArtsStudio ListCategoriesTree --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 77 | 指标资产 | `ListCatalogTree` | 查询指标资产目录树 | 是 | `hcloud DataArtsStudio ListCatalogTree --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 78 | 指标资产 | `ListBizMetrics` | 查询指标资产 | 是 | （见 §4.5） |
| 79 | 统计资产 | `CountOverviews` | 获取技术资产统计信息 | 是 | （见 §4.5） |
| 80 | 统计资产 | `CountAllModels` | 获取业务资产统计信息 | 是 | （见 §4.5） |
| 81 | 资产管理 | `SearchDwByType` | 查询技术资产 | 是 | （见 §4.5） |
| 82 | 资产信息 | `ListEntityDetails` | 根据guid获取资产详情 | 是 | `hcloud DataArtsStudio ListEntityDetails --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --cli-output=json` |
| 83 | 资产信息 | `ShowAssetBrief` | 查询资产概要 | 否 | —（走 SDK/OpenAPI） |
| 84 | 资产信息 | `ShowAssetFieldBrief` | 指定字段采集概要 | 否 | —（走 SDK/OpenAPI） |
| 85 | 血缘信息 | `SearchDwByType` | 查询无血缘关系的表 | 是 | （见 §4.5；或用 `ShowUnrelatedTable`） |
| 86 | 血缘信息 | `ListRelations` | 查询血缘关系 | 是 | （见 §4.5；**注意**：实为关系建模，运行血缘用 `ShowLineage`） |
| 87 | 元数据采集 | `QueryTask` | 查询采集任务列表 | 否 | —（走 SDK/OpenAPI） |
| 88 | 元数据采集 | `JobLog` | 获取采集任务日志 | 否 | —（走 SDK/OpenAPI） |
| 89 | 标签 | `ListCategory` | 查询标签列表 | 是 | `hcloud DataArtsStudio ListCategory --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 90 | 数据地图 | `OpenEntitySearch` | 资产搜索（邀测） | 否 | —（走 SDK/OpenAPI） |
| 91 | 数据地图 | `ListEntityDetails` | 资产详情（邀测） | 是 | （见 #82） |
| 92 | 数据地图 | `ListRelations` | 资产血缘（邀测） | 是 | （见 #86） |
| 93 | 数据地图 | `BatchSyncMetadata` | 批量血缘（邀测） | 是 | `hcloud DataArtsStudio BatchSyncMetadata --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 94 | 数据地图 | `ListAllTables` | 表关联作业算子列表（邀测） | 是 | （见 #53） |
| 95 | 数据地图 | `ShowAssetBrief` | 产出信息（邀测） | 否 | —（走 SDK/OpenAPI） |
| 96 | 数据地图 | `ListEntityDetails` | 批量获取资产信息（邀测） | 是 | （见 #82） |
| 97 | 数据地图 | `ListCatalogTree` | 空间资产目录树（邀测） | 是 | （见 #77） |
| 98 | 数据地图 | `ListLogicEntities` | 获取目录下逻辑实体（邀测） | 是 | `hcloud DataArtsStudio ListLogicEntitys --cli-region={region} --project_id={project_id} --workspace={workspace_id} --catalog_id={catalog_id} --cli-output=json` |
| 99 | 数据地图 | `ListCategory` | 标签分页展示（邀测） | 是 | （见 #89） |

**DMAP 补充 Operation（capabilities 文档与 §1.4 实机确认可用）**：

| API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------------------|------------------|
| `ShowLineage` | 资产血缘查询（Workspace header） | 是 | `hcloud DataArtsStudio ShowLineage --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --direction=BOTH --depth=5 --cli-output=json` |
| `ShowDatamapLineage` | Data Map 血缘（Instance header） | 是 | `hcloud DataArtsStudio ShowDatamapLineage --cli-region={region} --project_id={project_id} --instance={instance_id} --guid={guid} --direction=BOTH --cli-output=json` |
| `ShowLineageBulk` | 批量血缘 | 是 | `hcloud DataArtsStudio ShowLineageBulk --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowUnrelatedTable` | 无血缘表 | 是 | `hcloud DataArtsStudio ShowUnrelatedTable --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type_names.1={entity_type} --limit=100 --offset=0 --cli-output=json` |
| `ShowDataProfile` | 表数据画像 | 是 | `hcloud DataArtsStudio ShowDataProfile --cli-region={region} --project_id={project_id} --workspace={workspace_id} --dw_id={dw_id} --db_type={db_type} --database_name={db} --table_name={tbl} --cli-output=json` |
| `ShowDataPreview` | 数据预览 | 是 | `hcloud DataArtsStudio ShowDataPreview --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowTableData` | 查表数据 | 是 | `hcloud DataArtsStudio ShowTableData --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowDataSets` | 数据集 | 是 | `hcloud DataArtsStudio ShowDataSets --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowQueues` | 队列 | 是 | `hcloud DataArtsStudio ShowQueues --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowNodes` | 节点 | 是 | `hcloud DataArtsStudio ShowNodes --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance={instance_id} --cli-output=json` |

### 4.8 数据服务（25+ 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 100 | API管理 | `ListApis` | 查询API列表 | 是 | `hcloud DataArtsStudio ListApis --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 101 | API管理 | `SearchPublishInfo` | 查看API发布信息 | 是 | `hcloud DataArtsStudio SearchPublishInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --api_id={api_id} --cli-output=json` |
| 102 | API管理 | `SearchDebugInfo` | 查看API调试信息 | 是 | `hcloud DataArtsStudio SearchDebugInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --api_id={api_id} --cli-output=json` |
| 103 | API管理 | `ExportDataServiceExcelTemplate` | 下载API模板 | 是 | `hcloud DataArtsStudio ExportDataServiceExcelTemplate --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 104 | 申请管理 | `ListApply` | 查询申请列表 | 是 | `hcloud DataArtsStudio ListApply --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 105 | 申请管理 | `ShowApply` | 获取申请详情 | 是 | `hcloud DataArtsStudio ShowApplyDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --apply_id={apply_id} --cli-output=json` |
| 106 | 消息管理 | `ListMessage` | 查询消息列表 | 是 | `hcloud DataArtsStudio ListMessage --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 107 | 消息管理 | `ShowMessage` | 获取消息详情 | 是 | `hcloud DataArtsStudio ShowMessageDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --message_id={message_id} --cli-output=json` |
| 108 | 授权管理 | `SearchBindApi` | 查询API已授权的APP | 是 | `hcloud DataArtsStudio SearchBindApi --cli-region={region} --project_id={project_id} --workspace={workspace_id} --api_id={api_id} --cli-output=json` |
| 109 | 授权管理 | `SearchAuthorizeApp` | 查询APP已拥有授权的API | 是 | `hcloud DataArtsStudio SearchAuthorizeApp --cli-region={region} --project_id={project_id} --workspace={workspace_id} --app_id={app_id} --cli-output=json` |
| 110 | 服务目录 | `ListApiCatalogList` | 获取目录下类型列表 | 是 | `hcloud DataArtsStudio ListApiCatalogList --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 111 | 服务目录 | `ListDataServiceMarketApis` | 获取目录下API列表 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 112 | 服务目录 | `ListCatalogList` | 获取目录下目录列表 | 是 | `hcloud DataArtsStudio ListCatalogList --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 113 | 服务目录 | `ListApiCatalogList` | 查询服务目录 | 是 | （见 #110） |
| 114 | 服务目录 | `SearchIdByPath` | 通过路径获取ID | 是 | `hcloud DataArtsStudio SearchIdByPath --cli-region={region} --project_id={project_id} --workspace={workspace_id} --path={path} --cli-output=json` |
| 115 | 服务目录 | `SearchIdByPath` | 通过ID获取路径 | 是 | （见 #114） |
| 116 | 网关管理 | `ListApicInstances` | 获取网关实例(专享版) | 是 | `hcloud DataArtsStudio ListApicInstances --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 117 | 网关管理 | `ListApicGroups` | 获取网关分组 | 是 | `hcloud DataArtsStudio ListApicGroups --cli-region={region} --project_id={project_id} --workspace={workspace_id} --apig_instance_id={apig_instance_id} --cli-output=json` |
| 118 | 应用管理 | `ListApps` | 查询应用列表 | 是 | `hcloud DataArtsStudio ListApps --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 119 | 应用管理 | `ShowApp` | 查询应用详情 | 是 | `hcloud DataArtsStudio ShowAppInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --app_id={app_id} --cli-output=json` |
| 120 | 总览 | `ListApisTop` | 查询开发指标 | 是 | `hcloud DataArtsStudio ListApisTop --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --start_time={start_ms} --end_time={end_ms} --time_unit=HOUR --top_num=10 --order_by=FAIL_RATE --cli-output=json` |
| 121 | 总览 | `ListAppsTop` | 查询调用指标 | 是 | `hcloud DataArtsStudio ListAppsTop --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --start_time={start_ms} --end_time={end_ms} --top_num=10 --cli-output=json` |
| 122 | 总览 | `ListApiTopN` | 查询API服务TopN | 是 | `hcloud DataArtsStudio ListApiTopN --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --cli-output=json` |
| 123 | 总览 | `ListAppsTop` | 查询APP服务TopN | 是 | （见 #121） |
| 124 | 总览 | `ListApis` | 查询API统计数据详情 | 是 | （见 #100） |
| 125 | 总览 | `ListApps` | 查询APP统计数据详情 | 是 | （见 #118） |
| 126 | 总览 | `ListApis` | 查询API仪表板数据详情 | 是 | `hcloud DataArtsStudio ShowApisDashboard --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --cli-output=json` |
| 127 | 总览 | `ListApps` | 查询APP仪表板数据详情 | 是 | `hcloud DataArtsStudio ShowAppsDashboard --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --cli-output=json` |
| 128 | 集群管理 | `ListDataServiceInstancesOverview` | 查询集群概览 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 129 | 集群管理 | `ListDataServiceInstancesDetail` | 查询集群详情 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 130 | 集群管理 | `ListDataServiceInstancesDetail` | 查询指定集群详情 | 否 | （同 #129） |
| 131 | 集群管理 | `ListDataServiceInstanceAccesslogs` | 查询访问日志 | 否 | —（走 SDK/OpenAPI 或关联 LTS） |

### 4.9 数据安全 DLS（30+ 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 132 | 权限管理 | `ListSecurityPermissionSets` | 查询权限集列表 | 是 | `hcloud DataArtsStudio ListSecurityPermissionSets --cli-region={region} --project_id={project_id} --workspace={workspace_id} --limit=100 --offset=0 --cli-output=json` |
| 133 | 权限管理 | `ListSecurityPermissionSetMembers` | 查询权限集成员 | 是 | `hcloud DataArtsStudio ListSecurityPermissionSetMembers --cli-region={region} --project_id={project_id} --workspace={workspace_id} --permission_set_id={ps_id} --cli-output=json` |
| 134 | 权限管理 | `ListSecurityPermissionSetPermissions` | 查询权限集权限 | 是 | `hcloud DataArtsStudio ListSecurityPermissionSetPermissions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --permission_set_id={ps_id} --cli-output=json` |
| 135 | 权限管理 | `ListSecurityDatasourceConfigurations` | 查询数据源可配置权限 | 是 | `hcloud DataArtsStudio ListSecurityDatasourceConfigurations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 136 | 权限管理 | `ListSecurityDatasourceUrls` | 查询权限集URL信息 | 是 | `hcloud DataArtsStudio ListSecurityDatasourceUrls --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 137 | 权限管理 | `ListSecurityDatasourceActions` | 查询数据操作信息 | 是 | `hcloud DataArtsStudio ListSecurityDatasourceActions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 138 | 权限管理 | `ListSecurityUserTablePermission` | 查询用户对表的权限 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 139 | 权限管理 | `ListSecurityMemberTablePermission` | 查询用户表权限清单 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 140 | 权限管理 | `ListSecurityMemberPermission` | 查询当前用户权限 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 141 | 识别规则 | `ListSecurityDataClassificationRules` | 查询识别规则列表 | 是 | `hcloud DataArtsStudio ListSecurityDataClassificationRules --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 142 | 识别规则 | `ListSecurityDataClassificationRules` | 查询特定识别规则 | 是 | （见 #141，加 `--rule_id={rule_id}`） |
| 143 | 规则分组 | `ListSecurityDataClassificationRuleGroups` | 查询规则组列表 | 是 | `hcloud DataArtsStudio ListSecurityDataClassificationRuleGroups --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 144 | 数据权限查询 | `ListSecurityRoleActions` | 查询角色对库表的可配置操作权限 | 是 | `hcloud DataArtsStudio ListSecurityRoleActions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 145 | 数据密级 | `ListSecuritySecrecyLevels` | 获取数据密级 | 是 | `hcloud DataArtsStudio ListSecuritySecrecyLevels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 146 | 数据密级 | `ListSecuritySecrecyLevels` | 查询数据密级列表 | 是 | （见 #145） |
| 147 | 权限应用 | `ListSecurityDlfDataWareHouses` | 查询数据开发细粒度连接列表 | 是 | `hcloud DataArtsStudio ListSecurityDlfDataWareHouses --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 148 | 敏感数据分布 | `ListSecuritySensitiveDataOverviews` | 查询敏感数据发现概览结果 | 是 | `hcloud DataArtsStudio ListSecuritySensitiveDataOverviews --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 149 | 敏感数据分布 | `ListSecuritySensitiveDataDetails` | 查询敏感数据发现详情 | 是 | `hcloud DataArtsStudio ListSecuritySensitiveDataDetails --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 150 | 用户同步 | `ListSecurityMemberSyncTasks` | 查询用户同步列表 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 151 | 用户同步 | `ListSecurityMemberSyncTasks` | 查询单个用户同步任务 | 否 | （同 #150） |
| 152 | 队列权限 | `ListSecurityAssignedQueues` | 查询队列资源 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 153 | 数据分类 | `ListSecurityDataCategories` | 查询数据分类列表 | 是 | `hcloud DataArtsStudio ListSecurityDataCategories --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 154 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询不合理权限配置 | 是 | `hcloud DataArtsStudio ListSecurityUnreasonablePermissions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --diagnose_id={diagnose_id} --datasource_type=HIVE --limit=100 --offset=0 --cli-output=json` |
| 155 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询数据权限控制模块诊断结果 | 是 | （见 #154；`diagnose_id` 须已存在，创建诊断任务属写操作） |
| 156 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询敏感数据保护模块诊断结果 | 是 | （见 #154） |
| 157 | 安全诊断 | `ListSecurityUnreasonablePermissions` | 查询数据源防护模块诊断结果 | 是 | （见 #154） |
| 158 | 安全诊断 | `ListSecurityDynamicMaskingPolicies` | 查询未进行静态脱敏任务的表信息 | 是 | `hcloud DataArtsStudio ListSecurityDynamicMaskingPolicies --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 159 | 空间资源权限 | `ListSecurityResourcePermissions` | 查询资源权限策略 | 是 | `hcloud DataArtsStudio ListSecurityResourcePermissions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 160 | 安全管理员 | `ShowSecurityAdmin` | 查看安全管理员 | 是 | `hcloud DataArtsStudio ShowSecurityAdmin --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| 161 | 动态脱敏 | `ListSecurityDynamicMaskingPolicies` | 查询动态数据脱敏策略列表 | 是 | （见 #158） |
| 162 | 权限审批 | `ListSecurityTableApprovers` | 获取表权限审批人列表 | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| 163 | 权限审批 | `ListSecurityApprovals` | 获取审批工单列表 | 是 | `hcloud DataArtsStudio ListSecurityApprovals --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

---

## 5. LTS 只读 API（18 个）

| # | 分类 | API 接口名 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|------|-----------|------|------------------|------------------|
| 1 | 日志组管理 | `ListLogGroups` | 查询日志组列表 | 是 | `hcloud LTS ListLogGroups --cli-region={region} --project_id={project_id} --cli-output=json` |
| 2 | 日志流管理 | `ListLogStream` | 查询日志流列表 | 是 | `hcloud LTS ListLogStream --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --cli-output=json` |
| 3 | 日志流管理 | `ListLogStreamIndex` | 查询日志流索引 | 是 | `hcloud LTS ListLogStreamIndex --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --cli-output=json` |
| 4 | 日志查询 | `ListLogs` | 查询日志内容 | 是 | `hcloud LTS ListLogs --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --start_time={start_ms} --end_time={end_ms} --keywords=ERROR --limit=100 --is_desc=true --search_type=init --cli-output=json` |
| 5 | 日志查询 | `ListLogContext` | 查询日志上下文 | 是 | `hcloud LTS ListLogContext --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --line_num={line_num} --backwards_size=100 --forwards_size=100 --cli-output=json` |
| 6 | 日志查询 | `ListLogHistogram` | 查询日志直方图 | 是 | `hcloud LTS ListLogHistogram --cli-region={region} --project_id={project_id} --group_id={log_group_id} --stream_id={log_stream_id} --start_time={start_ms} --end_time={end_ms} --key_word=ERROR --step_interval={step_ms} --cli-output=json` |
| 7 | 日志查询 | `ListQueryStructuredLogs` | 查询结构化日志 | 是 | `hcloud LTS ListQueryStructuredLogs --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --start_time={start_ms} --end_time={end_ms} --sql_expression={sql_expression} --original_content=false --cli-output=json` |
| 8 | 搜索条件 | `ListSearchCriterias` | 查询搜索条件 | 是 | `hcloud LTS ListQueryAllSearchCriterias --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --cli-output=json` |
| 9 | 主机组管理 | `ListHostGroup` | 查询主机组列表 | 是 | `hcloud LTS ListHostGroup --cli-region={region} --project_id={project_id} --cli-output=json` |
| 10 | 主机组管理 | `ListHost` | 查询主机列表 | 是 | `hcloud LTS ListHost --cli-region={region} --project_id={project_id} --host_group_id={host_group_id} --cli-output=json` |
| 11 | 日志接入配置 | `ListAccessConfig` | 查询日志接入配置 | 是 | `hcloud LTS ListAccessConfig --cli-region={region} --project_id={project_id} --cli-output=json` |
| 12 | 日志转储 | `ListTransfers` | 查询日志转储配置 | 是 | `hcloud LTS ListTransfers --cli-region={region} --project_id={project_id} --cli-output=json` |
| 13 | 结构化配置 | `ListStructTemplate` | 查询结构化模板 | 是 | `hcloud LTS ListStructTemplate --cli-region={region} --project_id={project_id} --cli-output=json` |
| 14 | 通知模板 | `ListNotificationTemplate` | 查询通知模板列表 | 是 | `hcloud LTS ListNotificationTemplate --cli-region={region} --project_id={project_id} --cli-output=json` |
| 15 | 通知模板 | `ShowNotificationTemplate` | 查看通知模板详情 | 是 | `hcloud LTS ShowNotificationTemplate --cli-region={region} --project_id={project_id} --template_id={template_id} --cli-output=json` |
| 16 | 其他 | `GetAdminConfig` | 获取管理员配置 | 是 | `hcloud LTS ShowAdminConfig --cli-region={region} --project_id={project_id} --cli-output=json` |
| 17 | 日志汇聚 | `GetLogConvergeConfig` | 获取日志汇聚配置 | 是 | `hcloud LTS ShowLogConvergeConfig --cli-region={region} --project_id={project_id} --cli-output=json` |
| 18 | 日志汇聚 | `GetMemberGroupAndStream` | 获取成员组和日志流 | 是 | `hcloud LTS ShowMemberGroupAndStream --cli-region={region} --project_id={project_id} --cli-output=json` |

---

## 6. DGC（旧版 service）—— 数据源连接管理（6 个）

> DGC 是 DataArts Studio 旧版 service 名。当前 `hcloud DGC` 仅暴露 6 个 Connection 操作，未迁移到 `DataArtsStudio` service。公共参数：`--cli-region`（必填）、`--project_id`（path 必填）、`--workspace`（header，工作空间 ID）。

| # | API 接口名 | 方法 | 说明 | KooCLI中是否支持 | Koocli的指令参考 |
|---|-----------|------|------|------------------|------------------|
| 1 | `CreateConnection` | POST | 新建连接 | 是（写） | `hcloud DGC CreateConnection --cli-region={region} --project_id={project_id} --workspace={workspace_id} --name={name} --type={type} --config='{...}' --dryrun` |
| 2 | `UpdateConnection` | PUT | 更新连接 | 是（写） | `hcloud DGC UpdateConnection --cli-region={region} --project_id={project_id} --workspace={workspace_id} --connection_name={name} --name={name} --type={type} --config='{...}' --dryrun` |
| 3 | `DeleteConnction` | DELETE | 删除连接（**接口名拼写缺 `e`**） | 是（写） | `hcloud DGC DeleteConnction --cli-region={region} --project_id={project_id} --workspace={workspace_id} --connection_name={name} --dryrun` |
| 4 | `ShowConnection` | GET | 查连接详情 | 是 | `hcloud DGC ShowConnection --cli-region={region} --project_id={project_id} --workspace={workspace_id} --connection_name={name} --cli-output=json` |
| 5 | `ListConnections` | GET | 列连接（分页） | 是 | `hcloud DGC ListConnections --cli-region={region} --project_id={project_id} --workspace={workspace_id} --limit=100 --offset=0 --cli-output=json` |
| 6 | `ExportConnections` | POST | 导出全部连接 | 是 | `hcloud DGC ExportConnections --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

> **坑**：`DeleteConnction` 接口名拼写有误（缺 `e`），KooCLI 按精确匹配分发，写 `DeleteConnection` 会报 operation not found。

---

## 7. 按观测用途分类汇总

### 作业状态与运行监控（Agent 巡检核心）

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------|------------------|------------------|
| `ListFactoryTaskOverview` | DataArts V2 | 作业任务统计概览 | 是 | `hcloud DataArtsStudio ListFactoryTaskOverview --cli-region={region} --project_id={project_id} --workspace={workspace_id} --query_days=today --cli-output=json` |
| `ListFactoryJobs` | DataArts V2 | 作业列表清单 | 否 | —（走 SDK/OpenAPI） |
| `ListFactoryJobInstancesByName` | DataArts V2 | 按作业名查实例详情 | 是 | `hcloud DataArtsStudio ListFactoryJobInstancesByName --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --status=fail --cli-output=json` |
| `ShowJobList` | MRS V2 | MRS 作业列表 | 是 | `hcloud MRS ShowJobExeListNew --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_result=FAILED --cli-output=json` |
| `ShowSingleJob` | MRS V2 | MRS 单作业详情 | 是 | `hcloud MRS ShowSingleJobExe --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id} --cli-output=json` |
| `ShowSqlResultWithJob` | MRS V2 | MRS SQL 结果 | 是 | `hcloud MRS ShowSqlResultWithJob --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id} --cli-output=json` |
| `ShowJobStatus` | DataArts CDM | CDM 作业状态 | 是 | `hcloud CDM ShowJobStatus --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_name={job_name} --cli-output=json` |
| `ShowSubmissions` | DataArts CDM | CDM 作业执行历史 | 是 | `hcloud CDM ShowSubmissions --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --jname={job_name} --cli-output=json` |
| `ShowInstanceLog` | DataArts V2 | 实例运行日志 | 是 | `hcloud DataArtsStudio ShowInstanceLog --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={instance_id} --task_id={task_id} --cli-output=json` |
| `ShowRealTimeJobStatus` | DataArts V1 | 实时作业运行状态 | 否 | —（走 SDK/OpenAPI） |

### 告警与通知

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------|------------------|------------------|
| `ListFactoryAlarmInfo` | DataArts V2 | 告警信息 | 是 | `hcloud DataArtsStudio ListFactoryAlarmInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --start_time={start_ms} --end_time={end_ms} --cli-output=json` |
| `ListFactoryAlarmRules` | DataArts V2 | 通知规则配置 | 是 | `hcloud DataArtsStudio ListFactoryAlarmRules --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSearchFactoryEvents` | DataArts V2 | 基线事件 | 是 | `hcloud DataArtsStudio ListSearchFactoryEvents --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --start_time={start_ms} --end_time={end_ms} --type=ERROR --cli-output=json` |

### 集群与节点监控

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------|------------------|------------------|
| `ListClusters` | MRS V1.1 | 集群列表 | 是 | `hcloud MRS ListClusters --cli-region={region} --project_id={project_id} --clusterState=abnormal --currentPage=1 --pageSize=100 --cli-output=json` |
| `ShowClusterDetails` | MRS V1.1 | 集群详情 | 是 | `hcloud MRS ShowClusterDetails --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| `ListNodes` | MRS V2 | 节点列表 | 是 | `hcloud MRS ListNodes --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --limit=100 --offset=1 --cli-output=json` |
| `ListHosts` | MRS V1.1 | 主机列表 | 是 | `hcloud MRS ListHosts --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| `ShowAutoScalingPolicy` | MRS V2 | 弹性伸缩策略 | 是 | `hcloud MRS ShowAutoScalingPolicy --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| `ListClusters` | DataArts CDM | CDM 集群列表 | 是 | `hcloud CDM ListClusters --cli-region={region} --project_id={project_id} --cli-output=json` |
| `ShowClusterDetail` | DataArts CDM | CDM 集群详情 | 是 | `hcloud CDM ShowClusterDetail --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |

### 日志查询

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------|------------------|------------------|
| `ListLogs` | LTS | 日志内容查询 | 是 | `hcloud LTS ListLogs --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --start_time={start_ms} --end_time={end_ms} --keywords=ERROR --cli-output=json` |
| `ListLogContext` | LTS | 日志上下文查询 | 是 | `hcloud LTS ListLogContext --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --line_num={line_num} --cli-output=json` |
| `ListLogHistogram` | LTS | 日志直方图 | 是 | `hcloud LTS ListLogHistogram --cli-region={region} --project_id={project_id} --group_id={log_group_id} --stream_id={log_stream_id} --start_time={start_ms} --end_time={end_ms} --key_word=ERROR --cli-output=json` |
| `ListQueryStructuredLogs` | LTS | 结构化日志查询 | 是 | `hcloud LTS ListQueryStructuredLogs --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --sql_expression={sql_expression} --cli-output=json` |
| `ListDataServiceInstanceAccesslogs` | DataArts 数据服务 | API 访问日志 | 否 | —（走 SDK/OpenAPI 或关联 LTS） |
| `JobLog` | DataArts DMAP | 元数据采集任务日志 | 否 | —（走 SDK/OpenAPI） |

### 数据质量与报告

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------|------------------|------------------|
| `ShowQualityReportOverview` | DataArts DQC | 质量报告概览 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportTrend` | DataArts DQC | 质量趋势 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportRuleScore` | DataArts DQC | 规则评分 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportTechnicalReport` | DataArts DQC | 技术报告 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportBusinessReport` | DataArts DQC | 业务报告 | 否 | —（走 SDK/OpenAPI） |

### 资产与血缘

| API 接口名 | 服务 | 用途 | KooCLI中是否支持 | Koocli的指令参考 |
|-----------|------|------|------------------|------------------|
| `SearchDwByType` | DataArts DMAP | 技术资产 | 是 | `hcloud DataArtsStudio SearchDwByType --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type={type} --cli-output=json` |
| `ListBusiness` | DataArts DMAP | 业务资产 | 是 | `hcloud DataArtsStudio ListBusiness --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListRelations` | DataArts DMAP | 血缘关系（实为关系建模） | 是 | `hcloud DataArtsStudio ListRelations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json`（运行血缘用 `ShowLineage`） |
| `ShowLineage` | DataArts DMAP | 资产血缘（Workspace header） | 是 | `hcloud DataArtsStudio ShowLineage --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --direction=BOTH --depth=5 --cli-output=json` |
| `ShowDatamapLineage` | DataArts DMAP | Data Map 血缘（Instance header） | 是 | `hcloud DataArtsStudio ShowDatamapLineage --cli-region={region} --project_id={project_id} --instance={instance_id} --guid={guid} --direction=BOTH --cli-output=json` |
| `OpenEntitySearch` | DataArts DMAP | 资产搜索（邀测） | 否 | —（走 SDK/OpenAPI） |
| `ListEntityDetails` | DataArts DMAP | 资产详情（邀测） | 是 | `hcloud DataArtsStudio ListEntityDetails --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --cli-output=json` |

---

## 8. 鉴权方式

| 服务 | 鉴权 | 凭证 | KooCLI中是否支持 |
|------|------|------|------------------|
| MRS 公有云 API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| DataArts Studio API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| LTS API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| DGC API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |

> 所有只读 API 均使用华为云 IAM AK/SK 鉴权，无需 MRS Manager Basic Auth。KooCLI 通过 `--cli-profile` 读取本地 profile，不在命令行暴露 AK/SK。

---

## 9. SDK 包对应关系

| 服务 | SDK 包路径 | Go 模块 | KooCLI 服务名 |
|------|-----------|---------|--------------|
| MRS | `services/mrs/v1` `services/mrs/v2` | `huaweicloud-sdk-go-v3/services/mrs` | MRS |
| DataArts Studio | `services/dataartsstudio/v1` | `huaweicloud-sdk-go-v3/services/dataartsstudio` | DataArtsStudio |
| CDM | `services/cdm/v1` | `huaweicloud-sdk-go-v3/services/cdm` | CDM |
| LTS | `services/lts/v2` | `huaweicloud-sdk-go-v3/services/lts` | LTS |
| DGC | `services/dgc/v1` | `huaweicloud-sdk-go-v3/services/dgc` | DGC |

> SDK 源码：https://github.com/huaweicloud/huaweicloud-sdk-go-v3

---

## 10. 附录：SDK 与 KooCLI 命名差异对照

> 调用时须使用 KooCLI Operation 名（右列），SDK 名（左列）仅用于对照。本次复核新增/订正条目标 ✚/✎。

| 文档中 SDK 名称 | KooCLI 对应操作名 | 服务 | 说明 |
|----------------|-------------------|------|------|
| `ShowJobList` | `ShowJobExeListNew` | MRS | 作业列表查询 |
| `ShowSingleJob` | `ShowSingleJobExe` | MRS | 单作业详情查询 |
| `ListClusterSyncTaskStatus` | `ListAsyncTaskStatus` | MRS | IAM同步任务状态 |
| `ListClusterSyncStatus` | `ListSyncStatus` | MRS | 集群IAM同步情况 |
| `ShowDefaultTagStatus` | —（不支持） | MRS | ✎ 原映射 `ShowTagStatus` 实机同样不支持，改判否 |
| `ShowTagQuota` | —（不支持） | MRS | ✚ 实机不支持，改判否 |
| `ShowQualityTask` | `ShowQualityTaskDetail` | DataArtsStudio | 质量作业详情 |
| `ShowConsistencyTask` | `ShowConsistencyTaskDetail` | DataArtsStudio | 对账作业详情 |
| `ShowApply` | `ShowApplyDetail` | DataArtsStudio | 申请详情 |
| `ShowMessage` | `ShowMessageDetail` | DataArtsStudio | 消息详情 |
| `ShowApp` | `ShowAppInfo` | DataArtsStudio | 应用详情 |
| `ListLogicEntities` | `ListLogicEntitys` | DataArtsStudio | ✚ 逻辑实体列表（注意复数形式） |
| `ListSearchCriterias` | `ListQueryAllSearchCriterias` | LTS | 搜索条件查询 |
| `GetAdminConfig` | `ShowAdminConfig` | LTS | Get→Show 命名差异 |
| `GetLogConvergeConfig` | `ShowLogConvergeConfig` | LTS | Get→Show 命名差异 |
| `GetMemberGroupAndStream` | `ShowMemberGroupAndStream` | LTS | Get→Show 命名差异 |

---

## 11. 附录：写操作边界（仅列骨架，不纳入只读计数）

> 以下 Operation 已在 KooCLI 7.2.12 注册，但属 W1/W2 写操作。本清单只给调用骨架，不授权默认执行；执行前必须 `--dryrun` 校验 + 用户明确确认 + 影响评估。

| API 接口名 | 服务 | 读写等级 | Koocli的指令参考 |
|-----------|------|---------|------------------|
| `RetryFactoryJobInstance` | DataArtsStudio | W1 | `hcloud DataArtsStudio RetryFactoryJobInstance --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --retry_location={retry_location} --task_retrys.1.job_id={job_id} --task_retrys.1.plan_time={plan_time_ms} --task_retrys.1.submit_time={submit_time_ms}` |
| `CreateFactorySupplementDataInstance` | DataArtsStudio | W1 | `hcloud DataArtsStudio CreateFactorySupplementDataInstance --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --name={name} --job_name={job_name} --start_date={start_date} --end_date={end_date} --parallel={parallel} --is_stop_when_fail=true` |
| `StopFactorySupplementDataInstance` | DataArtsStudio | W1 | `hcloud DataArtsStudio StopFactorySupplementDataInstance --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_name={supplement_instance_name}` |
| `DeployFactoryPackages` | DataArtsStudio | W1 | `hcloud DataArtsStudio DeployFactoryPackages --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --package_ids.1={pkg_id} --startup_mode={mode}` |
| `CancelFactoryPackages` | DataArtsStudio | W1 | `hcloud DataArtsStudio CancelFactoryPackages --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --package_ids.1={pkg_id}` |
| `StopJob` | MRS | W1 | `hcloud MRS StopJob --dryrun --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id}` |
| `StartJob` / `StopJob` | CDM | W1 | `hcloud CDM StartJob --dryrun --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_name={job_name}` |

> MRS 组件滚动重启、节点隔离、HDFS 数据恢复在 KooCLI 7.2.12 无对应已验证 Operation，保留为 Manager/控制台人工操作，不得自行拼接。

---

> 版本基准：KooCLI 7.2.12。华为云 API 会随版本迭代增删操作，使用前可用 `hcloud <Service> --help` 核对当前可用操作清单，或 `hcloud <Service> <Operation> --help` 核对参数。
