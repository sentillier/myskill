# hcloud 在 DataArts Studio 领域的能力总览（v3）

> **v3 变更基准**：执行 `hcloud configure set --cli-lang=cn` 后，KooCLI 7.2.12 的可用操作清单发生显著变化。
> - `DataArtsStudio` service：从 v2 的 **339** 个操作增长到 **386** 个（新增 **56** 个，详见第 0.2 节）。
> - `DGC` service：从 v2 的 **6** 个连接管理操作增长到 **31** 个，**完整恢复 Job/Script/Resource 管理**（详见第 10 节）。
> - **连接管理迁移**：v2 中 DGC 下的 6 个 `*Connection` 接口（`CreateConnection`/`ListConnections`/`ShowConnection`/`UpdateConnection`/`DeleteConnction`/`ExportConnections`）**已全部废弃**，迁移到 `DataArtsStudio` service 下，接口名改为 `*Dataconnection`/`*Connections` 形式（详见第 10.1 节）。
>
> 工具：KooCLI `hcloud` 7.2.12，`--cli-lang=cn`。主服务名 `DataArtsStudio`（**386** 个操作）；旧版服务名 `DGC` 暴露 **31** 个操作（Job/Script/Resource 全量管理，见第 10 节）。
> 调用形态：`hcloud DataArtsStudio <Operation> --cli-region=<region> --project_id=<pid> --workspace=<wid> ...`。
> 鉴权：AKSK profile（`--cli-profile`）或 IAM；`--project_id` 多为 path 必填，`--workspace` 多为 header 必填（值为**工作空间 ID**，非实例 resource_id）。
> 输出控制：`--cli-output=json|table|tsv`、`--cli-query=<JMESPath>`、`--cli-read-timeout=30`、`--cli-waiter='{"expr":"...","to":"...","timeout":300}'`。

DataArts Studio 是华为云的一站式数据运营治理平台，对应控制台六大组件：**RelationStudio（关系建模）**、**Migration（数据迁移，CDM）**、**Quality（数据质量，DGC）**、**Factory（数据开发，DLF/MRS Job）**、**DataService（数据服务，API 发布）**、**Governance（数据治理，DataArts Security/Migration Security）**。`hcloud DataArtsStudio` 把这六大域的 API 全部收敛到一个 service 下，可脚本化驱动从建模、开发、调度、质量到安全治理的完整链路。

---

## 0. 能力分层与操作计数

按命名前缀/语义把 386 个操作归到 9 个能力域（`DataArtsStudio` service 内），外加 `DGC` service 下 31 个 Job/Script/Resource 操作（第 10 节）：

| # | 能力域 | 关键前缀 | 操作数（估） | 典型动词 |
|---|---|---|---|---|
| 1 | 实例与工作空间管理 | `ListDataArtsStudioInstances` / `*Workspace*` / `*WorkSpace*` / `*ManagerWorkSpace*` | ~18 | List / Create / Update / Delete / Show / AddUsers / Roles |
| 2 | 数据开发 Factory（调度运维） | `*Factory*` | ~31 | List / Show / Retry / Deploy / Cancel / Create / Baseline |
| 3 | 数据设计 Design（关系建模） | `*Design*` / `*TableModel*` / `*LogicTable*` / `*Metric*` / `*Dimension*` / `*Standard*` / `*Catalog*` / `*Subject*` | ~112 | Create / Update / Delete / List / Show / Export / Import / Publish / Approve |
| 4 | 数据服务 DataService（API 发布） | `*Api*` / `*App*` / `*Apic*` / `*Catalog*`（服务目录） / `*DataServiceInstance*` | ~50 | Create / Debug / Publish / Execute / Migrate / Show*Dashboard |
| 5 | 数据治理 Security（分类分级/脱敏/权限） | `*Security*` | ~85 | Create / Update / Delete / List / Show / Batch* / Diagnose / Apply |
| 6 | 数据质量 Quality（DGC） | `*Quality*` / `*ConsistencyTask*` / `*Condition*` / `*Task*` / `*Template*` | ~15 | List / Show / Count / Create / Update / Delete |
| 7 | 数据资产与血缘 Asset/Lineage | `*Lineage*` / `*Asset*` / `*Entity*` / `*Business*` / `*Metric*`（资产侧） | ~40 | Create / Show / List / Import / Search |
| 8 | 数据探查 Profile / 预览 | `ShowDataProfile` / `ShowDataPreview` / `ShowTableData` / `ShowDataSets` | ~5 | Show |
| 9 | 元数据/技术目录/数据连接 Metadata | `ListDatabases` / `ListSchemas` / `ListTables` / `ListColumns` / `ShowQueues` / `ShowNodes` / `*Sync*` / `*Dataconnection*` / `*Connections*` | ~22 | List / Show / Sync / Create / Debug / Authorize |

> 注：操作数为按前缀粗分，个别操作跨域（如 `ShowLineage` 既服务血缘也服务资产），故总和与 386 存在重叠，仅作量级参考。

### 0.2 v3 相对 v2 的新增操作（DataArtsStudio service，共 56 个）

以下操作在 v2（`--cli-lang` 未设为 `cn`）下不可用，v3 下新增：

