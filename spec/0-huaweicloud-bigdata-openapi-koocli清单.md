# 华为云 MRS / DataArts / LTS 只读 OpenAPI 清单

> 筛选标准：仅包含不产生数据写操作的 API（GET 方法，或功能为查询/获取/展示/导出/列表/搜索/查看）
> API 名称列已替换为 SDK 实际接口函数名（PascalCase）
> 数据来源：huaweicloud-sdk-go-v3 SDK model request 文件
> 更新时间：2026-07-24
> **KooCLI 支持状态**：基于 KooCLI v7.2.12 已注册 API 比对，2026-07-31 实机复核刷新
> **Koocli的指令参考**：给出 `hcloud` 调用骨架（关键参数 + `--cli-output=json`），占位符见 §1 占位符约定；写操作仅给骨架，不授权默认执行
> **业务域分层**：DataArts Studio 部分按 `DataArts-Agent-Unified-KB/` 的 10 业务域 × 35 能力卡重组，每节标注 KB 域索引与能力卡路径

---

## 0. 本次整理方法与主要修正

**整理方法**：以 `DataArts-Agent-Unified-KB/` 的业务域分层知识包为骨架，将原按 SDK 包（V1/V2/管理中心/数据架构/…）组织的 DataArts API 重新映射到 10 个业务域 × 35 张能力卡。MRS / CDM / LTS / DGC（旧版 service）不在 KB 覆盖范围内，保持原结构。KB 的 `05-governance/operation-map.json` 提供每个 Operation 的风险等级（read / write / execute / destructive / privileged）与映射状态（exact / alias / composite / unresolved）。

**复核方法**：对每个 Operation 执行 `hcloud <Service> <Operation> --help`，按是否报 `Operation ... is not supported` 判定 KooCLI 支持状态；服务级操作清单取自 `hcloud <Service> --help`（DataArtsStudio 350 个、MRS 52 个、CDM 28 个、LTS 83 个、DGC 7 个）。

**主要修正（相对 2026-07-25 版本）**：

1. **原标"是"实机不支持，改判"否"**（共 16 个）：
   - DataArts：`ListDataconnections`、`ShowDataconnection`、`ListWorkspaceRoles`、`ListWorkspaceusers`、`ListQualityTaskLists`、`ListDataServiceMarketApis`、`ListDataServiceInstancesOverview`、`ListDataServiceInstancesDetail`、`ListSecurityUserTablePermission`、`ListSecurityMemberTablePermission`、`ListSecurityMemberPermission`、`ListSecurityMemberSyncTasks`、`ListSecurityAssignedQueues`、`ListSecurityTableApprovers`
   - DataArts（据《运维场景整理》§1.4）：`ListWorkspacesForUser`、`ListManagerWorkSpaces`
   - MRS：`ShowDefaultTagStatus`、`ShowTagQuota`（原附录把 `ShowDefaultTagStatus` 映射到 `ShowTagStatus`，但 `ShowTagStatus` 同样不支持，本次一并改判"否"并订正附录）
2. **SDK 名 vs KooCLI Operation 名差异**（已支持，但调用名不同，见 §11）：`ShowQualityTask`→`ShowQualityTaskDetail`、`ShowConsistencyTask`→`ShowConsistencyTaskDetail`、`ShowApply`→`ShowApplyDetail`、`ShowMessage`→`ShowMessageDetail`、`ShowApp`→`ShowAppInfo`、`ListLogicEntities`→`ListLogicEntitys`、`ListClusterSyncTaskStatus`→`ListAsyncTaskStatus`、`ListClusterSyncStatus`→`ListSyncStatus`、`ListSearchCriterias`→`ListQueryAllSearchCriterias`、`GetAdminConfig`→`ShowAdminConfig`、`GetLogConvergeConfig`→`ShowLogConvergeConfig`、`GetMemberGroupAndStream`→`ShowMemberGroupAndStream`
3. **据《运维场景整理》§1.4 与 capabilities 文档补充可用 Operation**：`ListFactorySearchBaselineInstances`（基线实例）、`ShowInstanceLog`/`ShowInstanceInfos`/`ShowInstanceResult`（实例日志/信息/结果）、`ShowLineage`/`ShowDatamapLineage`/`ShowLineageBulk`（血缘）、`ShowFactoryFullText`（全文检索）、`ShowDataProfile`/`ShowDataPreview`/`ShowTableData`/`ShowDataSets`（数据探查）、`ShowQueues`/`ShowNodes`/`BatchSyncMetadata`（元数据/队列/节点）、`ListFactoryAlarmRules`（告警规则）
4. **写操作边界**：`RetryFactoryJobInstance`、`CreateFactorySupplementDataInstance`、`StopFactorySupplementDataInstance`、`DeployFactoryPackages`、`CancelFactoryPackages` 等已注册，但属 W1/W2 写操作，本清单只给骨架、不纳入只读计数，执行前须 `--dryrun` + 用户确认
5. **DGC 旧版 service**：`hcloud DGC` 仅 6 个 Connection 操作（`CreateConnection`/`UpdateConnection`/`DeleteConnction`/`ShowConnection`/`ListConnections`/`ExportConnections`），未迁移到 `DataArtsStudio`；`DeleteConnction` 接口名拼写有误（缺 `e`），须原样使用
6. **KB unresolved 标注**：KB `05-governance/unresolved-operations.json` 标记 12 个 Operation 在 API 事实层未找到可靠对应（`ListDatabases`/`ListSchemas`/`ListColumns`/`ListDataTables`/`ListFactorySearchBaselineInstances` 等），本清单以实机复核为准，KB unresolved 仅作参考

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
| CDM | 10 | 10 | 100% | 10 | 100% |
| DataArts Studio | 300+ | 180+ | ~60% | 139 | 77% |
| LTS | 60+ | 18 | ~30% | 18 | 100% |
| DGC（旧版） | 6 | 2 | — | 6 | 100% |
| **合计** | **420+** | **236+** | **~56%** | **198** | **~84%** |

> 说明：KooCLI 支持数按本清单"是"口径统计；DataArts 较 2026-07-25 版下调 15 个（原误标"是"改"否"），MRS 下调 2 个。命名差异（SDK 名 ≠ KooCLI Operation 名）仍计为支持，调用时须用 KooCLI 名。

### DataArts Studio 按 KB 业务域分布

