# data-quality

- API 数量：31
- 参考知识单元：0

## API 索引

- [9.1.1 获取作业目录 - ListCategory](APIs/listcategory-9-1-1.md) — `GET /v2/{project_id}/quality/categories`
- [9.2.1 获取规则模板列表 - ListQualityTemplates](APIs/listqualitytemplates-9-2-1.md) — `GET /v2/{project_id}/quality/rule-templates`
- [9.2.2 创建规则模板 - CreateTemplate](APIs/createtemplate-9-2-2.md) — `POST /v2/{project_id}/quality/rule-templates`
- [9.2.3 获取规则模板详情 - ShowTemplatesDetail](APIs/showtemplatesdetail-9-2-3.md) — `GET /v2/{project_id}/quality/rule-templates/{id}`
- [9.2.4 更新规则模板 - UpdateTemplate](APIs/updatetemplate-9-2-4.md) — `PUT /v2/{project_id}/quality/rule-templates/{id}`
- [9.2.5 批量删除规则模板 - BatchDeleteTemplates](APIs/batchdeletetemplates-9-2-5.md) — `POST /v2/{project_id}/quality/rule-templates/batch-delete`
- [9.3.1 获取质量作业列表V1 - ListQualityTaskLists](APIs/listqualitytasklists-9-3-1.md) — `GET /v1/{project_id}/quality/rules`
- [9.3.2 获取质量作业列表 - ListQualityTask](APIs/listqualitytask-9-3-2.md) — `GET /v2/{project_id}/quality/quality-tasks`
- [9.3.3 获取质量作业详情 - ShowQualityTaskDetail](APIs/showqualitytaskdetail-9-3-3.md) — `GET /v2/{project_id}/quality/quality-tasks/{id}`
- [9.3.4 操作质量作业调度 - OperationQualityTaskSchedule](APIs/operationqualitytaskschedule-9-3-4.md) — `POST /v2/{project_id}/quality/quality-tasks/action`
- [9.3.5 批量删除质量作业 - BatchDeleteQualityQualityTasks](APIs/batchdeletequalityqualitytasks-9-3-5.md) — `POST /v2/{project_id}/quality/quality-tasks/batch-delete`
- [9.4.1 获取对账作业列表 - ListConsistencyTask](APIs/listconsistencytask-9-4-1.md) — `GET /v2/{project_id}/quality/consistency-tasks`
- [9.4.2 获取对账作业详情 - ShowConsistencyTaskDetail](APIs/showconsistencytaskdetail-9-4-2.md) — `GET /v2/{project_id}/quality/consistency-tasks/{id}`
- [9.4.3 批量删除对账作业 - BatchDeleteQualityConsistencyTasks](APIs/batchdeletequalityconsistencytasks-9-4-3.md) — `POST /v2/{project_id}/quality/consistency-tasks/batch-delete`
- [9.5.1 获取任务执行结果列表 - ListInstances](APIs/listinstances-9-5-1.md) — `GET /v2/{project_id}/quality/instances`
- [9.5.2 获取实例结果 - ShowInstanceResult](APIs/showinstanceresult-9-5-2.md) — `GET /v2/{project_id}/quality/instances/{instance_id}/result`
- [9.5.3 数据质量运维管理操作处理&记录 - UpdateQualityInstanceRecord](APIs/updatequalityinstancerecord-9-5-3.md) — `PUT /v2/{project_id}/quality/instances/{instance_id}`
- [9.6.1 批量停止实例 - BatchStopQualityInstances](APIs/batchstopqualityinstances-9-6-1.md) — `POST /v2/{project_id}/quality/instances/batch-stop`
- [9.6.2 重跑质量作业和对账作业 - ReStartTask](APIs/restarttask-9-6-2.md) — `POST /v2/{project_id}/quality/instances/restart`
- [9.7.1 获取质量报告评分体系 - GetQualityReportScoring](APIs/getqualityreportscoring-9-7-1.md) — `GET /v2/{project_id}/quality/report/scoring`
- [9.7.2 获取质量报告概览 - GetQualityReportOverview](APIs/getqualityreportoverview-9-7-2.md) — `GET /v2/{project_id}/quality/report/overview`
- [9.7.3 获取质量报告趋势 - GetQualityReportTrend](APIs/getqualityreporttrend-9-7-3.md) — `GET /v2/{project_id}/quality/report/trend`
- [9.7.4 获取质量报告规则评分 - GetQualityReportRules](APIs/getqualityreportrules-9-7-4.md) — `GET /v2/{project_id}/quality/report/rules`
- [9.7.5 获取质量报告子规则字段评分 - GetQualityReportSubRuleResults](APIs/getqualityreportsubruleresults-9-7-5.md) — `GET /v2/{project_id}/quality/report/sub-rule/results`
- [9.7.6 获取质量报告技术报告数据 - GetQualityReportTechnologyScores](APIs/getqualityreporttechnologyscores-9-7-6.md) — `GET /v2/{project_id}/quality/report/technology/scores`
- [9.7.7 获取质量报告业务报告数据 - GetQualityReportBusinessScores](APIs/getqualityreportbusinessscores-9-7-7.md) — `GET /v2/{project_id}/quality/report/business/scores`
- [9.8.1 导出资源 - PostQualityResourceExport](APIs/postqualityresourceexport-9-8-1.md) — `POST /v2/{project_id}/quality/resource/export`
- [9.8.2 获取导入导出的任务状态 - GetQualityResourceStatus](APIs/getqualityresourcestatus-9-8-2.md) — `GET /v2/{project_id}/quality/resource/status/{resource_id}`
- [9.8.3 下载资源任务文件 - GetQualityResourceDownload](APIs/getqualityresourcedownload-9-8-3.md) — `GET /v2/{project_id}/quality/resource/download`
- [9.8.4 上传导入的文件接口 - PostQualityResourceUpload](APIs/postqualityresourceupload-9-8-4.md) — `POST /v2/{project_id}/quality/resource/upload`
- [9.8.5 导入资源 - PostQualityResourceImport](APIs/postqualityresourceimport-9-8-5.md) — `POST /v2/{project_id}/quality/resource/import`