| 子域 | 新增操作 | 用途 |
|---|---|---|
| 工作空间管理（+8） | `CreateManagerWorkSpace` / `ListManagerWorkSpaces` / `ShowWorkSpace` / `AddWorkSpaceUsers` / `DeleteWorkspaceusers` / `UpdateWorkSpaceUserOrGroup` / `ListWorkspacesForUser` / `ListWorkspaceRoles` | 工作空间 CRUD + 用户/角色管理（v2 仅有 `CreateWorkspace`/`UpdateWorkspace`/`DeleteWorkspaces`/`ListWorkspaces`，无用户/角色、无 `ManagerWorkSpace` 系列） |
| 数据连接管理（+7） | `CreateConnections` / `ListDataconnections` / `ShowDataconnection` / `UpdateDataconnection` / `DeleteDataconnection` / `DebugDataconnection` / `AuthorizeDataConnection` | **从 DGC service 迁移过来**的数据连接 CRUD + 测试 + 跨空间授权（替代 v2 的 `hcloud DGC *Connection`） |
| Factory 基线（+1） | `CreateFactoryBaseline` | 创建基线任务（v2 只有 `ListSearchFactoryBaselines` 查询，无创建） |
| Security 权限（+10） | `ApplySecurityTableAuthority` / `CreateSecurityAssignedQueue` / `DeleteSecurityAssignedQueue` / `ListSecurityAssignedQueues` / `UpdateSecurityAssignedQueue` / `ListSecurityMemberPermission` / `ListSecurityMemberTablePermission` / `ListSecurityUserTablePermission` / `ListSecurityTableApprovers` / `UpdateSecurityMemberPermissionExpireTime` / `UpdateSecurityRuleEnableStatus` / `ListSecurityMemberSyncTasks` / `ShowSecurityMemberSyncTask` | 表权限申请、队列资源分配、成员权限查询/续期、规则启停、成员同步任务 |
| Quality 规则模板/采集任务（+6） | `CreateTask` / `DeleteTaskInfo` / `UpdateTaskInfo` / `ShowTaskInfo` / `ShowTaskList` / `CreateTemplate` / `UpdateTemplate` / `BatchDeleteTemplates` / `ListQualityTaskLists` | 质量采集任务 CRUD + 规则模板 CRUD + 质量作业列表（v2 只有 List/Show） |
| 资产/目录检索（+5） | `ListCategoriesTree` / `ListCategory` / `SearchCatalogs` / `SearchDebugInfo` / `SearchSgcComputeDimensions` / `SearchVersions` / `ListLogicEntities` | 分类树、目录检索、调试信息检索、计算维度检索、版本检索、逻辑实体列表 |
| 资源管理（+1） | `ChangeResource` | 资源变更 |
| 数据服务实例（+3） | `ListDataServiceInstancesDetail` / `ListDataServiceInstancesOverview` / `ShowDataServiceInstance` / `ListDataServiceMarketApis` | 数据服务实例详情/概览/市场 API（v2 仅有 `ListApicInstances`） |
| 码表（+1） | `ShowCodeTableById` | 码表详情（v2 有 `SearchCodeTables`/`SearchCodeTableValues`/`UpdateCodeTableValues`，无按 ID 查详情） |
| 批量删除补全（+3） | `BatchDeleteSecurityDataClassificationRule` / `BatchDeleteSecurityDynamicMaskingPolicies` / `BatchDeleteSecuritySecrecyLevels` | v2 文档列了这些但实际不可用，v3 下可用 |

> 另有 `BatchDeleteSecurityDataClassificationRule` 等在 v2 文档中列出但实际调用报 not supported 的操作，v3 下已可用。

---

## 1. 实例与工作空间管理

管理 DataArts Studio 实例与工作空间（workspace 是后续绝大多数 API 的必填 header）。v3 新增了 `ManagerWorkSpace` 系列和用户/角色管理。

### 1.1 实例

| 操作 | 用途 |
|---|---|
| `ListDataArtsStudioInstances` | 列当前 project 下的 DataArts Studio 实例（分页） |

### 1.2 工作空间 CRUD

| 操作 | 关键参数 | 用途 |
|---|---|---|
| `ListWorkspaces` | `--dw_type` / `--workspace_type` | 列工作空间（**坑**：命名像列空间，实际返回模型维度，且仍需先有 workspace_id） |
| `CreateWorkspace` / `UpdateWorkspace` / `DeleteWorkspaces` | `--databases.[N]`、`--biz_catalog_ids`、`--dw_type`、`--frequent` | 工作空间 CRUD |
| `ShowWorkspaceDetailById` | `--model_id` | 按 model_id 看工作空间详情 |
| `CreateManagerWorkSpace` **(v3)** | `--instance_id` `--name` `--eps_id` `--description` `--bad_record_location_name` `--job_log_location_name` | **创建工作空间**（Manager 系列，参数与 `CreateWorkspace` 不同，按 instance_id 创建） |
| `ListManagerWorkSpaces` **(v3)** | `--instance_id` `--limit` `--offset` | **获取工作空间列表**（按 instance_id 列，**可用来发现 workspace_id**，弥补 `ListWorkspaces` 的坑） |
| `ShowWorkSpace` **(v3)** | — | 获取单个工作空间信息 |

### 1.3 工作空间用户与角色（v3 新增）

| 操作 | 用途 |
|---|---|
| `AddWorkSpaceUsers` | 添加工作空间用户 |
| `DeleteWorkspaceusers` | 删除工作空间用户 |
| `UpdateWorkSpaceUserOrGroup` | 更新工作空间用户/用户组 |
| `ListWorkspacesForUser` | 获取指定用户所有的工作空间集合（`--user_id`） |
| `ListWorkspaceRoles` | 获取工作空间用户角色 |
| `ListWorkspaceusers` | 列工作空间用户 |

典型用法：

```bash
# v3 推荐：通过 ListManagerWorkSpaces 发现 workspace_id（替代 v2 只能从控制台获取的坑）
hcloud DataArtsStudio ListManagerWorkSpaces --cli-region=cn-east-3 \
  --project_id=<pid> --instance_id=<ins_id> --cli-output=json
```

---

## 2. 数据开发 Factory（调度与运维）

对应"数据开发"组件，作业/节点/实例/补数据/发布包/告警/基线。这是运维脚本最常用的域。

### 2.1 作业与脚本

| 操作 | 用途 |
|---|---|
| `ListFactoryScripts` | 按名查作业/脚本（`--script_name`） |
| `ShowFactoryFullText` | 全文检索作业/节点/脚本（`--search_text` + `doc_types` + `job_type` + 时间窗） |
| `UpdateFactoryJobName` | 改作业名 |
| `SetFactoryJobTags` | 给作业打标签 |

### 2.2 实例查询与日志（运维核心）