| KB 业务域 | 能力卡数 | 只读 API 数 | KooCLI 支持数 | KB 域索引 |
|----------|---------|------------|--------------|----------|
| 实例与工作空间管理 | 3 | 6 | 2 | `01-domain/workspace-management.md` |
| 数据开发 Factory | 6 | 19 | 14 | `01-domain/data-development.md` |
| 数据设计 Design | 5 | 33 | 33 | `01-domain/data-design.md` |
| 数据服务 DataService | 4 | 25 | 20 | `01-domain/data-service.md` |
| 数据治理 Security | 6 | 32 | 22 | `01-domain/data-security.md` |
| 数据质量 Quality | 1 | 20 | 8 | `01-domain/data-quality.md` |
| 数据资产与血缘 | 1 | 25 | 20 | `01-domain/data-assets-lineage.md` |
| 数据探查与预览 | 1 | 4 | 4 | `01-domain/data-profile.md` |
| 元数据与连接 | 3 | 12 | 8 | `01-domain/metadata-connection.md` |
| DGC 兼容能力 | 5 | 13 | 2 | `01-domain/legacy-dgc.md` |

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

## 4. CDM 只读 API（10 个）

> SDK 包：`services/cdm/v1`｜KB 未覆盖，独立 service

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

---

## 5. DataArts Studio 只读 API（180+ 个）— 按 KB 业务域

> KB 知识包：`DataArts-Agent-Unified-KB/`｜Agent 读取顺序：`00-entry → 01-domain → 02-capability → 04-api`
> 风险等级来自 KB `05-governance/operation-map.json`：read（只读）/ write（写入）/ execute（执行）/ destructive（破坏性）/ privileged（提权）

### 5.1 实例与工作空间管理（workspace-management）

> KB 域索引：`01-domain/workspace-management.md`｜能力卡：3 张

#### 1 实例（`02-capability/workspace-management.1-实例.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListDataArtsStudioInstances` | 获取实例列表 | read | 是 | `hcloud DataArtsStudio ListDataArtsStudioInstances --cli-region={region} --project_id={project_id} --limit=100 --offset=0 --cli-output=json` |

#### 2 工作空间 CRUD（`02-capability/workspace-management.2-工作空间-crud.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListWorkspaces` | 获取工作空间列表 | read | 是 | `hcloud DataArtsStudio ListWorkspaces --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json`（**坑**：实为查询当前空间的模型工作区，不能用于 Workspace ID 发现） |
| `ListManagerWorkSpaces` | 获取单个工作空间信息 | read | 否 | —（KooCLI 7.2.12 不支持，走 SDK/OpenAPI） |

#### 3 工作空间用户与角色（`02-capability/workspace-management.3-工作空间用户与角色-v3-新增.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListWorkspacesForUser` | 获取用户有权限的工作空间 | read | 否 | —（KooCLI 7.2.12 不支持，走 SDK/OpenAPI；Workspace ID 须由控制台/配置/SDK 获取） |
| `ListWorkspaceRoles` | 获取工作空间用户角色 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListWorkspaceusers` | 获取工作空间用户信息 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |

### 5.2 数据开发 Factory（data-development）

> KB 域索引：`01-domain/data-development.md`｜能力卡：6 张

#### 1 作业与脚本（`02-capability/data-development.1-作业与脚本.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListFactoryScripts` | 查询指定版本脚本信息 | read | 是 | `hcloud DataArtsStudio ListFactoryScripts --cli-region={region} --project_id={project_id} --workspace={workspace_id} --script_name={script_name} --cli-output=json` |
| `ShowFactoryFullText` | 全文检索作业/节点/脚本 | read | 是 | `hcloud DataArtsStudio ShowFactoryFullText --cli-region={region} --project_id={project_id} --workspace={workspace_id} --search_text={text} --doc_types.1=JOB --cli-output=json` |

#### 2 实例查询与日志（运维核心）（`02-capability/data-development.2-实例查询与日志-运维核心.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListFactoryJobInstancesByName` | 精确查询作业实例列表 | read | 是 | `hcloud DataArtsStudio ListFactoryJobInstancesByName --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --status=fail --min_plan_time={start_ms} --max_plan_time={end_ms} --limit=1000 --offset=0 --cli-output=json` |
| `ShowInstanceInfos` | 按 node 查实例信息 | read | 是 | `hcloud DataArtsStudio ShowInstanceInfos --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --task_id={task_id} --cli-output=json` |
| `ShowInstanceLog` | 拉实例运行日志 | read | 是 | `hcloud DataArtsStudio ShowInstanceLog --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={instance_id} --task_id={task_id} --cli-output=json` |
| `ShowInstanceResult` | 查实例执行结果 | read | 是 | `hcloud DataArtsStudio ShowInstanceResult --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={instance_id} --limit=100 --offset=0 --cli-output=json` |
| `ListFactoryTaskOverview` | 查询实例运行状态 | read | 是 | `hcloud DataArtsStudio ListFactoryTaskOverview --cli-region={region} --project_id={project_id} --workspace={workspace_id} --is_own=false --query_days=today --cli-output=json` |
| `ListFactoryTaskCompletion` | 查询任务完成情况 | read | 是 | `hcloud DataArtsStudio ListFactoryTaskCompletion --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type={task_type} --cli-output=json` |
| `ListJobInstances` | 查询作业实例列表（V1） | read | 否 | —（走 SDK/OpenAPI；用 V2 `ListFactoryJobInstancesByName` 替代） |

#### 3 重跑 / 补数据 / 停止（`02-capability/data-development.3-重跑-补数据-停止.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ShowFactorySupplementData` | 查补数据实例详情 | read | 是 | `hcloud DataArtsStudio ShowFactorySupplementData --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_name={supplement_instance_name} --cli-output=json` |
| `ListFactorySupplementDataInstance` | 查询补数据实例列表 | read | 否 | —（走 SDK/OpenAPI；`ShowFactorySupplementData` 可查单个补数据详情） |

> 写操作 `RetryFactoryJobInstance`/`CreateFactorySupplementDataInstance`/`StopFactorySupplementDataInstance`/`ExecuteTaskAction` 见 §12 写操作边界。

#### 4 发布包（`02-capability/data-development.4-发布包.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListFactoryPendingItems` | 查询待发布包列表 | read | 是 | `hcloud DataArtsStudio ListFactoryPendingItems --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListFactoryReleasePackages` | 查询发布包列表 | read | 是 | `hcloud DataArtsStudio ListFactoryReleasePackages --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowFactoryReleasePackage` | 查询发布包详情 | read | 否 | —（走 SDK/OpenAPI；`ShowFactoryPackageDetail` 为 V2 详情接口） |

#### 5 告警与基线（`02-capability/data-development.5-告警与基线.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListFactoryAlarmInfo` | 查询告警通知记录 | read | 是 | `hcloud DataArtsStudio ListFactoryAlarmInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --start_time={start_ms} --end_time={end_ms} --limit=100 --offset=0 --cli-output=json` |
| `ListFactoryAlarmRules` | 通知规则配置 | read | 是 | `hcloud DataArtsStudio ListFactoryAlarmRules --cli-region={region} --project_id={project_id} --workspace={workspace_id} --name={name} --remind_type=1 --cli-output=json` |
| `ListSearchFactoryEvents` | 查询事件列表 | read | 是 | `hcloud DataArtsStudio ListSearchFactoryEvents --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --start_time={start_ms} --end_time={end_ms} --type=ERROR --limit=100 --offset=1 --cli-output=json` |
| `ListSearchFactoryBaselines` | 查询基线任务列表 | read | 是 | `hcloud DataArtsStudio ListSearchFactoryBaselines --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --enable=true --limit=100 --offset=1 --order_by="priority desc" --cli-output=json` |
| `ListFactorySearchBaselineInstances` | 查询基线实例（安全/预警/破线/异常） | read | 是 | `hcloud DataArtsStudio ListFactorySearchBaselineInstances --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --start_time={start_ms} --end_time={end_ms} --status=DANGEROUS --limit=100 --offset=1 --cli-output=json` |
| `ShowFactoryBaseline` | 查询基线任务详情 | read | 否 | —（走 SDK/OpenAPI） |

#### 6 工作空间审批（`02-capability/data-development.6-工作空间审批.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListFactoryWorkspacesApproval` | 审批管理中心列表 | read | 是 | `hcloud DataArtsStudio ListFactoryWorkspacesApproval --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### V2 补充：KB 未收录但实机确认可用

