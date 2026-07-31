# data-integration

- API 数量：28
- 参考知识单元：36

## API 索引

- [4.1.1 查询集群详情 - ShowClusterDetail](APIs/showclusterdetail-4-1-1.md) — `GET /v1.1/{project_id}/clusters/{cluster_id}`
- [4.1.2 删除集群 - DeleteCluster](APIs/deletecluster-4-1-2.md) — `DELETE /v1.1/{project_id}/clusters/{cluster_id}`
- [4.1.3 查询所有可用区 - ShowAvailabilityZones](APIs/showavailabilityzones-4-1-3.md) — `GET /v1.1/{project_id}/regions/{region_id}/availability_zones`
- [4.1.4 查询支持的版本 - ShowDatastores](APIs/showdatastores-4-1-4.md) — `GET /v1.1/{project_id}/datastores`
- [4.1.5 查询版本规格 - ShowFlavors](APIs/showflavors-4-1-5.md) — `GET /v1.1/{project_id}/datastores/{datastore_id}/flavors`
- [4.1.6 查询规格详情 - ShowFlavorDetail](APIs/showflavordetail-4-1-6.md) — `GET /v1.1/{project_id}/flavors/{flavor_id}`
- [4.1.7 查询所有集群的企业项目ID - ShowEnterpriseProjects](APIs/showenterpriseprojects-4-1-7.md) — `GET /v1.1/{project_id}/enterprise-projects`
- [4.1.8 查询集群的企业项目ID - ShowClusterEnterpriseProjects](APIs/showclusterenterpriseprojects-4-1-8.md) — `GET /v1.1/{project_id}/clusters/{cluster_id}/enterprise-projects`
- [4.1.9 查询集群实例信息 - ShowInstanceDetail](APIs/showinstancedetail-4-1-9.md) — `GET /v1.1/{project_id}/instances/{instance_id}`
- [4.1.10 修改集群 - ModifyCluster](APIs/modifycluster-4-1-10.md) — `POST /v1.1/{project_id}/cluster/modify/{cluster_id}`
- [4.1.11 重启集群 - RestartCluster](APIs/restartcluster-4-1-11.md) — `POST /v1.1/{project_id}/clusters/{cluster_id}/action`
- [4.1.12 启动集群 - StartCluster](APIs/startcluster-4-1-12.md) — `POST /v1.1/{project_id}/clusters/{cluster_id}/action`
- [4.1.13 停止集群（待下线） - StopCluster](APIs/stopcluster-4-1-13.md) — `POST /v1.1/{project_id}/clusters/{cluster_id}/action`
- [4.1.14 创建集群 - CreateCluster](APIs/createcluster-4-1-14.md) — `POST /v1.1/{project_id}/clusters`
- [4.1.15 查询集群列表 - ListClusters](APIs/listclusters-4-1-15.md) — `GET /v1.1/{project_id}/clusters`
- [4.2.1 查询作业 - ShowJobs](APIs/showjobs-4-2-1.md) — `GET /v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}`
- [4.2.2 删除作业 - DeleteJob](APIs/deletejob-4-2-2.md) — `DELETE /v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}`
- [4.2.3 修改作业 - UpdateJob](APIs/updatejob-4-2-3.md) — `PUT /v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}`
- [4.2.4 随机集群创建作业并执行 - CreateAndStartRandomClusterJob](APIs/createandstartrandomclusterjob-4-2-4.md) — `POST /v1.1/{project_id}/clusters/job`
- [4.2.5 停止作业 - StopJob](APIs/stopjob-4-2-5.md) — `PUT /v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}/stop`
- [4.2.6 指定集群创建作业 - CreateJob](APIs/createjob-4-2-6.md) — `POST /v1.1/{project_id}/clusters/{cluster_id}/cdm/job`
- [4.2.7 启动作业 - StartJob](APIs/startjob-4-2-7.md) — `PUT /v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}/start`
- [4.2.8 查询作业状态 - ShowJobStatus](APIs/showjobstatus-4-2-8.md) — `GET /v1.1/{project_id}/clusters/{cluster_id}/cdm/job/{job_name}/status`
- [4.2.9 查询作业执行历史 - ShowSubmissions](APIs/showsubmissions-4-2-9.md) — `GET /v1.1/{project_id}/clusters/{cluster_id}/cdm/submissions`
- [4.3.1 创建连接 - CreateLink](APIs/createlink-4-3-1.md) — `POST /v1.1/{project_id}/clusters/{cluster_id}/cdm/link`
- [4.3.2 查询连接 - ShowLink](APIs/showlink-4-3-2.md) — `GET /v1.1/{project_id}/clusters/{cluster_id}/cdm/link/{link_name}`
- [4.3.3 删除连接 - DeleteLink](APIs/deletelink-4-3-3.md) — `DELETE /v1.1/{project_id}/clusters/{cluster_id}/cdm/link/{link_name}`
- [4.3.4 修改连接 - UpdateLink](APIs/updatelink-4-3-4.md) — `PUT /v1.1/{project_id}/clusters/{cluster_id}/cdm/link/{link_name}`