| 操作 | 关键参数 | 用途 |
|---|---|---|
| `ListFactoryJobInstancesByName` | `--job_name --status --min_plan_time --max_plan_time --instance_type --limit --offset` | **按作业名 + status 筛实例**（status 枚举：`waiting\|running\|success\|fail\|running-exception\|pause\|manual-stop\|skip-by-depend\|freeze`；instance_type：0 正常/2 手动/5 补数据/6 子作业/7 单次） |
| `ShowInstanceInfos` | `--job_name --task_id` | 按 node 查实例信息 |
| `ShowInstanceLog` | `--instance_id --task_id --bridge_id --classification_id` | 拉实例运行日志（定位失败根因） |
| `ShowInstanceResult` | — | 查实例执行结果 |
| `ListFactoryTaskOverview` | `--query_days --is_own` | 任务总览计数（含失败数，但**无实例 ID**） |
| `ListFactoryTaskCompletion` | — | 任务完成度 |
| `ListInstanceList` / `ListInstances` | — | 实例列表（无 status 筛） |

> **能力边界**：无"跨作业按 status 列实例"接口。要列全空间失败实例，只能①先拿作业名清单 → ②逐个 `ListFactoryJobInstancesByName --status=fail`，或走告警驱动（见 2.5），或改用 `hcloud DGC ListJobInstances`（见第 10 节，同样需 `--jobName`）。

### 2.3 重跑 / 补数据 / 停止

| 操作 | 关键参数 | 用途 |
|---|---|---|
| `RetryFactoryJobInstance` | `--job_name --begin_time --end_time --retry_location --node_name --concurrent --jobs.[N].job_name --task_retrys.[N].{job_id,plan_time,submit_time}` | 单/批量重跑实例 |
| `CreateFactorySupplementDataInstance` | `--job_name --start_date --end_date --depend_jobs.[N].{job_name,workspace_id} --parallel --is_stop_when_fail --reverse_order --supplement_data_run_time.*` | 补数据（可带下游依赖） |
| `ShowFactorySupplementData` | — | 查补数据实例详情 |
| `StopFactorySupplementDataInstance` | — | 停止补数据 |
| `ExecuteTaskAction` | — | 执行任务动作 |

### 2.4 发布包

| 操作 | 用途 |
|---|---|
| `ListFactoryReleasePackages` | 列发布包 |
| `ShowFactoryPackageDetail` | 发布包详情 |
| `DeployFactoryPackages` | 发布包上线（`--package_ids.[N] --startup_mode`） |
| `CancelFactoryPackages` | 取消发布包 |
| `CreateFactoryPendingItemsPackage` | 创建待办发布包 |
| `ListFactoryPendingItems` | 列待办 |
| `ConfirmApprovals` / `ConfirmMessage` / `RollbackApproval` | 审批/确认/回滚 |

### 2.5 告警与基线

| 操作 | 关键参数 | 用途 |
|---|---|---|
| `ListFactoryAlarmInfo` | `--start_time --end_time --limit --offset` | 拉告警**记录**（返回 `job_name/job_id/plan_time/alarm_time/remind_type/send_status`，`remind_type=1` 即运行失败；**无 instance_id**） |
| `ListFactoryAlarmRules` | `--name --remind_type --ding_name` | 列告警**规则**（复盘覆盖面用） |
| `CreateFactoryBaseline` **(v3)** | — | **创建基线任务**（v2 只有查询） |
| `ListSearchFactoryBaselines` | `--name --priority --owner_name --enable --order_by` | 列基线任务 |
| `ListFactorySearchBaselineInstances` | `--status --type`（status：`OVER\|DANGEROUS\|...`，type：`DAY\|HOUR`） | 查基线实例破线/预警状态 |
| `ListSearchFactoryEvents` | — | 基线异常事件（ERROR/SLOW_DOWN） |

### 2.6 工作空间审批

| 操作 | 用途 |
|---|---|
| `ListFactoryWorkspacesApproval` | 列工作空间审批 |

---

## 3. 数据设计 Design（关系建模与规范）

对应"关系建模"组件：业务目录、主题、分层、事实/维度表、原子/派生指标、复合/汇总度量、码表、数据标准与模板。这是操作数最多的域。

### 3.1 目录 / 主题 / 分层

| 操作 | 用途 |
|---|---|
| `ListCatalogList` / `ListAllCatalogList` / `ListCatalogTree` / `ShowCatalogDetail` / `CreateCatalog` / `UpdateCatalog` / `DeleteCatalog` / `ChangeCatalog` / `MigrateCatalog` / `ImportCatalogs` | 业务目录 CRUD + 导入 + 迁移 |
| `SearchCatalogs` **(v3)** | 目录检索 |
| `ListCategoriesTree` **(v3)** / `ListCategory` **(v3)** | 分类树/分类列表 |
| `ListBusiness` / `ShowBizCatalogDetail` | 业务目录统计 |
| `CreateSubject` / `CreateSubjectNew` / `UpdateSubject` / `UpdateSubjectNew` / `DeleteSubject` / `DeleteSubjectNew` / `ListSubjectLevels` / `SearchSubject` / `SearchSubjectNew` / `ChangeSubjects` | 主题/主题分层 CRUD |
| `ListDesignDataLayers` / `UpdateDesignDataLayers` | 数据分层（SDI/DWD/DWS/ADS 等） |
| `CreateDirectory` / `ListDirectories` / `UpdateDirectory` / `DeleteDirectory` | 目录 |

### 3.2 表模型（物理 + 逻辑）

| 操作 | 用途 |
|---|---|
| `CreateTableModel` / `UpdateTableModel` / `DeleteTableModel` / `ListTableModels` / `ShowTableModelById` / `ListTableModelRelations` / `CountTableModels` | 表模型 CRUD（`--attributes.[N].{name_en,name_ch,data_type,is_primary_key}`、`--dw_type`、`--logic_tb_name`） |
| `BatchCreateDesignTableModelsFromLogic` | 由逻辑表批量生成物理表模型 |
| `ListFactLogicTables` / `ShowFactLogicTableById` / `DeleteDesignFactLogicTable` / `CheckFactLogicTableStatus` | 事实逻辑表 |
| `ListDimensionLogicTables` / `ShowDimensionLogicTableById` / `DeleteDesignDimensionLogicTable` | 维度逻辑表 |
| `ListDesignDataLayers` | 分层列表 |
| `ModifyCustomizedFields` / `SearchCustomizedFields` | 自定义字段 |
| `ListLogicEntities` **(v3)** | 逻辑实体列表 |

> 说明：`Create*LogicTable` 系列在当前版本以 `CreateDesignAggregationLogicTable` / `CreateDesignDimension` / `CreateDesignAtomicIndex` 等具体对象形式存在，事实/维度逻辑表的创建走对应 `CreateDesign*` 接口。