| API 接口名 | 说明 | KooCLI | 指令参考 |
|-----------|------|--------|---------|
| `ListFactoryJobs` | 查询作业列表清单 | 否 | —（走 SDK/OpenAPI；作业名须由用户提供或走 SDK 发现） |
| `SearchFactoryGlobal` | 全局搜索 | 否 | —（走 SDK/OpenAPI；`ShowFactoryFullText` 为 V2 全文检索接口） |
| `ShowFactoryJobTableReference` | 查询表被作业引用详情 | 否 | —（走 SDK/OpenAPI） |
| `ShowFactoryJobInputOutputTables` | 查询作业输入输出表 | 否 | —（走 SDK/OpenAPI；新旧名均不支持） |
| `ShowFactoryTableJobReferenceCount` | 查询表的作业引用数量 | 否 | —（走 SDK/OpenAPI） |

### 5.3 数据设计 Design（data-design）

> KB 域索引：`01-domain/data-design.md`｜能力卡：5 张

#### 1 目录 / 主题 / 分层（`02-capability/data-design.1-目录-主题-分层.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListCatalogList` | 获取目录 | read | 是 | `hcloud DataArtsStudio ListCatalogList --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListCatalogTree` | 获取目录树 | read | 是 | `hcloud DataArtsStudio ListCatalogTree --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchCatalogs` | 查询流程架构 | read | 是 | `hcloud DataArtsStudio SearchCatalogs --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchSubjectNew` | 查找主题 | read | 是 | `hcloud DataArtsStudio SearchSubjectNew --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSubjectLevels` | 获取主题层级 | read | 是 | `hcloud DataArtsStudio ListSubjectLevels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### 2 表模型（物理 + 逻辑）（`02-capability/data-design.2-表模型-物理-逻辑.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListTableModels` | 查找表模型 | read | 是 | `hcloud DataArtsStudio ListTableModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListTableModelRelations` | 查询表模型关系 | read | 是 | `hcloud DataArtsStudio ListTableModelRelations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `CountTableModels` | 关系建模统计信息 | read | 是 | `hcloud DataArtsStudio CountTableModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListFactLogicTables` | 查找事实表 | read | 是 | `hcloud DataArtsStudio ListFactLogicTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListDimensionLogicTables` | 查找维度表 | read | 是 | `hcloud DataArtsStudio ListDimensionLogicTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListAggregationLogicTables` | 查找汇总表 | read | 是 | `hcloud DataArtsStudio ListAggregationLogicTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchCustomizedFields` | 查询自定义项/模板 | read | 是 | `hcloud DataArtsStudio SearchCustomizedFields --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### 3 指标与度量（`02-capability/data-design.3-指标与度量.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `SearchAtomicIndexes` | 查找原子指标 | read | 是 | `hcloud DataArtsStudio SearchAtomicIndexes --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListDerivativeIndexes` | 查找衍生指标 | read | 是 | `hcloud DataArtsStudio ListDerivativeIndexes --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListCompoundMetrics` | 查找复合指标 | read | 是 | `hcloud DataArtsStudio ListCompoundMetrics --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListBizMetrics` | 查询业务指标 | read | 是 | `hcloud DataArtsStudio ListBizMetrics --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListBizMetricDimensions` | 查看指标维度 | read | 是 | `hcloud DataArtsStudio ListBizMetricDimensions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListBizMetricOwners` | 查看指标责任人 | read | 是 | `hcloud DataArtsStudio ListBizMetricOwners --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### 4 维度 / 码表 / 标准（`02-capability/data-design.4-维度-码表-标准.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListDimensions` | 查找维度 | read | 是 | `hcloud DataArtsStudio ListDimensions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListDimensionGroups` | 查看维度颗粒度 | read | 是 | `hcloud DataArtsStudio ListDimensionGroups --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListCondition` | 查找业务限定 | read | 是 | `hcloud DataArtsStudio ListCondition --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchCodeTables` | 查询码表 | read | 是 | `hcloud DataArtsStudio SearchCodeTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchCodeTableValues` | 查看码表字段值 | read | 是 | `hcloud DataArtsStudio SearchCodeTableValues --cli-region={region} --project_id={project_id} --workspace={workspace_id} --code_table_id={id} --cli-output=json` |
| `ListAllStandards` | 获取数据标准 | read | 是 | `hcloud DataArtsStudio ListAllStandards --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `CountStandards` | 标准覆盖率统计信息 | read | 是 | `hcloud DataArtsStudio CountStandards --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchVersions` | 查找版本信息 | read | 是 | `hcloud DataArtsStudio SearchVersions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `CompareDesignVersions` | 比较版本信息 | read | 是 | `hcloud DataArtsStudio CompareDesignVersions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### 5 审批 / 发布 / 导入导出（`02-capability/data-design.5-审批-发布-导入导出.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `SearchApprovals` | 获取审批单 | read | 是 | `hcloud DataArtsStudio SearchApprovals --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListApprovers` | 查询审批人 | read | 是 | `hcloud DataArtsStudio ListApprovers --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `CountOverviews` | 总览统计信息 | read | 是 | `hcloud DataArtsStudio CountOverviews --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `CountAllModels` | 模型统计信息 | read | 是 | `hcloud DataArtsStudio CountAllModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ExportDesignModelTableDdl` | 导出DDL | read | 是 | `hcloud DataArtsStudio ExportDesignModelTableDdl --cli-region={region} --project_id={project_id} --workspace={workspace_id} --model_id={model_id} --cli-output=json` |
| `ImportResult` | 查询导入结果 | read | 是 | `hcloud DataArtsStudio ImportResult --cli-region={region} --project_id={project_id} --workspace={workspace_id} --task_id={task_id} --cli-output=json` |
| `ExportDesignResult` | 获取excel导出结果 | read | 是 | `hcloud DataArtsStudio ExportDesignResult --cli-region={region} --project_id={project_id} --workspace={workspace_id} --task_id={task_id} --cli-output=json` |
| `ExportDesignModels` | 导出质量作业/对账作业等资源 | read | 是 | `hcloud DataArtsStudio ExportDesignModels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

### 5.4 数据服务 DataService（data-service）

> KB 域索引：`01-domain/data-service.md`｜能力卡：4 张

#### 1 API 管理（`02-capability/data-service.1-api-管理.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListApis` | 查询API列表 | read | 是 | `hcloud DataArtsStudio ListApis --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchPublishInfo` | 查看API发布信息 | read | 是 | `hcloud DataArtsStudio SearchPublishInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --api_id={api_id} --cli-output=json` |
| `SearchDebugInfo` | 查看API调试信息 | read | 是 | `hcloud DataArtsStudio SearchDebugInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --api_id={api_id} --cli-output=json` |
| `SearchBindApi` | 查询API已授权的APP | read | 是 | `hcloud DataArtsStudio SearchBindApi --cli-region={region} --project_id={project_id} --workspace={workspace_id} --api_id={api_id} --cli-output=json` |
| `SearchAuthorizeApp` | 查询APP已拥有授权的API | read | 是 | `hcloud DataArtsStudio SearchAuthorizeApp --cli-region={region} --project_id={project_id} --workspace={workspace_id} --app_id={app_id} --cli-output=json` |
| `ListApply` | 查询申请列表 | read | 是 | `hcloud DataArtsStudio ListApply --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowApply` | 获取申请详情 | read | 是 | `hcloud DataArtsStudio ShowApplyDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --apply_id={apply_id} --cli-output=json` |

#### 2 App（消费方）（`02-capability/data-service.2-app-消费方.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListApps` | 查询应用列表 | read | 是 | `hcloud DataArtsStudio ListApps --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowApp` | 查询应用详情 | read | 是 | `hcloud DataArtsStudio ShowAppInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --app_id={app_id} --cli-output=json` |

#### 3 网关实例与分组（`02-capability/data-service.3-网关实例与分组.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListApicInstances` | 获取网关实例(专享版) | read | 是 | `hcloud DataArtsStudio ListApicInstances --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListApicGroups` | 获取网关分组 | read | 是 | `hcloud DataArtsStudio ListApicGroups --cli-region={region} --project_id={project_id} --workspace={workspace_id} --apig_instance_id={apig_instance_id} --cli-output=json` |
| `ListDataServiceInstancesOverview` | 查询集群概览 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListDataServiceInstancesDetail` | 查询集群详情 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListDataServiceInstanceAccesslogs` | 查询访问日志 | read | 否 | —（走 SDK/OpenAPI 或关联 LTS） |

#### 4 服务目录与统计（`02-capability/data-service.4-服务目录与统计.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListApiCatalogList` | 获取目录下类型列表 | read | 是 | `hcloud DataArtsStudio ListApiCatalogList --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListDataServiceMarketApis` | 获取目录下API列表 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `SearchIdByPath` | 通过路径获取ID | read | 是 | `hcloud DataArtsStudio SearchIdByPath --cli-region={region} --project_id={project_id} --workspace={workspace_id} --path={path} --cli-output=json` |
| `ListApisTop` | 查询开发指标 | read | 是 | `hcloud DataArtsStudio ListApisTop --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --start_time={start_ms} --end_time={end_ms} --time_unit=HOUR --top_num=10 --order_by=FAIL_RATE --cli-output=json` |
| `ListAppsTop` | 查询调用指标 | read | 是 | `hcloud DataArtsStudio ListAppsTop --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --start_time={start_ms} --end_time={end_ms} --top_num=10 --cli-output=json` |
| `ListApiTopN` | 查询API服务TopN | read | 是 | `hcloud DataArtsStudio ListApiTopN --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --cli-output=json` |
| `ShowApisDashboard` | 查询API仪表板数据详情 | read | 是 | `hcloud DataArtsStudio ShowApisDashboard --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --cli-output=json` |
| `ShowAppsDashboard` | 查询APP仪表板数据详情 | read | 是 | `hcloud DataArtsStudio ShowAppsDashboard --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={ds_instance_id} --cli-output=json` |
| `ExportDataServiceExcelTemplate` | 下载API模板 | read | 是 | `hcloud DataArtsStudio ExportDataServiceExcelTemplate --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

