# Topology Physics Learning Lab / 拓扑物理基础学习

本仓库是**拓扑物理基础学习的独立工作区**，以刘老师的两页手稿为原始路线，以 Griffiths 的 *Introduction to Quantum Mechanics* 为量子力学主教材。ChatGPT 协助讲解、提问、检验和记录；学习者承担原理理解、无提示手推与物理解释的主体工作。

> 目标不是尽快学完名词或复现图片，而是从物理问题出发，能够自己推导核心公式，并解释真实的物理过程。

## 学习主线

量子力学前置基础（补充） → 一维能带与 Bloch / 紧束缚 → Berry / 几何相位 → SSH（绕数） → Haldane（陈数） → 光子 Chern 绝缘体 → 2008 PRL / 2009 Nature → Valley 与 T/P 对称性。

- [刘老师手稿及辨认范围](roadmap/teacher-notes.md)：保留原始事项与不确定之处。
- [学习地图与知识依赖](roadmap/learning-map.md)：明确哪些是手稿要求、哪些是学习设计补充。
- [掌握标准与教学协议](roadmap/mastery.md)：核心公式无提示手推，物理机制讲清楚。
- [Griffiths 量子力学](foundations/griffiths.md)：按拓扑物理所需知识搭建基础。
- [专题工作区](topics/README.md)：七个阶段的学习任务与检查点。
- [当前状态](STATUS.md)：真实完成状态与下次学习入口。
- [参考资料](references/README.md)：教材与两篇经典论文。

## 记录的三类对象

1. **知识与计算**：推导放在 derivations/；数值实验放在 experiments/。
2. **个人认知过程**：困惑、第一次尝试、反馈、修正、再验证放在 learning-journal/。
3. **协作与出处**：区分「老师原始要求」「个人独立完成」「AI 提示/讲解」「参考文献」「待确认推断」。

## 协作边界

这里只进行拓扑物理学习和必要的量子力学/数学/电磁学基础补充。AI4S 的学习、算法实践与相关项目属于另一条独立主线，不混入本仓库。

## 从哪里开始

1. 阅读 [STATUS.md](STATUS.md) 和 [AGENTS.md](AGENTS.md)。
2. 用 [Griffiths 前置清单](foundations/griffiths.md) 做一次口头与手推诊断，**不要把未测内容标成已掌握**。
3. 建立第一份学习日志，并在适当时机开始一维 Bloch/能带模型。

本仓库首先保证**真实、可追溯、可复验**，不追求繁重的自动化基础设施。
