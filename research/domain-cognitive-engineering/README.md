# 种子驱动的领域认知工程 · SDCE

Seed-Driven Domain Cognitive Engineering (SDCE), V0.1

这是 Coordinate 中关于认知构建方法的独立研究模块，不替代主项目「个人坐标体系」的价值判断研究。它研究如何把人的意图转化为能够理解、验证、选择方案和支持实践的领域认知模型。

## 开始使用

[对照实验执行工具](tools/comparison-README.md)（待实际运行）

[端到端工作流与质量门槛](workflow.md) · [资源映射验收检查器（含可复核示例）](tools/README.md)

## 方法论

[完整工作流与基本原则](methodology.md) · [案例校准协议](case-calibration.md) · [资源映射协议](resource-mapping.md) · [进展与待验证事项](PROGRESS.md)

## 案例研究

- [Agent Harness：初始模型](studies/agent-harness/M0.md) · [校准](studies/agent-harness/M1-calibration.md) · [预留验证](studies/agent-harness/holdout-validation.md)
- [数据库事务：初始模型](studies/database-transactions/M0.md) · [校准](studies/database-transactions/M1-calibration.md) · [预留验证](studies/database-transactions/holdout-validation.md) · [可复现实验](studies/database-transactions/sqlite_concurrency.py)
- [跨领域初步反馈](studies/cross-domain-findings.md)

- [两领域资源映射试点](studies/resource-mapping-pilot.md)

- [实体库存补货：初始模型](studies/physical-inventory/M0.md) · [校准](studies/physical-inventory/M1-calibration.md) · [预留验证](studies/physical-inventory/holdout-validation.md) · [资源映射](studies/physical-inventory/resource-mapping-pilot.md)
- [第三领域迁移反馈](studies/transfer-feedback-round2.md) · [目录法公平对照协议（待执行）](studies/comparison-protocol.md)

## 独立技能

- [认知种子生长（Seed Domain Growth）](https://github.com/liamamilin/skills/tree/main/skills/seed-domain-growth)
- [领域案例校准（Domain Case Calibration）](https://github.com/liamamilin/skills/tree/main/skills/domain-case-calibration)

- [领域资源映射（Domain Resource Mapping）](https://github.com/liamamilin/skills/tree/main/skills/domain-resource-mapping)

当前为 V0.1 初始阶段交付：三个领域已完成有限的案例校准和留出文档检验，SQLite 有受控运行实验。工作流可作为实践候选方法使用，但尚未完成独立对照和广泛泛化证明。详见 [进展](PROGRESS.md)。