### 5.5 数据治理 Security（data-security）

> KB 域索引：`01-domain/data-security.md`｜能力卡：6 张

#### 1 密级与分类分级（`02-capability/data-security.1-密级与分类分级.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListSecuritySecrecyLevels` | 获取数据密级 | read | 是 | `hcloud DataArtsStudio ListSecuritySecrecyLevels --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityDataCategories` | 查询数据分类列表 | read | 是 | `hcloud DataArtsStudio ListSecurityDataCategories --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityDataClassificationRules` | 查询识别规则列表 | read | 是 | `hcloud DataArtsStudio ListSecurityDataClassificationRules --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityDataClassificationRuleGroups` | 查询规则组列表 | read | 是 | `hcloud DataArtsStudio ListSecurityDataClassificationRuleGroups --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### 2 脱敏（`02-capability/data-security.2-脱敏.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListSecurityDynamicMaskingPolicies` | 查询动态数据脱敏策略列表 | read | 是 | `hcloud DataArtsStudio ListSecurityDynamicMaskingPolicies --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### 3 权限集与资源策略（`02-capability/data-security.3-权限集与资源策略.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListSecurityPermissionSets` | 查询权限集列表 | read | 是 | `hcloud DataArtsStudio ListSecurityPermissionSets --cli-region={region} --project_id={project_id} --workspace={workspace_id} --limit=100 --offset=0 --cli-output=json` |
| `ListSecurityPermissionSetMembers` | 查询权限集成员 | read | 是 | `hcloud DataArtsStudio ListSecurityPermissionSetMembers --cli-region={region} --project_id={project_id} --workspace={workspace_id} --permission_set_id={ps_id} --cli-output=json` |
| `ListSecurityPermissionSetPermissions` | 查询权限集权限 | read | 是 | `hcloud DataArtsStudio ListSecurityPermissionSetPermissions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --permission_set_id={ps_id} --cli-output=json` |
| `ListSecurityResourcePermissions` | 查询资源权限策略 | read | 是 | `hcloud DataArtsStudio ListSecurityResourcePermissions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityRoleActions` | 查询角色对库表的可配置操作权限 | read | 是 | `hcloud DataArtsStudio ListSecurityRoleActions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityDatasourceActions` | 查询数据操作信息 | read | 是 | `hcloud DataArtsStudio ListSecurityDatasourceActions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityUnreasonablePermissions` | 查询不合理权限配置 | read | 是 | `hcloud DataArtsStudio ListSecurityUnreasonablePermissions --cli-region={region} --project_id={project_id} --workspace={workspace_id} --diagnose_id={diagnose_id} --datasource_type=HIVE --limit=100 --offset=0 --cli-output=json` |

