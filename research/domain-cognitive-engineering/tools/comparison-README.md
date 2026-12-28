# SDCE 对照实验执行工具

本工具实现 [比较协议](../studies/comparison-protocol.md) 的部分机械步骤，不调用模型，不生成实验结果，不证明评审独立性。

1. 研究者先建立 task.json：intent、scope、evidence（两组共同的固定证据正文及来源）、holdout（预留材料及来源）、budget（相同 token/时间约束）、model（固定模型版本）。预先提交任务哈希及评分协议；不得把留出内容混入 evidence。
2. `python comparison_runner.py prepare task.json run-input`。仅把 B-input.json、S-input.json 分别交给两个隔离会话；不要给它们目录访问权限。记录真实模型版本、输入输出 token、时间和工具调用；若无法控制，标记偏差。
3. 将两组原始输出分别保存 B.md、S.md 并固定提交。 `python comparison_runner.py blind B.md S.md review`。仅向独立评审者提供 X.json、Y.json、共同任务、证据、holdout 与固定评分协议；PRIVATE-key.json 必须保密至评分冻结。方法特征可能暴露分组，不能保证盲法。
4. 评分文件格式：顶层 X、Y；每组含 structure、problem_location、evidence、transfer、action 五项，每项为 {"score":3,"reason":"引用输出与证据的理由"}；无法评价填 null。留出测试需分别记录两组对新案例的解释，不因初始输出缺少未提供材料而直接扣分。
5. `python comparison_runner.py score ratings.json`。固定评分后解盲，报告分数、缺项、预算偏差、关键错误、证据及混杂因素。不以两组总分差证明因果优势。
6. 测试：`python -m unittest test_comparison_runner.py`（在 tools 目录执行）。

当前工具只提供准备、随机标签、内容哈希与评分格式检查；不强制隔离、预算、证据真实性或留出测试执行。实际实验仍需外部模型运行和独立评审。