### 3.3 指标与度量

| 操作 | 用途 |
|---|---|
| `CreateDesignAtomicIndex` / `UpdateDesignAtomicIndex` / `DeleteDesignAtomicIndex` / `ShowAtomicIndexById` / `SearchAtomicIndexes` | 原子指标 |
| `CreateDesignDerivativeIndex` / `UpdateDesignDerivativeIndex` / `DeleteDesignDerivativeIndex` / `ShowDerivativeIndexById` / `ListDerivativeIndexes` | 派生指标 |
| `CreateDesignCompoundMetric` / `UpdateDesignCompoundMetric` / `DeleteDesignCompoundMetric` / `ShowCompoundMetricById` / `ListCompoundMetrics` | 复合度量 |
| `CreateDesignAggregationLogicTable` / `UpdateDesignAggregationLogicTable` / `DeleteDesignAggregationLogicTable` / `ShowAggregationLogicTableById` / `ListAggregationLogicTables` | 汇总逻辑表 |
| `ListBizMetrics` / `CreateBizMetric` / `UpdateBizMetric` / `DeleteBizMetric` / `ShowBizMetricById` / `ListBizMetricDimensions` / `ListBizMetricOwners` | 业务指标 |
| `ListMetricRelations` / `ShowMetricAssets` / `ShowMetricTree` | 指标关系与资产 |

### 3.4 维度 / 码表 / 标准

| 操作 | 用途 |
|---|---|
| `CreateDesignDimension` / `UpdateDesignDimension` / `DeleteDesignDimension` / `ShowDimensionById` / `ListDimensions` / `ListDimensionGroups` / `CheckDimensionStatus` | 维度与维度组 |
| `CreateCodeTable` / `UpdateCodeTable` / `DeleteCodeTable` / `SearchCodeTables` / `SearchCodeTableValues` / `UpdateCodeTableValues` / `ShowCodeTableById` **(v3)** | 码表与码值（v3 新增按 ID 查详情） |
| `CreateStandard` / `UpdateStandard` / `DeleteStandard` / `ShowStandardById` / `ListAllStandards` / `CountStandards` | 数据标准 |
| `CreateStandardTemplate` / `UpdateStandardTemplate` / `DeleteStandardTemplate` / `ShowStandardTemplate` / `InitializeStandardTemplate` | 标准模板 |
| `ResetLinkAttributeAndStandard` | 属性关联标准重置 |
| `SearchVersions` **(v3)** | 版本检索 |

### 3.5 审批 / 发布 / 导入导出

| 操作 | 用途 |
|---|---|
| `BatchPublish` / `BatchOffline` / `BatchApproveApply` / `SearchPublishInfo` / `SearchDesignLatestApprovalDiff` / `DeleteDesignLatestApproval` / `ConfirmApprovals` / `RollbackApproval` / `ListApply` / `ShowApplyDetail` / `SearchApprovals` | 设计对象发布/上下线/审批 |
| `ExportDesignModels` / `ExportDesignModelTableDdl` / `ExportDesignResult` / `ImportModels` / `ImportResult` | 模型/DDL/结果 导入导出（`--asyn` 异步） |
| `CompareDesignVersions` | 版本对比 |
| `ShowDesignOperationResult` | 操作结果 |
| `CountAllModels` / `CountOverviews` | 模型计数/概览 |
| `CreateApprover` / `DeleteApprover` / `ListApprovers` | 审批人 |
| `SearchDebugInfo` **(v3)** | 调试信息检索 |
| `SearchSgcComputeDimensions` **(v3)** | 计算维度检索 |

---

## 4. 数据服务 DataService（API 发布与调用）

对应"数据服务"组件：把数据表/SQL 封装成 REST API，发布到 APIG/ROMA 网关，供 App 调用并统计。

### 4.1 API 管理

| 操作 | 用途 |
|---|---|
| `CreateApi` / `UpdateApi` / `DeleteApi` / `ShowApi` / `ListApis` / `MigrateApi` | API CRUD + 迁移（`--api_type`、`--auth_type`、`--backend_config.*`、`--publish_status`） |
| `DebugApi` | API 调试（`--api_id --instance_id --body --paras.*`） |
| `PublishApiToInstance` / `UnpublishSecurityApplication`(安全侧) | 发布/下线 API 到网关实例（`--apig_instance_id --apig_type --group_id_in_apig --roma_app_id`） |
| `ExecuteApiToInstance` | 上线/下线动作（`--action --time`） |
| `AuthorizeActionApiToInstance` / `AuthorizeApiToInstance` | API 授权 |
| `SearchBindApi` / `SearchAuthorizeApp` | 查授权/绑定关系 |

### 4.2 App（消费方）

| 操作 | 用途 |
|---|---|
| `CreateApp` / `UpdateApp` / `DeleteApp` / `ShowAppInfo` / `ListApps` / `SearchAuthorizeApp` | 应用 CRUD |

### 4.3 网关实例与分组

| 操作 | 用途 |
|---|---|
| `ListApicInstances` / `ListApicGroups` | APIG/ROMA 实例与分组 |
| `ListDataServiceInstancesDetail` **(v3)** / `ListDataServiceInstancesOverview` **(v3)** / `ShowDataServiceInstance` **(v3)** | 数据服务实例详情/概览/单个查询 |
| `ListDataServiceMarketApis` **(v3)** | 数据服务市场 API 列表 |

### 4.4 服务目录与统计

| 操作 | 用途 |
|---|---|
| `CreateServiceCatalog` / `DeleteServiceCatalog` / `ListApiCatalogList` | 服务目录 |
| `ShowApiDashboard` / `ShowApisDashboard` / `ShowApisDetail` / `ShowApisOverview` / `ShowAppsDashboard` / `ShowAppsDetail` / `ShowAppsOverview` / `ListApisTop` / `ListApiTopN` / `ListAppsTop` | 调用统计/Top N/概览面板 |
| `ExportDataServiceExcel` / `ExportDataServiceExcelTemplate` / `ExportDataServiceZip` / `ImportDataServiceExcel` | 数据服务导入导出 |

---

## 5. 数据治理 Security（分类分级 / 脱敏 / 权限 / 诊断）