#### 4 成员权限与队列资源（`02-capability/data-security.4-成员权限与队列资源-v3-新增.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListSecurityMemberPermission` | 查询当前用户权限 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListSecurityMemberTablePermission` | 查询用户表权限清单 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListSecurityUserTablePermission` | 查询用户对表的权限 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListSecurityMemberSyncTasks` | 查询用户同步列表 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListSecurityAssignedQueues` | 查询队列资源 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |
| `ListSecurityTableApprovers` | 获取表权限审批人列表 | read | 否 | —（KooCLI 7.2.12 未注册，走 SDK/OpenAPI） |

#### 5 申请与审批（`02-capability/data-security.5-申请与审批.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListSecurityApprovals` | 获取审批工单列表 | read | 是 | `hcloud DataArtsStudio ListSecurityApprovals --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

#### 6 数据源与诊断（`02-capability/data-security.6-数据源与诊断.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListSecurityDatasourceConfigurations` | 查询数据源可配置权限 | read | 是 | `hcloud DataArtsStudio ListSecurityDatasourceConfigurations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityDatasourceUrls` | 查询权限集URL信息 | read | 是 | `hcloud DataArtsStudio ListSecurityDatasourceUrls --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecurityDlfDataWareHouses` | 查询数据开发细粒度连接列表 | read | 是 | `hcloud DataArtsStudio ListSecurityDlfDataWareHouses --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecuritySensitiveDataOverviews` | 查询敏感数据发现概览结果 | read | 是 | `hcloud DataArtsStudio ListSecuritySensitiveDataOverviews --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSecuritySensitiveDataDetails` | 查询敏感数据发现详情 | read | 是 | `hcloud DataArtsStudio ListSecuritySensitiveDataDetails --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowSecurityAdmin` | 查看安全管理员 | read | 是 | `hcloud DataArtsStudio ShowSecurityAdmin --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

### 5.6 数据质量 Quality（data-quality）

> KB 域索引：`01-domain/data-quality.md`｜能力卡：1 张
> 能力卡：`02-capability/data-quality.数据质量-quality-dgc.md`

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListQualityTask` | 获取质量作业列表 | read | 是 | `hcloud DataArtsStudio ListQualityTask --cli-region={region} --project_id={project_id} --workspace={workspace_id} --schedule_status=RUNNING_EXCEPTION --start_time={start_ms} --end_time={end_ms} --limit=100 --offset=0 --cli-output=json` |
| `ShowQualityTask` | 获取质量作业详情 | read | 是 | `hcloud DataArtsStudio ShowQualityTaskDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --id={quality_job_id} --cli-output=json` |
| `ListQualityTemplates` | 分页获取规则模板列表 | read | 是 | `hcloud DataArtsStudio ListQualityTemplates --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListConsistencyTask` | 获取对账作业列表 | read | 是 | `hcloud DataArtsStudio ListConsistencyTask --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowConsistencyTask` | 获取对账作业详情 | read | 是 | `hcloud DataArtsStudio ShowConsistencyTaskDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --id={consistency_job_id} --cli-output=json` |
| `ListCondition` | 查找业务限定 | read | 是 | （见 §5.3 维度/码表/标准） |
| `ListQualityTaskLists` | 批量查询质量作业 | read | 否 | —（KooCLI 7.2.12 未注册；用 `ListQualityTask` 替代） |
| `ShowQualityTemplate` | 获取规则模板详情 | read | 否 | —（走 SDK/OpenAPI） |
| `ListDirectives` | 获取作业目录 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportScoreSystem` | 获取评分体系 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportOverview` | 获取报告概览 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportTrend` | 获取报告趋势 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportRuleScore` | 获取规则评分 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportSubRuleFieldScore` | 获取子规则字段评分 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportTechnicalReport` | 获取技术报告数据 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportBusinessReport` | 获取业务报告数据 | read | 否 | —（走 SDK/OpenAPI） |

### 5.7 数据资产与血缘（data-assets-lineage）

