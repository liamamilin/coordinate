# 研究进展 · Progress

## 2026-12-28
- [x] 术语和整体工作流 V0.1
- [x] 认知种子生长 Skill：已在 skills 仓库发布
- [x] 案例校准 Skill：已在 skills 仓库发布
- [x] 建立独立的 SDCE 方法论研究目录
- [x] 选择 Agent Harness 与数据库事务建立 M0，固定预期，选取有来源的校准及留出案例
- [x] 两领域初步校准与预留案例文档检验、SQLite 本地对照实验；记录 M0→M1 差异及跨领域候选反馈（未证实广泛泛化）
- [x] 建立资源映射方法、输出结构与独立 Skill（V0.1）
- [ ] 整合工作流与质量门槛，整理便于查阅的网页或文档导航

当前技能通过格式检查，示例为说明性案例；尚未完成实证验证，不能将其当作已确认的跨领域规律。后续先从真实案例开始，不重复写入既有成果。

## 2026-12-28 · 第一轮实证研究
- [Agent Harness](studies/agent-harness/M0.md)：[校准](studies/agent-harness/M1-calibration.md)、[留出验证](studies/agent-harness/holdout-validation.md)。3 项直接支持、1 项部分支持；跨进程故障恢复仍未知。
- [数据库事务](studies/database-transactions/M0.md)：[校准](studies/database-transactions/M1-calibration.md)、[留出验证](studies/database-transactions/holdout-validation.md)、[实验脚本](studies/database-transactions/sqlite_concurrency.py)。SQLite 3.55.0 实验断言通过，PostgreSQL 17 官方资料支持三个预定判据。
- [初步元认知反馈](studies/cross-domain-findings.md)：职责/机制/承担主体分离、多对多关系、语义范围、命题级证据与条件停止。
- 下一轮：建立非软件领域的第三组案例或其他对照检验，并推进资源映射方法与 Skill。保留不确定性：本轮尚未测试真实 Agent 任务、实际 PostgreSQL 运行或断电恢复，不能宣称普遍有效或优于目录式方法。

## 2026-12-28 · 资源映射增量
- 新增 [资源映射协议](resource-mapping.md)、[两领域试点](studies/resource-mapping-pilot.md) 和 [独立 Skill](https://github.com/liamamilin/skills/tree/main/skills/domain-resource-mapping)。
- 引入需求槽位、逐边证据、硬约束过滤、组合兼容性及验收任务；复用既有证据，未新增运行实验或核查价格。
- 下一轮优先非软件领域第三组案例及目录式对照，随后整合质量门槛。尚未验证资源映射的实际效率或生产可行性。

## 2026-12-28 · 非软件领域迁移及比较协议
- [x] 冻结实体库存补货 [M0](studies/physical-inventory/M0.md)，用 Toyota、University Hospitals Sussex 官方资料进行 [M1 校准](studies/physical-inventory/M1-calibration.md)，固定 M1 后读取 DLA 一般工业用品历史流程的 [预留验证](studies/physical-inventory/holdout-validation.md)：三项直接支持，一项部分支持；没有现场实验及实际绩效验证。
- [x] [非软件资源映射试点](studies/physical-inventory/resource-mapping-pilot.md)：普通办公用品候选组合、约束、可观察验收；未实际部署。
- [x] [第三领域元认知反馈](studies/transfer-feedback-round2.md)：职责/实现分离获得额外案例支持，新增候选规则“现实状态、表征信号、实际行动、观察结果不能相互替代”。
- [x] [公平对照协议](studies/comparison-protocol.md)：固定任务、证据包、强基线、评分尺度、留出案例；尚未执行比较，不能宣称 SDCE 优于目录整理。
- 下一轮：整合端到端工作流、质量门槛和文档导航；如果可独立运行对照任务，则按协议实施，否则明确记录缺失条件。原有个人坐标体系未修改。