对应"数据安全治理"组件，操作数仅次于 Design。v3 在权限集/成员权限/队列资源/表权限申请方面有大量新增。

### 5.1 密级与分类分级

| 操作 | 用途 |
|---|---|
| `CreateSecuritySecrecyLevel` / `UpdateSecuritySecrecyLevel` / `DeleteSecuritySecrecyLevels`(批量) / `ShowSecuritySecrecyLevel` / `ListSecuritySecrecyLevels` | 密级 CRUD |
| `CreateSecurityDataCategory` / `UpdateSecurityDataCategories` / `BatchDeleteSecurityDataCategories` / `ListSecurityDataCategories` | 数据分类 CRUD |
| `CreateSecurityDataClassificationRule` / `UpdateSecurityDataClassificationRule` / `DeleteSecurityDataClassificationRule`(批量) / `ShowSecurityDataClassificationRule` / `ListSecurityDataClassificationRules` | 分类规则 |
| `CreateSecurityDataClassificationRuleGroup` / `UpdateSecurityDataClassificationRuleGroup` / `DeleteSecurityDataClassificationRuleGroup` / `ShowSecurityDataClassificationRuleGroup` / `ListSecurityDataClassificationRuleGroups` / `ImportSecurityBuiltinCategoryGroups` | 规则组 + 内置导入 |
| `CheckSecurityDataClassificationCombineRule` / `UpdateSecurityDataClassificationCombineRule` / `CreateSecurityDataClassificationCombineRule` | 组合规则 |
| `AssociateClassificationToEntity` / `BatchAssociateClassificationToEntities` / `DeleteClassificationFromEntities` | 把分类关联到实体 |

### 5.2 脱敏

| 操作 | 用途 |
|---|---|
| `CreateSecurityDynamicMaskingPolicy` / `UpdateSecurityDynamicMaskingPolicy` / `DeleteSecurityDynamicMaskingPolicies`(批量) / `ShowSecurityDynamicMaskingPolicy` / `ListSecurityDynamicMaskingPolicies` | 动态脱敏策略 |
| `ShowSecurityNoMaskingTableResult` | 未脱敏表诊断结果 |

### 5.3 权限集与资源策略

| 操作 | 用途 |
|---|---|
| `CreateSecurityPermissionSet` / `UpdateSecurityPermissionSet` / `DeleteSecurityPermissionSet` / `ShowSecurityPermissionSet` / `ListSecurityPermissionSets` | 权限集 CRUD |
| `CreateSecurityPermissionSetMember` / `BatchCreateSecurityPermissionSetMembers` / `BatchDeleteSecurityPermissionSetMembers` / `ListSecurityPermissionSetMembers` | 权限集成员 |
| `CreateSecurityPermissionSetPermission` / `UpdateSecurityPermissionSetPermission` / `BatchCreateSecurityPermissionSetPermissions` / `BatchDeleteSecurityPermissionSetPermissions` / `ListSecurityPermissionSetPermissions` | 权限集权限 |
| `CreateSecurityResourcePermissionPolicy` / `UpdateSecurityResourcePermissionPolicy` / `BatchDeleteSecurityResourcePermissionPolicies` / `ShowSecurityResourcePermissionPolicy` / `ListSecurityResourcePermissions` | 资源权限策略 |
| `ListSecurityRoleActions` / `ListSecurityDatasourceActions` / `ListSecurityUnreasonablePermissions` | 角色/数据源动作、不合理权限 |
| `AssociateSecurityLevelToEntitie` / `BatchAssociateSecurityLevelToEntities` / `DeleteSecurityLevelFromEntity` | 密级关联实体 |

### 5.4 成员权限与队列资源（v3 新增）

| 操作 | 用途 |
|---|---|
| `ListSecurityMemberPermission` | 查询我的权限、空间账号权限 |
| `ListSecurityMemberTablePermission` | 成员表权限 |
| `ListSecurityUserTablePermission` | 用户表权限 |
| `ListSecurityTableApprovers` | 表权限审批人 |
| `UpdateSecurityMemberPermissionExpireTime` | 成员权限续期 |
| `UpdateSecurityRuleEnableStatus` | 规则启停 |
| `ListSecurityMemberSyncTasks` / `ShowSecurityMemberSyncTask` | 成员同步任务列表/详情 |
| `CreateSecurityAssignedQueue` / `DeleteSecurityAssignedQueue` / `ListSecurityAssignedQueues` / `UpdateSecurityAssignedQueue` | 队列资源分配给指定空间 |
| `ApplySecurityTableAuthority` | 提交表权限申请 |

### 5.5 申请与审批

| 操作 | 用途 |
|---|---|
| `AcceptSecurityApplication` / `DeclineSecurityApplication` / `BatchApproveSecurityApplications` / `BatchRejectSecurityApplications` / `UnpublishSecurityApplication` | 安全申请审批 |
| `ListSecurityApprovals` | 审批列表 |

### 5.6 数据源与诊断

| 操作 | 用途 |
|---|---|
| `ListSecurityDatasourceConfigurations` / `ListSecurityDatasourceUrls` | 数据源配置/URL |
| `ListSecurityDlfDataWareHouses` / `BatchUpdateSecurityDlfDataWareHouses` / `DebugSecurityDlfDataWareHouses` | DLF 数仓配置 |
| `ExecuteSecurityDiagnose` | 触发安全诊断（`--type`） |
| `ShowSecurityDatasourceProtectionDiagnoseResult` / `ShowSecurityPermissionManagementDiagnoseResult` / `ShowSecuritySensitiveDataDiagnoseResult` | 各维度诊断结果 |
| `ListSecuritySensitiveDataOverviews` / `ListSecuritySensitiveDataDetails` | 敏感数据概览/明细 |
| `ShowSecurityAdmin` / `ModifySecurityAdmin` | 安全管理员 |
| `PayForDgcOneKey` | DGC 一键付费开通 |

---

## 6. 数据质量 Quality（DGC）

v3 新增了采集任务和规则模板的 CRUD（v2 只有 List/Show）。

