# 资源映射验收记录检查器

轻量的 Python 标准库程序，仅检查资源映射交接合同的结构和显式状态；不是外部事实验证、模型逻辑证明或生产可靠性测试。不需安装第三方依赖。

## 运行

在本目录执行：

    python3 -m unittest -v
    python3 validate_readiness.py sqlite-readiness.json

2026-12-28 执行记录：10 个单元测试均通过。示例引用此前实测的 SQLite 3.55.0 双连接试验，本次没有重新运行 SQLite 实验。

结果：
- lab-demo：verified_for_declared_scope（仅声明的主动回滚及双连接读写实验）。
- production-candidate：blocked（S3 故障持久性、S4 完整错误处理无证据支持的已选映射；组合兼容性和生产验收未通过）。

## Manifest 结构

- schema_version、model_ref：固定认知模型。
- evidence：ID、kind（document / experiment）、source、scope、date。
- slots：ID、模型节点、具体需求与可观察验收条件。
- resources：ID、实际机制。
- mappings：槽位×资源、状态（documented / tested / unknown / excluded）、条件、范围及证据引用；排除项不算覆盖。
- profiles：每种实践意图独立指定限制、必要槽位、已选资源、组合兼容性及实际验收。

同一份 manifest 可以包含多个不共享验收结论的目标。若必需槽位没有得到支持的映射、兼容性冲突或验收失败，则 blocked；若有支持的路径但尚未实际验收，candidate；只有每项必要槽位有 tested 映射、组合 tested、验收 passed，才返回 verified_for_declared_scope。

程序退出码只反映 manifest 是否结构有效；合法 manifest 完全可能包含 blocked 方案。不要用命令成功退出替代就绪判定。

## 人工复核

证据引用存在不等于来源可访问、内容正确或适用于声明条件。运行前后仍应核验来源、版本、真实验收范围和资源可用性；程序不能识别编造证据、范围不匹配、隐藏成本或遗漏的必需槽位。对严重后果的实际场景需额外验证。程序故意不自动修改模型、资源或放行部署。

该工具用于第一版质量门槛试点，非默认所有领域必须维护 JSON。