> KB 域索引：`01-domain/data-assets-lineage.md`｜能力卡：1 张
> 能力卡：`02-capability/data-assets-lineage.数据资产与血缘-asset-lineage.md`

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ShowLineage` | 资产血缘查询（Workspace header） | read | 是 | `hcloud DataArtsStudio ShowLineage --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --direction=BOTH --depth=5 --cli-output=json` |
| `ShowDatamapLineage` | Data Map 血缘（Instance header） | read | 是 | `hcloud DataArtsStudio ShowDatamapLineage --cli-region={region} --project_id={project_id} --instance={instance_id} --guid={guid} --direction=BOTH --cli-output=json` |
| `ShowLineageBulk` | 批量血缘 | read | 是 | `hcloud DataArtsStudio ShowLineageBulk --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowUnrelatedTable` | 无血缘表 | read | 是 | `hcloud DataArtsStudio ShowUnrelatedTable --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type_names.1={entity_type} --limit=100 --offset=0 --cli-output=json` |
| `ListBusiness` | 查询业务资产 | read | 是 | `hcloud DataArtsStudio ListBusiness --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListCategoriesTree` | 查询业务资产目录树 | read | 是 | `hcloud DataArtsStudio ListCategoriesTree --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListEntityDetails` | 根据guid获取资产详情 | read | 是 | `hcloud DataArtsStudio ListEntityDetails --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --cli-output=json` |
| `ListCategory` | 查询标签列表 | read | 是 | `hcloud DataArtsStudio ListCategory --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `SearchDwByType` | 查询多种类型的表信息 | read | 是 | `hcloud DataArtsStudio SearchDwByType --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type={type} --cli-output=json` |
| `ListRelations` | 获取模型关系 | read | 是 | `hcloud DataArtsStudio ListRelations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json`（**注意**：数据架构关系建模，非运行血缘；运行血缘用 `ShowLineage`） |
| `ListLogicentities` | 获取目录下逻辑实体 | read | 是 | `hcloud DataArtsStudio ListLogicEntitys --cli-region={region} --project_id={project_id} --workspace={workspace_id} --catalog_id={catalog_id} --cli-output=json` |
| `ShowMetricAssets` | 指标资产 | read | 是 | （见 §5.3 指标与度量） |
| `ShowMetricTree` | 指标树 | read | 是 | （见 §5.3 指标与度量） |
| `ListMetricRelations` | 指标关系 | read | 是 | （见 §5.3 指标与度量） |
| `BatchSyncMetadata` | 批量血缘同步 | write | 是 | `hcloud DataArtsStudio BatchSyncMetadata --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowAssetBrief` | 查询资产概要 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowAssetFieldBrief` | 指定字段采集概要 | read | 否 | —（走 SDK/OpenAPI） |
| `OpenEntitySearch` | 资产搜索（邀测） | read | 否 | —（走 SDK/OpenAPI） |
| `QueryTask` | 查询采集任务列表 | read | 否 | —（走 SDK/OpenAPI） |
| `JobLog` | 获取采集任务日志 | read | 否 | —（走 SDK/OpenAPI） |

### 5.8 数据探查与预览（data-profile）

> KB 域索引：`01-domain/data-profile.md`｜能力卡：1 张
> 能力卡：`02-capability/data-profile.数据探查-profile-预览.md`

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ShowDataProfile` | 表数据画像 | read | 是 | `hcloud DataArtsStudio ShowDataProfile --cli-region={region} --project_id={project_id} --workspace={workspace_id} --dw_id={dw_id} --db_type={db_type} --database_name={db} --table_name={tbl} --cli-output=json` |
| `ShowDataPreview` | 数据预览 | read | 是 | `hcloud DataArtsStudio ShowDataPreview --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowTableData` | 查表数据 | read | 是 | `hcloud DataArtsStudio ShowTableData --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowDataSets` | 数据集 | read | 是 | `hcloud DataArtsStudio ShowDataSets --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |

### 5.9 元数据与连接（metadata-connection）

> KB 域索引：`01-domain/metadata-connection.md`｜能力卡：3 张

#### 1 元数据（`02-capability/metadata-connection.1-元数据.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListDatabases` | 获取数据库列表 | read | 是 | `hcloud DataArtsStudio ListDatabases --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSchemas` | 获取schemas | read | 是 | `hcloud DataArtsStudio ListSchemas --cli-region={region} --project_id={project_id} --workspace={workspace_id} --database_name={db} --cli-output=json` |
| `ListAllTables` | 获取数据源中的表 | read | 是 | `hcloud DataArtsStudio ListAllTables --cli-region={region} --project_id={project_id} --workspace={workspace_id} --database_name={db} --cli-output=json` |
| `ListColumns` | 获取数据源中表的字段 | read | 是 | `hcloud DataArtsStudio ListColumns --cli-region={region} --project_id={project_id} --workspace={workspace_id} --database_name={db} --table_name={tbl} --cli-output=json` |
| `ShowQueues` | 队列 | read | 是 | `hcloud DataArtsStudio ShowQueues --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowNodes` | 节点 | read | 是 | `hcloud DataArtsStudio ShowNodes --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance={instance_id} --cli-output=json` |

> KB 标注 `ListDatabases`/`ListSchemas`/`ListColumns` 为 unresolved（API 事实层未找到可靠对应），但实机复核 KooCLI 已注册。

#### 2 数据连接管理（`02-capability/metadata-connection.2-数据连接管理-v3-从-dgc-迁移-详见第-10-1-节.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListDataconnections` | 获取数据连接信息 | read | 否 | —（KooCLI 7.2.12 未注册；走 SDK/OpenAPI，或用 DGC `ListConnections` 管理连接） |
| `ShowDataconnection` | 查询单个数据连接信息 | read | 否 | —（KooCLI 7.2.12 未注册；走 SDK/OpenAPI） |

#### 3 其他（`02-capability/metadata-connection.3-其他.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListMessage` | 查询消息列表 | read | 是 | `hcloud DataArtsStudio ListMessage --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ShowMessage` | 获取消息详情 | read | 是 | `hcloud DataArtsStudio ShowMessageDetail --cli-region={region} --project_id={project_id} --workspace={workspace_id} --message_id={message_id} --cli-output=json` |

### 5.10 DGC 兼容能力（legacy-dgc）

> KB 域索引：`01-domain/legacy-dgc.md`｜能力卡：5 张
> 这些是 V1 / DGC 旧版 API，大部分 KooCLI 不支持，用 V2 接口替代。

#### 1 连接管理迁移说明（`02-capability/legacy-dgc.1-连接管理迁移说明-v2-v3.md`）

> 详见 §7 DGC 旧版 service。

#### 2 Job 作业管理（`02-capability/legacy-dgc.2-job-作业管理-16-个.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListJobs` | 查询作业列表 | read | 否 | —（走 SDK/OpenAPI；V2 `ListFactoryJobs` 同样不支持） |
| `ShowJob` | 查询作业详情 | read | 否 | —（走 SDK/OpenAPI） |
| `ListJobInstances` | 查询作业实例列表 | read | 否 | —（走 SDK/OpenAPI；用 V2 `ListFactoryJobInstancesByName` 替代） |
| `ShowJobInstance` | 查询作业实例详情 | read | 否 | —（走 SDK/OpenAPI；用 V2 `ShowInstanceInfos` 替代） |
| `ShowJobStatus` | 查询作业状态 | read | 否 | —（走 SDK/OpenAPI） |
| `ExportJobs` | 导出作业 | read | 否 | —（走 SDK/OpenAPI） |
| `BatchExportJobs` | 批量导出作业 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowRealTimeJobStatus` | 查询实时作业运行状态 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowSystemTask` | 查询异步任务详情 | read | 否 | —（走 SDK/OpenAPI） |

#### 3 Script 脚本管理（`02-capability/legacy-dgc.3-script-脚本管理-6-个.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListScripts` | 查询脚本列表 | read | 否 | —（走 SDK/OpenAPI；可用 V2 `ListFactoryScripts` 替代） |
| `ShowScript` | 查询脚本定义 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowScriptInstanceResult` | 获取脚本实例执行状态和结果 | read | 否 | —（走 SDK/OpenAPI） |

#### 4 Resource 资源管理（`02-capability/legacy-dgc.4-resource-资源管理-4-个.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListResources` | 查询资源列表 | read | 否 | —（走 SDK/OpenAPI） |
| `ShowResource` | 查询资源详情 | read | 否 | —（走 SDK/OpenAPI） |

#### 5 系统任务（`02-capability/legacy-dgc.5-系统任务.md`）

| API 接口名 | 说明 | 风险 | KooCLI | 指令参考 |
|-----------|------|------|--------|---------|
| `ListSystemTasks` | 查询系统任务列表 | read | 否 | —（走 SDK/OpenAPI） |

---

## 6. LTS 只读 API（18 个）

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

## 7. DGC（旧版 service）—— 数据源连接管理（6 个）

> DGC 是 DataArts Studio 旧版 service 名。当前 `hcloud DGC` 仅暴露 6 个 Connection 操作，未迁移到 `DataArtsStudio` service。公共参数：`--cli-region`（必填）、`--project_id`（path 必填）、`--workspace`（header，工作空间 ID）。
> KB 能力卡：`02-capability/legacy-dgc.1-连接管理迁移说明-v2-v3.md`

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