| 操作 | 用途 |
|---|---|
| `ListQualityTask` / `ShowQualityTaskDetail` / `ListQualityTaskLists` **(v3)** | 质量作业列表/详情/作业清单 |
| `ListQualityTemplates` / `ShowTemplatesDetail` / `CreateTemplate` **(v3)** / `UpdateTemplate` **(v3)** / `BatchDeleteTemplates` **(v3)** | 规则模板 CRUD |
| `CreateTask` **(v3)** / `DeleteTaskInfo` **(v3)** / `UpdateTaskInfo` **(v3)** / `ShowTaskInfo` **(v3)** / `ShowTaskList` **(v3)** | 采集任务 CRUD |
| `ListConsistencyTask` / `ShowConsistencyTaskDetail` | 一致性作业 |
| `ListCondition` / `ShowConditionById` | 质量规则条件 |
| `RemoveDesignQualityInfos` / `UpdateDesignTableQuality` | 表质量信息 |
| `CountOverviews` | 质量概览计数 |

---

## 7. 数据资产与血缘 Asset / Lineage

| 操作 | 用途 |
|---|---|
| `ShowLineage` / `ShowLineageBulk` / `CreateLineageInfo` / `ImportLineage` / `ImportDataMapLineage` / `ShowDatamapLineage` | 血缘查询/导入（`--guid --depth --direction`） |
| `CreateOrUpdateAsset` / `DeleteAsset` / `ShowBusinessAssets` / `ShowBusinessAssetsStatistic` / `ShowBusinessAssetsTree` / `ShowTechnicalAssetsStatistic` | 业务/技术资产 |
| `CreateOrUpdateEntities` / `ShowEntities` / `ShowEntityInfoByGuid` / `DeleteEntity` / `ListEntityDetails` / `UpdateEntityAttribute` | 实体与属性 |
| `AddDesignEntityTags` / `RemoveDesignEntityTags` / `AddTagToAsset` / `BatchTag` / `ShowTags` | 标签 |
| `ShowGlossaryList` / `ListRelations` / `ShowRelationById` / `ShowPathById` / `ShowPathObjectById` / `ListLogicEntities` **(v3)** | 术语表/关系/路径/逻辑实体 |
| `ShowDataDetail` / `ShowDataSets` / `ShowUnrelatedTable` | 资产详情/数据集/未关联表 |
| `ShowMetricAssets` / `ShowMetricTree` / `ListMetricRelations` | 指标资产树 |
| `SearchDwByType` / `SearchIdByPath` / `SearchFieldsForRelation` / `ListAllTables` / `ListDataTables` | 按类型/路径/字段检索 |

---

## 8. 数据探查 Profile / 预览

| 操作 | 用途 |
|---|---|
| `ShowDataProfile` | 表数据画像（`--dw_id --db_type --database_name --table_name`） |
| `ShowDataPreview` | 数据预览 |
| `ShowTableData` | 查表数据 |
| `ShowDataSets` | 数据集 |
| `RenewDataProfile` | 刷新画像 |

---

## 9. 元数据 / 技术目录 / 数据连接 / 其他

v3 将数据连接管理（原 DGC service）合并到本域。

### 9.1 元数据

| 操作 | 用途 |
|---|---|
| `ListDatabases` / `ListSchemas` / `ListAllTables` / `ListDataTables` / `ListColumns` | 库/Schema/表/列元数据 |
| `ShowQueues` / `ShowNodes` | 队列/节点（`--instance`） |
| `BatchSyncMetadata` | 批量同步元数据 |

### 9.2 数据连接管理（v3 从 DGC 迁移，详见第 10.1 节）

| 操作 | 用途 |
|---|---|
| `CreateConnections` / `ListDataconnections` / `ShowDataconnection` / `UpdateDataconnection` / `DeleteDataconnection` / `DebugDataconnection` / `AuthorizeDataConnection` | 数据连接 CRUD + 测试 + 跨空间授权 |

### 9.3 其他

| 操作 | 用途 |
|---|---|
| `ListDataArtsStudioInstances` | 实例列表 |
| `ParseUserBehavior` | 用户行为解析 |
| `ShowFactoryFullText` | 全文检索（跨作业/节点/脚本） |
| `ListMessage` / `ShowMessageDetail` / `ConfirmMessage` | 消息中心 |
| `ExportDataServiceExcelTemplate` | 模板导出 |
| `ChangeResource` **(v3)** | 资源变更 |

---

## 10. DGC（旧版服务名）—— Job / Script / Resource 全量管理

> **v3 重大变更**：v2 中 `hcloud DGC` 仅暴露 6 个连接管理操作（`CreateConnection`/`ListConnections`/`ShowConnection`/`UpdateConnection`/`DeleteConnction`/`ExportConnections`），且 v2 文档断言"Job/Script/Resource 等历史 DGC 操作已全部迁移到 `DataArtsStudio` service 下"。
>
> **v3 实测**：设置 `--cli-lang=cn` 后，`hcloud DGC` 暴露 **31 个操作**，**完整恢复 Job/Script/Resource 管理**。同时 v2 的 6 个 `*Connection` 接口**全部废弃**（调用报 `不支持的operation`），连接管理迁移到 `DataArtsStudio` service 下（见第 10.1 节）。

### 10.1 连接管理迁移说明（v2 → v3）

| v2（`hcloud DGC`，已废弃） | v3 替代（`hcloud DataArtsStudio`） | 说明 |
|---|---|---|
| `DGC CreateConnection` | `DataArtsStudio CreateConnections` | 注意新接口名带 `s`（批量创建，`--data_source_vos.[N].*`） |
| `DGC ShowConnection` | `DataArtsStudio ShowDataconnection` | — |
| `DGC ListConnections` | `DataArtsStudio ListDataconnections` | `--name`/`--type` 过滤 |
| `DGC UpdateConnection` | `DataArtsStudio UpdateDataconnection` | — |
| `DGC DeleteConnction`（拼写有误） | `DataArtsStudio DeleteDataconnection` | 新接口名拼写正确 |
| `DGC ExportConnections` | （无直接对应，可用 `ListDataconnections` 全量拉取） | 导出能力未迁移 |

新增能力（v2 DGC 无）：
- `DataArtsStudio DebugDataconnection`：测试数据连接（POST）
- `DataArtsStudio AuthorizeDataConnection`：数据连接跨工作空间授权（POST）

