# data-development-v1

- API 数量：31
- 参考知识单元：0

## API 索引

- [5.1.1 创建脚本 - CreateScript](APIs/createscript-5-1-1.md) — `POST /v1/{project_id}/scripts`
- [5.1.2 修改脚本内容 - UpdateScript](APIs/updatescript-5-1-2.md) — `PUT /v1/{project_id}/scripts/{script_name}`
- [5.1.3 查询脚本信息 - ShowScript](APIs/showscript-5-1-3.md) — `GET /v1/{project_id}/scripts/{script_name}`
- [5.1.4 查询脚本列表（待下线） - ListScripts](APIs/listscripts-5-1-4.md) — `GET /v1/{project_id}/scripts`
- [5.1.5 查询脚本实例执行结果 - ListScriptResults](APIs/listscriptresults-5-1-5.md) — `GET /v1/{project_id}/scripts/{script_name}/instances/{instance_id}`
- [5.1.6 删除脚本 - DeleteScript](APIs/deletescript-5-1-6.md) — `DELETE /v1/{project_id}/scripts/{script_name}`
- [5.1.7 执行脚本 - ExecuteScript](APIs/executescript-5-1-7.md) — `POST /v1/{project_id}/scripts/{script_name}/execute`
- [5.1.8 停止脚本实例的执行 - CancelScript](APIs/cancelscript-5-1-8.md) — `POST /v1/{project_id}/scripts/{script_name}/instances/{instance_id}/stop`
- [5.2.1 创建资源 - CreateResource](APIs/createresource-5-2-1.md) — `POST /v1/{project_id}/resources`
- [5.2.2 修改资源 - UpdateResource](APIs/updateresource-5-2-2.md) — `PUT /v1/{project_id}/resources/{resource_id}`
- [5.2.3 查询资源详情 - ShowResource](APIs/showresource-5-2-3.md) — `GET /v1/{project_id}/resources/{resource_id}`
- [5.2.4 删除资源 - DeleteResource](APIs/deleteresource-5-2-4.md) — `DELETE /v1/{project_id}/resources/{resource_id}`
- [5.2.5 查询资源列表 - ListResources](APIs/listresources-5-2-5.md) — `GET /v1/{project_id}/resources`
- [5.3.1 创建作业 - CreateJob](APIs/createjob-5-3-1.md) — `POST /v1/{project_id}/jobs`
- [5.3.2 修改作业 - UpdateJob](APIs/updatejob-5-3-2.md) — `PUT /v1/{project_id}/jobs/{job_name}`
- [5.3.3 查询作业列表 - ListJobs](APIs/listjobs-5-3-3.md) — `GET /v1/{project_id}/jobs`
- [5.3.4 查询作业详情 - ShowJob](APIs/showjob-5-3-4.md) — `GET /v1/{project_id}/jobs/{job_name}`
- [5.3.5 查询作业文件 - ShowFileInfo](APIs/showfileinfo-5-3-5.md) — `POST /v1/{project_id}/jobs/check-file`
- [5.3.6 导出作业 - ExportJob](APIs/exportjob-5-3-6.md) — `POST /v1/{project_id}/jobs/{job_name}/export`
- [5.3.7 批量导出作业 - ExportJobList](APIs/exportjoblist-5-3-7.md) — `POST /v1/{project_id}/jobs/batch-export`
- [5.3.8 导入作业 - ImportJob](APIs/importjob-5-3-8.md) — `POST /v1/{project_id}/jobs/import`
- [5.3.9 立即执行作业 - RunOnce](APIs/runonce-5-3-9.md) — `POST /v1/{project_id}/jobs/{job_name}/run-immediate`
- [5.3.10 启动作业 - StartJob](APIs/startjob-5-3-10.md) — `POST /v1/{project_id}/jobs/{job_name}/start`
- [5.3.11 停止作业 - StopJob](APIs/stopjob-5-3-11.md) — `POST /v1/{project_id}/jobs/{job_name}/stop`
- [5.3.12 删除作业 - DeleteJob](APIs/deletejob-5-3-12.md) — `DELETE /v1/{project_id}/jobs/{job_name}`
- [5.3.13 停止作业实例 - StopJobInstance](APIs/stopjobinstance-5-3-13.md) — `POST /v1/{project_id}/jobs/{job_name}/instances/{instance_id}/stop`
- [5.3.14 重跑作业实例 - RestoreJobInstance](APIs/restorejobinstance-5-3-14.md) — `POST /v1/{project_id}/jobs/{job_name}/instances/{instance_id}/restart`
- [5.3.15 查询实时作业运行状态 - ShowJobStatus](APIs/showjobstatus-5-3-15.md) — `GET /v1/{project_id}/jobs/{job_name}/status`
- [5.3.16 查询作业实例列表 - ListJobInstances](APIs/listjobinstances-5-3-16.md) — `GET /v1/{project_id}/jobs/instances/detail`
- [5.3.17 查询作业实例详情 - ShowJobInstance](APIs/showjobinstance-5-3-17.md) — `GET /v1/{project_id}/jobs/{job_name}/instances/{instance_id}`
- [5.3.18 查询系统任务详情 - ListSystemTasks](APIs/listsystemtasks-5-3-18.md) — `GET /v1/{project_id}/system-tasks/{task_id}`