## 8. 按观测用途分类汇总

### 作业状态与运行监控（Agent 巡检核心）

| API 接口名 | 服务 | KB 业务域 | 用途 | KooCLI | 指令参考 |
|-----------|------|----------|------|--------|---------|
| `ListFactoryTaskOverview` | DataArts V2 | data-development.2 | 作业任务统计概览 | 是 | `hcloud DataArtsStudio ListFactoryTaskOverview --cli-region={region} --project_id={project_id} --workspace={workspace_id} --query_days=today --cli-output=json` |
| `ListFactoryJobs` | DataArts V2 | data-development.1 | 作业列表清单 | 否 | —（走 SDK/OpenAPI） |
| `ListFactoryJobInstancesByName` | DataArts V2 | data-development.2 | 按作业名查实例详情 | 是 | `hcloud DataArtsStudio ListFactoryJobInstancesByName --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --status=fail --cli-output=json` |
| `ShowJobList` | MRS V2 | — | MRS 作业列表 | 是 | `hcloud MRS ShowJobExeListNew --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_result=FAILED --cli-output=json` |
| `ShowSingleJob` | MRS V2 | — | MRS 单作业详情 | 是 | `hcloud MRS ShowSingleJobExe --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id} --cli-output=json` |
| `ShowSqlResultWithJob` | MRS V2 | — | MRS SQL 结果 | 是 | `hcloud MRS ShowSqlResultWithJob --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id} --cli-output=json` |
| `ShowJobStatus` | CDM | — | CDM 作业状态 | 是 | `hcloud CDM ShowJobStatus --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_name={job_name} --cli-output=json` |
| `ShowSubmissions` | CDM | — | CDM 作业执行历史 | 是 | `hcloud CDM ShowSubmissions --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --jname={job_name} --cli-output=json` |
| `ShowInstanceLog` | DataArts V2 | data-development.2 | 实例运行日志 | 是 | `hcloud DataArtsStudio ShowInstanceLog --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_id={instance_id} --task_id={task_id} --cli-output=json` |
| `ShowRealTimeJobStatus` | DataArts V1 | legacy-dgc.2 | 实时作业运行状态 | 否 | —（走 SDK/OpenAPI） |

### 告警与通知

| API 接口名 | 服务 | KB 业务域 | 用途 | KooCLI | 指令参考 |
|-----------|------|----------|------|--------|---------|
| `ListFactoryAlarmInfo` | DataArts V2 | data-development.5 | 告警信息 | 是 | `hcloud DataArtsStudio ListFactoryAlarmInfo --cli-region={region} --project_id={project_id} --workspace={workspace_id} --start_time={start_ms} --end_time={end_ms} --cli-output=json` |
| `ListFactoryAlarmRules` | DataArts V2 | data-development.5 | 通知规则配置 | 是 | `hcloud DataArtsStudio ListFactoryAlarmRules --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListSearchFactoryEvents` | DataArts V2 | data-development.5 | 基线事件 | 是 | `hcloud DataArtsStudio ListSearchFactoryEvents --cli-region={region} --project_id={project_id} --instance_id={instance_id} --workspace={workspace_id} --workspace_id={workspace_id} --start_time={start_ms} --end_time={end_ms} --type=ERROR --cli-output=json` |

### 集群与节点监控

| API 接口名 | 服务 | KB 业务域 | 用途 | KooCLI | 指令参考 |
|-----------|------|----------|------|--------|---------|
| `ListClusters` | MRS V1.1 | — | 集群列表 | 是 | `hcloud MRS ListClusters --cli-region={region} --project_id={project_id} --clusterState=abnormal --currentPage=1 --pageSize=100 --cli-output=json` |
| `ShowClusterDetails` | MRS V1.1 | — | 集群详情 | 是 | `hcloud MRS ShowClusterDetails --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| `ListNodes` | MRS V2 | — | 节点列表 | 是 | `hcloud MRS ListNodes --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --limit=100 --offset=1 --cli-output=json` |
| `ListHosts` | MRS V1.1 | — | 主机列表 | 是 | `hcloud MRS ListHosts --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| `ShowAutoScalingPolicy` | MRS V2 | — | 弹性伸缩策略 | 是 | `hcloud MRS ShowAutoScalingPolicy --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |
| `ListClusters` | CDM | — | CDM 集群列表 | 是 | `hcloud CDM ListClusters --cli-region={region} --project_id={project_id} --cli-output=json` |
| `ShowClusterDetail` | CDM | — | CDM 集群详情 | 是 | `hcloud CDM ShowClusterDetail --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --cli-output=json` |

### 日志查询

| API 接口名 | 服务 | KB 业务域 | 用途 | KooCLI | 指令参考 |
|-----------|------|----------|------|--------|---------|
| `ListLogs` | LTS | — | 日志内容查询 | 是 | `hcloud LTS ListLogs --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --start_time={start_ms} --end_time={end_ms} --keywords=ERROR --cli-output=json` |
| `ListLogContext` | LTS | — | 日志上下文查询 | 是 | `hcloud LTS ListLogContext --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --line_num={line_num} --cli-output=json` |
| `ListLogHistogram` | LTS | — | 日志直方图 | 是 | `hcloud LTS ListLogHistogram --cli-region={region} --project_id={project_id} --group_id={log_group_id} --stream_id={log_stream_id} --start_time={start_ms} --end_time={end_ms} --key_word=ERROR --cli-output=json` |
| `ListQueryStructuredLogs` | LTS | — | 结构化日志查询 | 是 | `hcloud LTS ListQueryStructuredLogs --cli-region={region} --project_id={project_id} --log_group_id={log_group_id} --log_stream_id={log_stream_id} --sql_expression={sql_expression} --cli-output=json` |
| `ListDataServiceInstanceAccesslogs` | DataArts | data-service.3 | API 访问日志 | 否 | —（走 SDK/OpenAPI 或关联 LTS） |
| `JobLog` | DataArts | data-assets-lineage | 元数据采集任务日志 | 否 | —（走 SDK/OpenAPI） |

### 数据质量与报告

| API 接口名 | 服务 | KB 业务域 | 用途 | KooCLI | 指令参考 |
|-----------|------|----------|------|--------|---------|
| `ShowQualityReportOverview` | DataArts | data-quality | 质量报告概览 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportTrend` | DataArts | data-quality | 质量趋势 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportRuleScore` | DataArts | data-quality | 规则评分 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportTechnicalReport` | DataArts | data-quality | 技术报告 | 否 | —（走 SDK/OpenAPI） |
| `ShowQualityReportBusinessReport` | DataArts | data-quality | 业务报告 | 否 | —（走 SDK/OpenAPI） |

### 资产与血缘

