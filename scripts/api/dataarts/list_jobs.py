"""B2 DataArts 作业发现 — ListFactoryJobs。

KooCLI 7.2.12 不支持此操作，需 SDK 或签名 REST fallback。
最小可闭环 demo 跳过此步，由用户直接提供 dataarts_job_names。

TODO 后续扩展实现 call() 签名：
  call(config, executor, credentials, execution) -> (job_names, meta)
"""
from __future__ import annotations


def call(*args, **kwargs):
    raise NotImplementedError("B2 ListFactoryJobs — KooCLI unsupported, requires SDK/REST fallback")
