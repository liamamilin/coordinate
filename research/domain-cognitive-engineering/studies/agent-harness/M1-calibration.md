# Agent Harness：M1 校准记录（2026-12-28）

基线：[M0](M0.md)，提交 0aa18459c1f8577ac582a3c42c3eac1a001b1690，早于本次资料检索。本次是文档机制检验，不是 Agent 真实运行效果实验。以下 M1 固定后才访问预留的 smolagents 资料。

## 校准案例与独立抽取

A-C1：OpenAI Agents SDK 的 Runner（Python，官方在线文档，访问 2026-12-28）。
- [Running agents / Runner lifecycle](https://openai.github.io/openai-agents-python/running_agents/): Runner 根据模型响应选择返回、继续、调用工具、切换 agent 或暂停；默认将工具结果交还模型，限制模型调用轮数。
- [Results](https://openai.github.io/openai-agents-python/results/): 运行结果不一定是最终答案，可能是审批中断或检查点；状态可保存供恢复。
- [Tracing](https://openai.github.io/openai-agents-python/tracing/): 记录运行过程的 traces/spans。记录不是质量评价本身。
- 证据范围：文档所述 Python SDK 接口和流程；未运行 SDK、未核对固定发行版本，不推断性能及所有配置行为。

A-C2：LangGraph 的 persistence / Functional API（官方在线文档，访问同日）。
- [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence): checkpointer 保存线程级图状态，store 保存跨线程应用数据；Agent Server 可代为管理持久化设施。
- [Functional API](https://docs.langchain.com/oss/python/langgraph/functional-api): 恢复可能从入口重放，以已完成任务结果避免重复工作；未完成任务可能重跑，外部写入需要幂等或检查既有结果。
- 证据范围：所述 API 和部署模式；非所有图或运行模式的保证，不将 InMemory 示例等同跨进程故障恢复。

## 差异与修订

| M0 预期/节点 | 观测/差异 | 处理 |
|---|---|---|
| AP1 / A1 | C1 Match：工具执行与模型调用有职责边界 | 保留；工具结果由运行器处理，执行具体归属根据接口确认 |
| AP2 / A2 | C1 Partial：不能只分继续/完成，还存在审批暂停、checkpoint、handoff | 引入明确的停止/暂停/恢复状态类型；交接只是某些方案的路由 |
| AP3 / A3、A5 | C2 Match + Partial：线程状态与跨线程 store 需要区分 | A3 拆为模型输入上下文、运行状态、可选跨运行记忆 |
| AP4 / A5 | C2 Conflict（若把“自身”理解为应用本地实现）：托管平台可承担持久化；Functional API 依赖任务结果重放 | 将恢复职责与承担方式拆开；增加状态持久性、重放边界和副作用一致性条件 |
| AP5 / A6 | C1 Partial：tracing 直接证实记录，不直接证明评价质量 | 记录/观察与评估/判分分开；评估实现未查证，Unknown |
| A4 | C1 文档显示输出检查、审批、轮数限制 | 分开结果约束、动作授权、预算和失败策略；具体沙箱权限未验证 |

## M1：修正后的生成结构

种子保持 S-A：模型调用输出候选结果或下一步信号。
- A1 执行边界（action proposal → tool/host execution → observation）；动作若真实产生副作用，明确执行主体、权限和幂等条件。
- A2 控制层（推进、停止、暂停、交接、异常）；多步骤任务需有推进规则，控制可归模型驱动、显式图或外部控制器。
- A3 信息层：A3a 模型上下文（每轮传入的内容）、A3b 运行状态（控制所需的状态）、A3c 跨运行记忆（条件性）。三者可能共享数据但语义不同。
- A4 约束：输出检查、行动审批、预算、错误处理（均按任务与风险选择）。
- A5 恢复：指定故障模型、可恢复状态、保存/重放粒度与执行归属（应用、框架、托管运行时等）。重复执行与外部副作用需要单独设计；只保存状态不保证恰好一次执行。
- A6 可观测性（记录事件及诊断）和评价（依据成功条件判定结果），后者在此为实践目标推导，未由本次资料验证具体实现。

## 预留验证的固定判据

smolagents CodeAgent 文档须独立检验：V-A1 动作执行及观察区分；V-A2 迭代与完成/限额；V-A3 状态/上下文区分；V-A4 是否声明恢复、记忆机制及其适用范围。未提供证据时标 Unknown，不把未提及当不存在。若发生阻断性冲突保留记录，不能边看边修 M1 后声称原模型通过。

尚未检验的内容：真实失败链、外部服务幂等的实际有效性、安全授权完整性、评估判分、成本与性能。模型**探索性校准完成；独立验证未完成**。
