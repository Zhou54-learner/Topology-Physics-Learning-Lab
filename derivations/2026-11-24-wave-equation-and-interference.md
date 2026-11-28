# 2026-11-24｜波动方程、叠加与干涉：推导证据索引

本文件由 AI 根据用户提交的五张手稿转录关键步骤，原始照片见下方索引。原话与认知变化见 [学习日志](../learning-journal/2026-11-24-wave-superposition.md)。转录不冒充原始手写件。

| 任务 | 实际表现 | 证据状态 |
| --- | --- | --- |
| 从波形平移写右行波、简谐波参数 | $f(x-vt)$、$k=2\pi/\lambda$、$\omega=kv$ | independent-first-attempt；左行波未答 |
| 微元受力推导波动方程 | 合力表达正确；需小角度与斜率提示；初写 $y_t$ 为加速度，后纠正 | assisted；待无提示复推 |
| 已知波动方程求波速 | 独立令 $u=x-vt$ 作链式求导得 $v^2=T/\mu$ | independent-first-attempt（给定方程）；不是完整受力推导独立通过 |
| 证明线性叠加 | 对常系数线性组合直接求导并代入 | independent-first-attempt；一处中间下标笔误 |
| 两列等幅同向简谐波叠加 | 独立和差化积；相长相消条件正确 | independent-first-attempt；负振幅与零振幅相位需补 |
| 能量交叉项 | AI 给出平方展开及能量守恒解释 | demonstration；未检验 |

## 原始手写推导照片

1. [行波](images/2026-11-24/01-traveling-wave.jpg)
2. [弦波方程初次推导（含错误）](images/2026-11-24/02-wave-equation-first-attempt.jpg)
3. [弦波方程修正稿与波速](images/2026-11-24/03-wave-equation-corrected.jpg)
4. [线性叠加](images/2026-11-24/04-linear-superposition.jpg)
5. [相位与干涉](images/2026-11-24/05-phase-interference.jpg)

## 波动方程：受提示的推导和纠错

学习者已写出 $F_y=T(\sin\theta_2-\sin\theta_1)$。提示为 $\sin\theta\approx\tan\theta=y_x$（每处斜率小），微元近似质量 $\mu\Delta x$。初稿误写时间一阶导，后经 AI 指出应为加速度 $y_{tt}$。

规范化后的数学表达（AI 整理）：
$$
\mu\Delta x\, y_{tt}\approx T[y_x(x+\Delta x,t)-y_x(x,t)].
$$
取连续极限得 $y_{tt}=(T/\mu)y_{xx}$。适用：均匀、张力恒定、小斜率、无阻尼横波。

学习者随后独立完成的链式求导：
$$
u=x-vt,\quad y_x=f'(u),\quad y_t=-vf'(u),
$$
$$
y_{xx}=f''(u),\qquad y_{tt}=v^2f''(u).
$$
代入并对非平凡曲率波形确定 $v^2=T/\mu$。正速度大小为 $\sqrt{T/\mu}$（AI 补充取根约定）。

## 线性叠加：独立推导的数学结构

对 $y=C_1y_1+C_2y_2$，两边时间二阶偏导可写为 $C_1 y_{1,tt}+C_2 y_{2,tt}$，再代入两列波方程，利用空间二阶偏导的线性，得 $y_{tt}=(T/\mu)y_{xx}$。常数系数条件、同一齐次线性方程和相容边界条件需明确。

## 干涉：独立结果与待修正

学习者结果：
$$
y=2A\cos(\Delta\varphi/2)\cos(kx-\omega t+\Delta\varphi/2).
$$
相长 $\Delta\varphi=2n\pi$，相消 $\Delta\varphi=(2n+1)\pi$。

AI 修正：非负振幅取绝对值，负系数吸收到额外 $\pi$ 相位，零振幅时相位不定义。能量交叉项由 AI 讲解，未作独立推导。

## 复测待办

- [ ] 不看此文件，从受力独立推出弦波方程和波速，并自检量纲。
- [ ] 补写左行波及传播方向的依据。
- [ ] 独立处理负振幅、零振幅与合成波相位。
- [ ] 独立展开总场能量并解释两种相消的差异。

未进行复测，不宣称 L3/L4 全部达成。

## 2026-11-25 隔日复测追加

上方待办为11月24日历史记录。弦波方程与波速无提示完整复推正确；负振幅变式独立处理正确；能量交叉项已独立文字解释。左行波、完整能量展开、零振幅相位及量纲复核未单独提交。详见[复测证据](2026-11-25-complex-euler.md)。