## 参考资料

- [4.4.1.1 关系数据库连接](references/4.4.1.1.md)
- [4.4.1.2 OBS连接](references/4.4.1.2-obs.md)
- [4.4.1.3 HDFS连接](references/4.4.1.3-hdfs.md)
- [4.4.1.4 HBase连接](references/4.4.1.4-hbase.md)
- [4.4.1.5 CloudTable连接](references/4.4.1.5-cloudtable.md)
- [4.4.1.6 Hive连接](references/4.4.1.6-hive.md)
- [4.4.1.7 FTP/SFTP连接](references/4.4.1.7-ftp-sftp.md)
- [4.4.1.8 MongoDB连接](references/4.4.1.8-mongodb.md)
- [4.4.1.9 Redis连接](references/4.4.1.9-redis.md)
- [4.4.1.10 Kafka连接](references/4.4.1.10-kafka.md)
- [4.4.1.11 DIS连接](references/4.4.1.11-dis.md)
- [4.4.1.12 Elasticsearch/云搜索服务(CSS)连接](references/4.4.1.12-elasticsearch-css.md)
- [4.4.1.13 DLI连接](references/4.4.1.13-dli.md)
- [4.4.1.14 DMS Kafka连接](references/4.4.1.14-dms-kafka.md)
- [4.4.2.1 源端为关系数据库](references/4.4.2.1.md)
- [4.4.2.2 源端为对象存储](references/4.4.2.2.md)
- [4.4.2.3 源端为HDFS](references/4.4.2.3-hdfs.md)
- [4.4.2.4 源端为Hive](references/4.4.2.4-hive.md)
- [4.4.2.5 源端为HBase/CloudTable](references/4.4.2.5-hbase-cloudtable.md)
- [4.4.2.6 源端为FTP/SFTP](references/4.4.2.6-ftp-sftp.md)
- [4.4.2.7 源端为HTTP/HTTPS](references/4.4.2.7-http-https.md)
- [4.4.2.8 源端为MongoDB/DDS](references/4.4.2.8-mongodb-dds.md)
- [4.4.2.9 源端为Redis](references/4.4.2.9-redis.md)
- [4.4.2.10 源端为DIS](references/4.4.2.10-dis.md)
- [4.4.2.11 源端为Kafka](references/4.4.2.11-kafka.md)
- [4.4.2.12 源端为Elasticsearch/云搜索服务](references/4.4.2.12-elasticsearch.md)
- [4.4.3.1 目的端为关系数据库](references/4.4.3.1.md)
- [4.4.3.2 目的端为OBS](references/4.4.3.2-obs.md)
- [4.4.3.3 目的端为HDFS](references/4.4.3.3-hdfs.md)
- [4.4.3.4 目的端为Hive](references/4.4.3.4-hive.md)
- [4.4.3.5 目的端为HBase/CloudTable](references/4.4.3.5-hbase-cloudtable.md)
- [4.4.3.6 目的端为DDS](references/4.4.3.6-dds.md)
- [4.4.3.7 目的端为Elasticsearch/云搜索服务](references/4.4.3.7-elasticsearch.md)
- [4.4.3.8 目的端为DLI](references/4.4.3.8-dli.md)
- [4.4.3.9 目的端为DIS](references/4.4.3.9-dis.md)
- [4.4.4 作业任务参数说明](references/4.4.4.md)