| API 接口名 | 服务 | KB 业务域 | 用途 | KooCLI | 指令参考 |
|-----------|------|----------|------|--------|---------|
| `SearchDwByType` | DataArts | data-assets-lineage | 技术资产 | 是 | `hcloud DataArtsStudio SearchDwByType --cli-region={region} --project_id={project_id} --workspace={workspace_id} --type={type} --cli-output=json` |
| `ListBusiness` | DataArts | data-assets-lineage | 业务资产 | 是 | `hcloud DataArtsStudio ListBusiness --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json` |
| `ListRelations` | DataArts | data-assets-lineage | 血缘关系（实为关系建模） | 是 | `hcloud DataArtsStudio ListRelations --cli-region={region} --project_id={project_id} --workspace={workspace_id} --cli-output=json`（运行血缘用 `ShowLineage`） |
| `ShowLineage` | DataArts | data-assets-lineage | 资产血缘（Workspace header） | 是 | `hcloud DataArtsStudio ShowLineage --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --direction=BOTH --depth=5 --cli-output=json` |
| `ShowDatamapLineage` | DataArts | data-assets-lineage | Data Map 血缘（Instance header） | 是 | `hcloud DataArtsStudio ShowDatamapLineage --cli-region={region} --project_id={project_id} --instance={instance_id} --guid={guid} --direction=BOTH --cli-output=json` |
| `OpenEntitySearch` | DataArts | data-assets-lineage | 资产搜索（邀测） | 否 | —（走 SDK/OpenAPI） |
| `ListEntityDetails` | DataArts | data-assets-lineage | 资产详情（邀测） | 是 | `hcloud DataArtsStudio ListEntityDetails --cli-region={region} --project_id={project_id} --workspace={workspace_id} --guid={guid} --cli-output=json` |

---

## 9. 鉴权方式

| 服务 | 鉴权 | 凭证 | KooCLI中是否支持 |
|------|------|------|------------------|
| MRS 公有云 API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| DataArts Studio API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| LTS API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |
| DGC API | IAM AK/SK | Access Key + Secret Key + Project ID | 是 |

> 所有只读 API 均使用华为云 IAM AK/SK 鉴权，无需 MRS Manager Basic Auth。KooCLI 通过 `--cli-profile` 读取本地 profile，不在命令行暴露 AK/SK。

---

## 10. SDK 包对应关系

| 服务 | SDK 包路径 | Go 模块 | KooCLI 服务名 |
|------|-----------|---------|--------------|
| MRS | `services/mrs/v1` `services/mrs/v2` | `huaweicloud-sdk-go-v3/services/mrs` | MRS |
| DataArts Studio | `services/dataartsstudio/v1` | `huaweicloud-sdk-go-v3/services/dataartsstudio` | DataArtsStudio |
| CDM | `services/cdm/v1` | `huaweicloud-sdk-go-v3/services/cdm` | CDM |
| LTS | `services/lts/v2` | `huaweicloud-sdk-go-v3/services/lts` | LTS |
| DGC | `services/dgc/v1` | `huaweicloud-sdk-go-v3/services/dgc` | DGC |

> SDK 源码：https://github.com/huaweicloud/huaweicloud-sdk-go-v3

---

## 11. 附录：SDK 与 KooCLI 命名差异对照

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
| `ListLogicentities` | `ListLogicEntitys` | DataArtsStudio | ✚ 逻辑实体列表（注意复数形式） |
| `ListSearchCriterias` | `ListQueryAllSearchCriterias` | LTS | 搜索条件查询 |
| `GetAdminConfig` | `ShowAdminConfig` | LTS | Get→Show 命名差异 |
| `GetLogConvergeConfig` | `ShowLogConvergeConfig` | LTS | Get→Show 命名差异 |
| `GetMemberGroupAndStream` | `ShowMemberGroupAndStream` | LTS | Get→Show 命名差异 |

---

## 12. 附录：写操作边界（仅列骨架，不纳入只读计数）

> 以下 Operation 已在 KooCLI 7.2.12 注册，但属写/执行/破坏性操作。本清单只给调用骨架，不授权默认执行；执行前必须 `--dryrun` 校验 + 用户明确确认 + 影响评估。
> 风险等级来自 KB `05-governance/operation-map.json`。

| API 接口名 | 服务 | KB 业务域 | 风险等级 | Koocli的指令参考 |
|-----------|------|----------|---------|------------------|
| `RetryFactoryJobInstance` | DataArtsStudio | data-development.3 | execute | `hcloud DataArtsStudio RetryFactoryJobInstance --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --job_name={job_name} --retry_location={retry_location} --task_retrys.1.job_id={job_id} --task_retrys.1.plan_time={plan_time_ms} --task_retrys.1.submit_time={submit_time_ms}` |
| `CreateFactorySupplementDataInstance` | DataArtsStudio | data-development.3 | write | `hcloud DataArtsStudio CreateFactorySupplementDataInstance --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --name={name} --job_name={job_name} --start_date={start_date} --end_date={end_date} --parallel={parallel} --is_stop_when_fail=true` |
| `StopFactorySupplementDataInstance` | DataArtsStudio | data-development.3 | execute | `hcloud DataArtsStudio StopFactorySupplementDataInstance --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --instance_name={supplement_instance_name}` |
| `ExecuteTaskAction` | DataArtsStudio | data-development.3 | execute | `hcloud DataArtsStudio ExecuteTaskAction --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --task_id={task_id} --action={action}` |
| `DeployFactoryPackages` | DataArtsStudio | data-development.4 | write | `hcloud DataArtsStudio DeployFactoryPackages --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --package_ids.1={pkg_id} --startup_mode={mode}` |
| `CancelFactoryPackages` | DataArtsStudio | data-development.4 | write | `hcloud DataArtsStudio CancelFactoryPackages --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id} --package_ids.1={pkg_id}` |
| `BatchSyncMetadata` | DataArtsStudio | data-assets-lineage | write | `hcloud DataArtsStudio BatchSyncMetadata --dryrun --cli-region={region} --project_id={project_id} --workspace={workspace_id}` |
| `StopJob` | MRS | — | execute | `hcloud MRS StopJob --dryrun --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_execution_id={job_execution_id}` |
| `StartJob` / `StopJob` | CDM | — | execute | `hcloud CDM StartJob --dryrun --cli-region={region} --project_id={project_id} --cluster_id={cluster_id} --job_name={job_name}` |

> MRS 组件滚动重启、节点隔离、HDFS 数据恢复在 KooCLI 7.2.12 无对应已验证 Operation，保留为 Manager/控制台人工操作，不得自行拼接。

---

> 版本基准：KooCLI 7.2.12。华为云 API 会随版本迭代增删操作，使用前可用 `hcloud <Service> --help` 核对当前可用操作清单，或 `hcloud <Service> <Operation> --help` 核对参数。
> KB 版本：`DataArts-Agent-Unified-KB/` 生成于 2026-07-31，含 35 能力卡、413 Operation、478 API 事实单元。