> **迁移影响**：v2 脚本中所有 `hcloud DGC *Connection` 调用必须改为 `hcloud DataArtsStudio *Dataconnection`/`*Connections`，否则报 `不支持的operation`。`DeleteConnction` 的拼写坑已随接口废弃消失。

### 10.2 Job 作业管理（16 个）

| 操作 | 方法 | 关键参数 | 用途 |
|---|---|---|---|
| `ListJobs` | GET | `--jobName` `--jobType`（`REAL_TIME\|BATCH`）`--tags` `--limit` `--offset` | **查询作业列表清单**（可按类型/标签过滤，无需作业名） |
| `ShowJob` | GET | `--job_name` `--dependencies` `--version` `--getJobSubmitVersion` | 查作业详情（可指定版本、带下游依赖） |
| `CreateJob` | POST | `--job_name` + body | 创建作业 |
| `UpdateJob` | PUT | `--job_name` + body | 更新作业 |
| `DeleteJob` | DELETE | `--job_name` | 删除作业 |
| `StartJob` | POST | `--job_name` `--jobParams.[N].{name,type,value}` | 启动作业（可带参数） |
| `StopJob` | POST | `--job_name` | 停止作业 |
| `RunOnce` | POST | `--job_name` `--jobParams.[N].{name,type,value}` | **立即运行一次**（可带参数） |
| `ListJobInstances` | GET | `--jobName` `--status` `--instanceType` `--minPlanTime` `--maxPlanTime` `--preciseQuery` `--limit` `--offset` | **按作业名 + status 筛实例**（与 `DataArtsStudio.ListFactoryJobInstancesByName` 同能力，参数驼峰不同） |
| `ShowJobInstance` | GET | `--job_name` `--instance_id` | 查实例详情 |
| `ShowJobStatus` | GET | `--job_name` | 查作业状态 |
| `StopJobInstance` | POST | `--job_name` `--instance_id` | 停止实例 |
| `RestoreJobInstance` | POST | `--job_name` `--instance_id` | 恢复实例 |
| `ExportJob` | POST | `--job_name` | 导出作业 |
| `ExportJobList` | POST | — | 导出作业列表 |
| `ImportJob` | POST | — | 导入作业 |

### 10.3 Script 脚本管理（6 个）

| 操作 | 方法 | 关键参数 | 用途 |
|---|---|---|---|
| `ListScripts` | GET | `--scriptName` `--limit` `--offset` | 列脚本 |
| `ShowScript` | GET | `--script_name` | 查脚本详情 |
| `CreateScript` | POST | `--script_name` + body | 创建脚本 |
| `UpdateScript` | PUT | `--script_name` + body | 更新脚本 |
| `DeleteScript` | DELETE | `--script_name` | 删除脚本 |
| `ExecuteScript` | POST | `--script_name` `--params` | 执行脚本 |
| `CancelScript` | POST | — | 取消脚本执行 |
| `ListScriptResults` | GET | — | 查脚本执行结果 |

### 10.4 Resource 资源管理（4 个）

| 操作 | 方法 | 关键参数 | 用途 |
|---|---|---|---|
| `ListResources` | GET | — | 列资源 |
| `ShowResource` | GET | — | 查资源详情 |
| `CreateResource` | POST | — | 创建资源 |
| `UpdateResource` | PUT | — | 更新资源 |
| `DeleteResource` | DELETE | — | 删除资源 |
| `ShowFileInfo` | POST | — | 查文件信息 |

### 10.5 系统任务

| 操作 | 方法 | 用途 |
|---|---|---|
| `ListSystemTasks` | GET | 列系统任务 |

公共参数：`--cli-region`（必填）、`--project_id`（path 必填）、`--workspace`（header，**工作空间 ID**）。

典型用法：

```bash
# 列作业（v3 新增能力，v2 下 DGC 无此接口）
hcloud DGC ListJobs --cli-region=cn-east-3 \
  --project_id=<pid> --workspace=<wid> --jobType=BATCH --cli-output=json

# 立即运行一次作业
hcloud DGC RunOnce --cli-region=cn-east-3 \
  --project_id=<pid> --workspace=<wid> --job_name=my_job \
  --jobParams.[0].name=dt --jobParams.[0].type=variable --jobParams.[0].value=2026-07-31

# 按作业名 + status 筛实例（与 DataArtsStudio 侧同能力，参数驼峰）
hcloud DGC ListJobInstances --cli-region=cn-east-3 \
  --project_id=<pid> --workspace=<wid> --jobName=my_job --status=fail \
  --minPlanTime=<13位毫秒> --maxPlanTime=<13位毫秒> --cli-output=json
```

> **与 DataArtsStudio Factory 的关系**：`DGC.ListJobs`/`ShowJob`/`RunOnce` 与 `DataArtsStudio.ListFactoryScripts`/`ShowFactoryFullText`/`RetryFactoryJobInstance` 在能力上有重叠但**不完全等价**：
> - `DGC.ListJobs` 可按 `jobType`/`tags` 过滤，`DataArtsStudio` 侧无此过滤；
> - `DGC.RunOnce` 直接立即执行，`DataArtsStudio` 侧对应 `RetryFactoryJobInstance`（重跑已有实例）或 `CreateFactorySupplementDataInstance`（补数据）；
> - `DGC` 侧参数驼峰（`jobName`/`minPlanTime`），`DataArtsStudio` 侧下划线（`job_name`/`min_plan_time`）。
>
> **选型建议**：作业元数据查询和立即运行优先 `DGC`（接口更直接）；实例运维（重跑/补数据/日志/告警/基线）优先 `DataArtsStudio`（能力更全）。

---

## 11. 典型运维链路（Factory 失败作业排查，已验证可跑通）

以"最近 1 小时失败实例"为例，串起 2.x 各子域：

```
ListDataArtsStudioInstances → 拿实例
IAM.KeystoneListProjects     → 拿 project_id
ListFactoryAlarmInfo         → 告警记录 → 提取 job_name（remind_type=1）
  └─ ListFactoryJobInstancesByName --status=fail  → 拿 instance_id
       └─ ShowInstanceLog                         → 定位根因分类
            ├─ RetryFactoryJobInstance            → 资源类：重跑
            ├─ DeployFactoryPackages              → 代码类：改脚本→发布→重跑
            └─ CreateFactorySupplementDataInstance → 依赖/数据类：补数据
ListSearchFactoryBaselines / ListFactorySearchBaselineInstances → 破线优先级
ShowLineage / ShowLineageBulk → 下游影响
ListFactoryAlarmRules → 复盘告警覆盖面
```

