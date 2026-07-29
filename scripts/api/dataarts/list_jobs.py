"""B2 DataArts 作业发现 — ListFactoryJobs。

KooCLI 7.2.12 不支持此操作。
最小可闭环 demo 不需要此步——B1 ListFactoryTaskOverview 返回的概览已含作业名 + 各状态计数，
可从中发现 fail>0 的作业名，消除对 ListFactoryJobs 的依赖。

B2 保留为后续"全量作业清单"场景的扩展（需 SDK 或签名 REST 通道）。

TODO 后续扩展实现 call() 签名：
  call(config, executor, credentials, execution) -> (job_names, meta)
"""
from __future__ import annotations


def call(*args, **kwargs):
    raise NotImplementedError("B2 ListFactoryJobs — KooCLI unsupported, requires SDK/REST fallback")
