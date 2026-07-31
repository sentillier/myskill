# data-development-v2

- API 数量：30
- 参考知识单元：0

## API 索引

- [6.1.1 查询脚本列表 - ListFactoryScripts](APIs/listfactoryscripts-6-1-1.md) — `GET /v2/{project_id}/factory/scripts`
- [6.2.1 创建补数据实例 - CreateFactorySupplementDataInstance](APIs/createfactorysupplementdatainstance-6-2-1.md) — `POST /v2/{project_id}/factory/supplement-data`
- [6.2.2 查询补数据实例 - ShowFactorySupplementData](APIs/showfactorysupplementdata-6-2-2.md) — `GET /v2/{project_id}/factory/supplement-data`
- [6.2.3 停止补数据实例 - StopFactorySupplementDataInstance](APIs/stopfactorysupplementdatainstance-6-2-3.md) — `POST /v2/{project_id}/factory/supplement-data/{instance_name}/stop`
- [6.2.4 修改作业名称 - UpdateFactoryJobName](APIs/updatefactoryjobname-6-2-4.md) — `PUT /v2/{project_id}/factory/jobs/{job_name}/rename`
- [6.2.5 查询待发布包列表 - ListFactoryPendingItems](APIs/listfactorypendingitems-6-2-5.md) — `GET /v2/{project_id}/factory/pending-items`
- [6.2.6 待发布包发布 - CreateFactoryPendingItemsPackage](APIs/createfactorypendingitemspackage-6-2-6.md) — `POST /v2/{project_id}/factory/pending-items/package`
- [6.2.7 查询发布包列表 - ListFactoryReleasePackages](APIs/listfactoryreleasepackages-6-2-7.md) — `POST /v2/{project_id}/factory/release-packages`
- [6.2.8 查询指定发布包详情 - ShowFactoryPackageDetail](APIs/showfactorypackagedetail-6-2-8.md) — `GET /v2/{project_id}/factory/release-packages/{package_id}`
- [6.2.9 设置作业标签 - SetFactoryJobTags](APIs/setfactoryjobtags-6-2-9.md) — `POST /v2/{project_id}/factory/jobs/{job_name}/tags`
- [6.2.10 查询告警通知记录 - ListFactoryAlarmInfo](APIs/listfactoryalarminfo-6-2-10.md) — `GET /v2/{project_id}/factory/alarm-info`
- [6.2.11 发布任务包 - DeployFactoryPackages](APIs/deployfactorypackages-6-2-11.md) — `POST /v2/{project_id}/factory/release-packages/deploy`
- [6.2.12 撤销任务包 - CancelFactoryPackages](APIs/cancelfactorypackages-6-2-12.md) — `POST /v2/{project_id}/factory/release-packages/unpack`
- [6.2.13 查询实例运行状态 - ListFactoryTaskOverview](APIs/listfactorytaskoverview-6-2-13.md) — `GET /v2/{project_id}/factory/monitor/task-statistics-overview`
- [6.2.14 查询任务完成情况 - ListFactoryTaskCompletion](APIs/listfactorytaskcompletion-6-2-14.md) — `GET /v2/{project_id}/factory/monitor/task-completion-data`
- [6.2.15 查询指定作业的实例列表 - ListFactoryJobInstancesByName](APIs/listfactoryjobinstancesbyname-6-2-15.md) — `GET /v2/{project_id}/factory/jobs/{job_name}/instances/detail`
- [6.2.16 重跑作业实例（邀测） - RetryFactoryJobInstance](APIs/retryfactoryjobinstance-6-2-16.md) — `POST /v2/{project_id}/factory/jobs/{job_name}/instances/retry`
- [6.2.17 全局搜索 - ShowFactoryFullText](APIs/showfactoryfulltext-6-2-17.md) — `GET /v2/{project_id}/factory/search`
- [6.2.18 查询作业表引用详情 - ListTaskTableReferenceDetail](APIs/listtasktablereferencedetail-6-2-18.md) — `GET /v2/{project_id}/factory/task-table-references`
- [6.2.19 查询作业的输入输出表 - ListJobInputOutputTables](APIs/listjobinputoutputtables-6-2-19.md) — `GET /v2/{project_id}/factory/task-table-references/{job_id}`
- [6.2.20 查询表的作业引用数 - ListTaskTableReferenceCount](APIs/listtasktablereferencecount-6-2-20.md) — `POST /v2/{project_id}/factory/task-table-references/count`
- [6.2.21 查询作业列表 - ListFactoryJobs](APIs/listfactoryjobs-6-2-21.md) — `GET /v2/{project_id}/factory/jobs`
- [6.3.1 查询通知规则列表 - ListFactoryAlarmRules](APIs/listfactoryalarmrules-6-3-1.md) — `GET /v2/{project_id}/factory/alarm/rules`
- [6.4.1 查询事件列表 - ListSearchFactoryEvents](APIs/listsearchfactoryevents-6-4-1.md) — `GET /v2/{project_id}/factory/aiops/{instance_id}/event`
- [6.4.2 查询基线任务列表 - ListSearchFactoryBaselines](APIs/listsearchfactorybaselines-6-4-2.md) — `GET /v2/{project_id}/factory/aiops/{instance_id}/baseline`
- [6.4.3 查询基线任务详情 - ShowFactoryBaseline](APIs/showfactorybaseline-6-4-3.md) — `GET /v2/{project_id}/factory/aiops/{instance_id}/baseline/{baseline_id}`
- [6.4.4 创建基线任务 - CreateFactoryBaseline](APIs/createfactorybaseline-6-4-4.md) — `POST /v2/{project_id}/factory/aiops/{instance_id}/baseline`
- [6.4.5 编辑基线任务 - UpdateFactoryBaseline](APIs/updatefactorybaseline-6-4-5.md) — `PUT /v2/{project_id}/factory/aiops/{instance_id}/baseline/{baseline_id}`
- [6.4.6 删除基线任务 - DeleteFactoryBaseline](APIs/deletefactorybaseline-6-4-6.md) — `DELETE /v2/{project_id}/factory/aiops/{instance_id}/baseline/{baseline_id}`
- [6.5.1 查询审批中心列表 - ListFactoryWorkspacesApproval](APIs/listfactoryworkspacesapproval-6-5-1.md) — `GET /v2/{project_id}/factory/workspaces/approval`