v3 下也可用 DGC 侧接口替代部分环节：

```
DGC ListJobs --jobType=BATCH           → 拿作业清单（可按类型过滤）
DGC ListJobInstances --jobName=X --status=fail → 拿失败实例
DGC ShowJobInstance                    → 实例详情
DGC RunOnce                            → 立即重跑（替代 RetryFactoryJobInstance 的简单场景）
```

详见同目录 `dataarts-failed-jobs-runbook.md`。

---

## 12. 关键约束与坑点

1. **`--cli-lang=cn` 改变可用操作清单**：v2 基准未设此项，DGC 仅 6 个连接操作；v3 设为 `cn` 后，DGC 恢复 31 个 Job/Script/Resource 操作，DataArtsStudio 新增 56 个操作。**使用前确认配置**：`hcloud configure show` 看 `language` 字段。
2. **workspace header 取的是工作空间 ID，不是实例 resource_id**。混用会报 `DLF.20819 Workspace does not exists.`。
3. **`ListWorkspaces` 名不副实**：实际返回模型维度，不能用来"发现" workspace_id。**v3 解决方案**：改用 `ListManagerWorkSpaces --instance_id=<ins_id>` 列工作空间（可发现 workspace_id）。
4. **无"跨作业按 status 列实例"接口**。`ListFactoryJobInstancesByName`（DataArtsStudio 侧）和 `ListJobInstances`（DGC 侧）都必填作业名；跨作业检索只能"先拿作业名清单（`ListFactoryScripts`/`ShowFactoryFullText`/`DGC ListJobs`）→ 逐个查"或走告警驱动。
5. **`ListFactoryAlarmInfo` 不返回 instance_id**，只有 `job_name` + `job_id`（可能为 -1），需再调 `ListFactoryJobInstancesByName` 拿真实 instance_id。
6. **告警覆盖不全**：只覆盖配了告警规则且触发的失败；静默失败需走作业清单遍历或控制台。
7. **时间戳统一 13 位毫秒**；`min_plan_time`/`max_plan_time` 按计划时间过滤，最长查 1 个月。
8. **`--cli-read-timeout` 默认 10s**，Factory/Asset 类接口建议调到 30+ 避免超时。
9. **批量参数用 `.[N]` 数组语法**：如 `--jobs.[0].job_name=foo --jobs.[0].workspace_id=<wid>`，KooCLI 按下标聚合。
10. **连接管理已迁移**：v2 的 `hcloud DGC *Connection` 全部废弃，改用 `hcloud DataArtsStudio *Dataconnection`/`*Connections`。`DeleteConnction` 拼写坑随迁移消失。
11. **DGC 与 DataArtsStudio 参数风格不同**：DGC 侧驼峰（`jobName`/`minPlanTime`/`instanceType`），DataArtsStudio 侧下划线（`job_name`/`min_plan_time`/`instance_type`）。脚本里混用易错。
12. **异步导出**：`ExportDesignModels --asyn=true` 返回任务 ID，需后续轮询结果接口。

---

## 13. 速查：动词 → 操作前缀映射

| 动词 | 前缀 | 语义 |
|---|---|---|
| `List*` / `Search*` / `Show*` / `Count*` | — | 查询（List 分页、Search 条件检索、Show 详情、Count 计数） |
| `Create*` / `Add*` / `Import*` / `Initialize*` | — | 新增/导入 |
| `Update*` / `Modify*` / `Change*` / `Migrate*` / `Reset*` | — | 修改/迁移/重置 |
| `Delete*` / `Remove*` / `BatchDelete*` | — | 删除 |
| `Batch*` | — | 批量（多用于 Security 域） |
| `Publish*` / `Deploy*` / `Offline*`(`BatchOffline`) / `Cancel*` | — | 发布/上线/下线/取消 |
| `Approve*` / `Confirm*` / `Accept*` / `Decline*` / `Reject*` / `Rollback*` | — | 审批/确认/回滚 |
| `Debug*` / `Execute*` / `Retry*` / `Run*`(`RunOnce`) / `Start*` / `Stop*` / `Restore*` / `Pay*` / `Renew*` | — | 执行类动作 |
| `Export*` | — | 导出（Excel/Zip/DDL） |
| `Associate*` / `Authorize*` / `Bind*`(`SearchBindApi`) / `Tag*` / `Apply*` | — | 关联/授权/打标/申请 |

---

## 14. v2 → v3 迁移清单

| 变更类型 | 影响范围 | 动作 |
|---|---|---|
| 配置 | 全局 | `hcloud configure set --cli-lang=cn`（已执行） |
| 连接管理 | `hcloud DGC *Connection` 6 个接口 | 改用 `hcloud DataArtsStudio *Dataconnection`/`*Connections`（7 个，含 Debug/Authorize） |
| 工作空间发现 | v2 无接口发现 workspace_id | 改用 `ListManagerWorkSpaces --instance_id=<ins_id>` |
| 基线创建 | v2 无创建接口 | 用 `CreateFactoryBaseline` |
| 质量规则/模板 CRUD | v2 无创建/更新/删除 | 用 `CreateTask`/`UpdateTaskInfo`/`CreateTemplate`/`UpdateTemplate`/`BatchDeleteTemplates` |
| 表权限申请 | v2 无 | 用 `ApplySecurityTableAuthority` |
| 作业立即运行 | v2 需走 Retry/补数据 | 可改用 `DGC RunOnce`（更直接） |
| 作业列表按类型过滤 | v2 需走 `ListFactoryScripts` | 可改用 `DGC ListJobs --jobType=BATCH` |

---

> 版本基准：KooCLI 7.2.12，`--cli-lang=cn`，DataArtsStudio service（386 ops）+ DGC service（31 ops）。华为云 API 会随版本迭代增删操作，使用前可用 `hcloud DataArtsStudio --help` / `hcloud DGC --help` 核对当前可用操作清单，或 `hcloud <Service> <Operation> --help` 核对参数。
