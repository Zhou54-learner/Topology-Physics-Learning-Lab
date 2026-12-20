# Topology Physics Learning Lab / 拓扑物理基础学习

本仓库是**拓扑物理基础学习的独立工作区**，以刘老师的两页手稿为原始路线，以 Griffiths 的 *Introduction to Quantum Mechanics* 为量子力学主教材。ChatGPT 协助讲解、提问、检验和记录；学习者承担原理理解、无提示手推与物理解释的主体工作。

> **零基础起点、研究级理解深度、核心公式无提示独立推导、物理机制解释优先。**

**零基础**是课程设计原则，不是对学习者现有能力的否定：每一步不默认此前已掌握，熟悉的部分可在独立解释和推导后加速，但不跳过逻辑。

## 近期学习入口

**[蜂窝晶格中的 Berry 几何 · 第一次汇报（2026-12-18）](topics/2026-12-berry-geometry-report/README.md)**：汇报完成、会后反馈、两段物理主线及数值核对。12 月 20 日更新 [STATUS.md](STATUS.md)；下方第一轮及第二轮早期入口保留为历史资料。

[从复振幅到拓扑波导 · 第一轮归档](topics/2026-12-topological-waveguides/README.md)收录 26 讲教案、交互图谱、学习原话、三近邻手稿、动画与计算复核。第二轮从[绳上的红点](roadmap/figures/round-2-rope-pulse.png)开始，一次只讨论一幅物理图像。实际位置见 [STATUS.md](STATUS.md)。

原定的[12 月 13—18 日 · 从蜂窝晶格到光子晶体界面](roadmap/2026-12-haldane-to-photonics.md)按五个学习日和一次白板讲解安排。用同一组物理问题串联能带、两种反演、Berry 几何、陈数和界面输运。每一天先看题图，作出预测再展开推导任务。实际进度见 [STATUS.md](STATUS.md)。

## 学习主线

0A 必要数学与经典波动语言 → 0B Griffiths 量子力学基础 → 一维能带与 Bloch / 紧束缚 → Berry / 几何相位 → SSH（绕数） → Haldane（陈数） → 光子 Chern 绝缘体 → 2008 PRL / 2009 Nature → Valley 与 T/P 对称性。

基础补充源于**用户对教学方式的选择**；它不是刘老师手稿上的逐字原文。量子力学仍以 Griffiths 为主，数学与经典波动只是服务于理解的桥梁。

- [刘老师手稿及辨认范围](roadmap/teacher-notes.md)：保留原始事项与不确定之处。
- [八周指导性规划（2026-11-30—2027-01-23）](roadmap/eight-week-guidance.md)：阶段目标、首周逐日安排及动态调整原则。
- [从零起步的具体学习路径](roadmap/zero-based-study-sequence.md)：入门顺序、物理问题与推导目标。
- [学习地图与知识依赖](roadmap/learning-map.md)：明确哪些是手稿要求、哪些是学习设计补充。
- [掌握标准与教学协议](roadmap/mastery.md)：核心公式无提示手推，物理机制讲清楚。
- [基础知识索引与复习入口](foundations/README.md)：按知识点查找理论、学习证据、易错点及后续用途。
- [数学与波动桥梁](foundations/00-math-wave-tools.md)：从复振幅、干涉走向量子态语言。
- [Griffiths 量子力学](foundations/griffiths.md)：按零基础路线系统构建必要理论。
- [专题工作区](topics/README.md)：七个拓扑阶段的学习任务与检查点。
- [当前状态](STATUS.md)：真实完成状态与下次学习入口。
- [参考资料](references/README.md)：教材与两篇经典论文。

## 学习资产与检索方式

| 资产 | 入口与职责 |
| --- | --- |
| 课程主线 | roadmap/：为什么学、知识依赖与验收标准 |
| 可复用知识 | [foundations/](foundations/README.md) 与 topics/：按知识点检索、复习，区分教学计划和经审阅理论笔记 |
| 自主推导与证据 | [derivations/](derivations/README.md)：实际手推、原图、提示与修正 |
| 认知历程 | [learning-journal/](learning-journal/README.md)：按时间查找原话、误区、纠错与回顾 |
| 数值验证 | [experiments/](experiments/README.md)：经验证的计算、结果和物理解释；自主代码练习实际出现时再建 practice/ |

各入口通过链接关联，不复制多份原始记录。知识笔记为可复用的审阅后整理，不冒充个人独立推导。实际掌握状态及下次入口以 STATUS.md 与原始证据为准。任务分工、递进提示及留痕规范见 AGENTS.md；首次讲解并不意味着已长期掌握。

## 协作边界

这里只进行拓扑物理学习和必要的量子力学/数学/电磁学基础补充。AI4S 的学习、算法实践与相关项目属于另一条独立主线，不混入本仓库。

## 在科研工作体系中的定位

本仓库作为长期拓扑物理**主题工作台**，当前以理论学习和独立推导为主，未来按实际问题逐步积累小型实验、方法和研究构想。与其他主题工作台并列，不预设学术依赖；独立课题是否成立由本人决定。

- **向内接续：** [AGENTS.md](AGENTS.md) → [STATUS.md](STATUS.md) → 当前任务所需的路线、知识与原始证据；不必全库读取。获授权的共用原则和工作空间导航可由 Agent 通过其授权入口按需取得。
- **向外复用：** 原地维护知识、推导和实验，按需提供精确引用、验证边界及适用条件；跨主题构想与已验证关系分开，内容迁移或经验回流须符合实际授权。
- **阶段复盘：** [周报中心来源索引](https://github.com/Zhou54-learner/Personal-Research-Weekly-Report-Center/blob/main/sources/README.md)负责跨项目报告导航；本仓保留真实学习证据和状态，不重复维护报告系统。

私有治理入口由授权环境或私有导航提供，不在本公开仓库新增其地址或内容。具体接入和交接边界见 [AGENTS.md](AGENTS.md)。管理优化不改变学习进度、课程计划或验收标准。

## 从哪里开始

1. 阅读 [STATUS.md](STATUS.md) 和 [AGENTS.md](AGENTS.md)。
2. 按 STATUS.md 接续当前物理问题；需要回顾时使用知识索引定位实际证据，不做先行分班式诊断。
3. 每遇到核心知识点，都做独立复述、手推与变式检验；把不理解的地方留在学习日志，而不抢先录入 AI 的标准答案。

本仓库首先保证**真实、可追溯、可复验**，不追求繁重的自动化基础设施。
