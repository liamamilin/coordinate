# 两领域资源映射试点

本轮复用已校准 M1 与前轮证据，不重新宣称验证。价格、当前版本、许可证和生产运行性能未重新核查。目的为检验映射结构是否能支持实际选择。

## Agent Harness
意图：构建可执行外部工具的多步 Agent；若需人工审批及跨进程恢复，则作为条件必需。基线 [M1](agent-harness/M1-calibration.md)。

| 槽位 | 验收条件 | 资源与机制 | 条件及证据 |
|---|---|---|---|
| A1 执行 | 工具结果返回控制循环 | OpenAI Agents SDK Runner；smolagents CodeAgent | [Runner](https://openai.github.io/openai-agents-python/running_agents/) / [CodeAgent](https://huggingface.co/learn/agents-course/unit2/smolagents/code_agents)；文档支持不同动作表达；未实测 |
| A2 控制 | 可完成或按预算停止 | Runner max turns；CodeAgent max_steps | 前轮文档支持；不能等同成本上限 |
| A3b/A5 恢复 | 进程退出后可继续，外部写入不重复 | LangGraph checkpointer + 持久化后端 + 应用幂等设计 | [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)、[Functional API](https://docs.langchain.com/oss/python/langgraph/functional-api)；条件性文档支持，后端及故障测试未完成 |
| A6 诊断 | 可追溯执行事件 | [SDK tracing](https://openai.github.io/openai-agents-python/tracing/) | 文档支持记录，不代表自动评估 |

组合 A：短程工具任务，Runner + 明确停止条件 + 应用测试；候选文档路径，不声称完整安全配置。组合 B：需耐久执行时，单独考虑 LangGraph + 持久化后端 + 幂等机制，不默认与 Runner 混装。验收：模拟工具失败、超限及进程退出，检查结果与重复副作用。审批权限、评价、成本均需补证；恢复需求未满足前不得称生产就绪。

## 数据库事务
意图：单机应用更新数据，读者可持续读取，写者尽可能不被读者阻塞；不要求多个同时写入者。基线 [M1](database-transactions/M1-calibration.md)。

| 槽位 | 验收条件 | 资源 | 条件及证据 |
|---|---|---|---|
| D1 | 主动回滚恢复原值 | SQLite 事务 | 前轮实验支持 |
| D3a/D3b | 读事务维持快照且写者可提交 | SQLite WAL | [WAL](https://www.sqlite.org/wal.html) 与前轮实验支持该特定双连接场景 |
| D3b 替代 | 允许读者结束后写者提交 | SQLite DELETE | 前轮实验出现 SQLITE_BUSY；不满足当前非阻塞目标 |
| D4 | 满足故障持久性要求 | 同步配置及恢复机制 | 未做断电测试，不能确认 |
| D5 | 正确处理失败与重试 | 应用事务重试策略 | 前轮仅演示特定忙冲突；完整策略待测 |

组合：SQLite WAL + 明确事务边界 + 应用错误处理；前轮实验支持部分验收，不证明生产吞吐和持久性。回退：若读写并发要求降低，可考虑 DELETE；若多写者需求增长，重新评估引擎，而非盲目切换。PostgreSQL 作为另一路径需单独验证部署、隔离与重试，不直接拼入 SQLite 组合。

## 方法反馈
资源可同时满足多个槽位，但证据须逐边记录；组合兼容性不能从单项能力推出。条件不成立的资源保留为排除项，可解释选择。资源映射能暴露未知项，但尚未证明比普通搜索更快。下一步需非软件领域及实际任务对照。
