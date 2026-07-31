# IAM 最小权限

## DataArts Studio

- workspace 只读角色，不加大权限。
- 403 视为 incomplete 源，不自动请求更大权限。

## MRS

- `mrs:cluster:listJobs`（别名 `mrs:job:list`），范围限定到目标 cluster。

## CDM

- `CDM ReadOnlyAccess`，不使用 `CDM Administrator`。
