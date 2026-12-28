# Agent Harness：预留案例检验（2026-12-28）

[固定 M1](M1-calibration.md) 提交 8f92c7b24025af4020550cb4e8b176d0f513f447，先于本轮访问预留案例。未为获得匹配修改 M1。

## 案例 A-V1

Hugging Face smolagents CodeAgent：官方 [Building Agents That Use Code](https://huggingface.co/learn/agents-course/unit2/smolagents/code_agents)、[Manage your agent’s memory](https://huggingface.co/docs/smolagents/en/tutorials/memory)、[Agents API reference](https://huggingface.co/docs/smolagents/main/reference/agents)，访问 2026-12-28。来源为在线文档，未锁定版本或实际调用模型。案例实现以代码动作而非仅函数调用参数表达行动。

| 事先固定判据 | 文档独立抽取 | 结果 |
|---|---|---|
| V-A1 动作执行及观察区分 | 课程解释从模型输出提取代码，交给执行器执行，结果进入 ActionStep | Match：A1 抽象不取决于 JSON 工具协议 |
| V-A2 迭代与完成/限额 | 记忆教程示范逐步运行，条件为无最终答案且步数未超限；API 提供 max_steps | Match：A2 的继续与结束机制 |
| V-A3 状态/上下文区分 | 运行日志和 ActionStep 存储步骤记录；write_memory_to_messages() 将记录转换为模型消息 | Match（主要语义）：运行记录与模型输入不同；不证明所有 A3 子节点都有独立存储 |
| V-A4 恢复/记忆及适用范围 | 记录可读取、修改、回放；文档展示逐步推进 | Partial：运行记忆可见；跨进程恢复、持久化、幂等及平台归属 Unknown。观察历史回放不等于故障恢复。 |

## 结果

三个预定判据得到直接文档支持；一个部分支持、关键恢复条件未知。未发现使 M1 核心划分失效的证据。不把这个结果表述为百分比准确率或普遍规律；案例选择基于先验知识，非盲测。M1 可以初步支持定位问题和资源映射，但跨进程恢复、高风险工具授权与真实任务性能仍需专项验证。
