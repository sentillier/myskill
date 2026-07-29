# 验证方法

## 6 步实机验证

1. **凭证门**：缺失退出 2，dummy 通过退出 0。
2. **语法与输入校验**：`py_compile` + `--plan`。
3. **KooCLI `--help` 复核**：对每个 Operation 执行 `hcloud <Service> <Operation> --help`，确认参数与 `api-operation-matrix.md` 一致。
4. **SDK `_http_info.resource_path` 比对**：与 `api-paths.md` 一致。
5. **只读运行时验证**：专用测试项目、已知 workspace/cluster，确认无写操作、fallback 行为、空结果完整覆盖、403/截断标记 incomplete。
6. **Leak scan**：`rg` 凭证模式扫描，确保 AK/SK 不进日志/报告。
