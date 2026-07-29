"""B2 DataArts 作业发现 — ListFactoryJobs。

作业名发现的唯一 API。KooCLI 7.2.12 不支持此操作，需 SDK 或签名 REST 通道。
最小可闭环 demo 不调用 B2——作业名由用户在配置中提供（dataarts_job_names）。
B1 ListFactoryTaskOverview 只返回实例状态计数，不返回失败作业名，不能替代 B2。

B2 保留为后续"全量作业清单"场景的扩展。

TODO 后续扩展实现 call() 签名：
  call(config, executor, credentials, execution) -> (job_names, meta)
"""
from __future__ import annotations


def call(*args, **kwargs):
    raise NotImplementedError("B2 ListFactoryJobs — KooCLI unsupported, requires SDK/REST fallback")
