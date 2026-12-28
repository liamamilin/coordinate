# 数据库事务：预留案例检验（2026-12-28）

[固定 M1](M1-calibration.md) 提交 b8232f94d996cb3c9b826c5f0297d5db9f870ce6，先于本轮读取预留资料。未修改 M1。

## 案例 D-V1

PostgreSQL 17（固定文档大版本）：[Transaction Isolation](https://www.postgresql.org/docs/17/transaction-iso.html)、[MVCC Introduction](https://www.postgresql.org/docs/17/mvcc-intro.html)、[Serialization Failure Handling](https://www.postgresql.org/docs/17/mvcc-serialization-failure-handling.html)，访问 2026-12-28。不是实际 PostgreSQL 运行实验。

| 事先固定判据 | 观测 | 结果 |
|---|---|---|
| V-D1 逻辑事务及可见性 | 文档依据隔离等级描述不同可见性；Serializable 的成功并发效果应等价于某个串行顺序 | Match：D1/D3a |
| V-D2 替代的并发机制 | MVCC 使用数据版本与快照；可用显式表/行锁，SSI 监控依赖关系 | Match：D3b 不是 SQLite 的实现列表；不能假设没有任何锁等待 |
| V-D3 失败及重试语义 | 部分隔离等级下可能发生 serialization_failure；官方建议重试完整事务及决定 SQL 的逻辑 | Match：D5，失败语义需依实现解释 |

D2 边界：文档中的交叉读写例子显示，不同隔离等级可能改变同时提交是否有效；这支持将业务正确性与隔离选择联系起来，但不能从中推出任意业务规则自动成立。D4 的具体 WAL 持久性、故障恢复、同步配置和 D6 的实测吞吐不在预定材料内，保持 Unknown。

结论：M1 对三个预定问题有文档层面的跨引擎迁移能力，并且无需引入 SQLite 专有机制。仍不能宣称完全覆盖各数据库实现、真实工作负载及故障恢复。没有进行盲法、随机抽样或对照实验。
