# 2026-11-30｜复指数复测、复共轭、干涉与弦波色散

学习日期 2026-11-30；文字整理日期 2026-12-01。AI 根据本人手稿和实际对话转录、审阅，不是本人原始笔记。六张手稿原图已归档并逐张通过 SHA-256 核验，原图与校验值见[素材清单](2026-11-30-source-manifest.md)。原话及教学过程见[日志](../learning-journal/2026-11-30-complex-amplitude-dispersion.md)。

## Q15：一阶复数方程复测与补证

- independent-retest（01）：从 $z'=(a+i\omega)z$、$z(0)=z_0$ 分离变量。错误地写成 $\ln|z|=(a+i\omega)t+C$，丢失相位。最终特解 $z_0e^{(a+i\omega)t}$ 正确，代回验证正确；注意到零初值，但没有证明唯一性。

  ![图 01：Q15 与 Q17 的复测原稿](images/2026-11-30/01-q15-q17-retest.jpg)

- assisted（02）：AI 指出实对数不能代替复对数，提示极坐标法。本人使用乘积求导得到 $r'=ar,\ \theta'=\omega$（非零状态），正确调用积分因子求 $r=Ce^{at}$；手稿中的 $\theta=\omega t$ 遗漏初相位，部分中间式漏写 $\theta'$、变量 $x/t$ 混用。

  ![图 02：Q15 经提示后的极坐标补证](images/2026-11-30/02-q15-polar-supplement.jpg)

- demonstration：AI 补充 $\theta=\omega t+\theta_0,\ r=|z_0|e^{at}$，从而 $z=z_0e^{(a+i\omega)t}$。对任意解直接求导 $[ze^{-(a+i\omega)t}]'=0$，初值唯一确定常数，包含零解。此证明不是本人完成。

结论：极坐标核心分解正确，积分因子应用正确；任意初相位、严格唯一性及不丢失复数信息的无提示完整复推仍待验证。

## Q17：增长、衰减与振荡

independent-retest（01 及文字）：正确区分 $az$ 径向与 $i\omega z$ 切向，解释 $a<0,\omega>0$ 时逆时针向内螺旋，$\omega=0$ 时无振荡。AI 补充零中心包络及 $a=\omega=0$ 时状态不变；这些补充不计为个人独立证明。核心物理解释复测通过。

Q17 的手写部分见[图 01 下半页](images/2026-11-30/01-q15-q17-retest.jpg)。

## Q18：复共轭

independent-first-attempt（03）：从 $z=x+iy,\ z^*=x-iy$ 展开正确证明 $zz^*=|z|^2$、$(z_1+z_2)^*=z_1^*+z_2^*$、$(z_1z_2)^*=z_1^*z_2^*$、$(e^{i\theta})^*=e^{-i\theta}$（$\theta$ 实数）。本人正确说明叠加后的模平方会出现与相位差有关的交叉项。四项首次独立推导正确，长期记忆待后续调用。

![图 03：Q18 复共轭四项推导原稿](images/2026-11-30/03-q18-complex-conjugate.jpg)

## Q19：任意振幅的同频同向干涉

independent-first-attempt（04）：从 $\tilde A=\tilde A_1+\tilde A_2$ 正确展开
$$
|\tilde A|^2=A_1^2+A_2^2+2\operatorname{Re}(\tilde A_1\tilde A_2^*).
$$
下一步遗漏取实部，错误保留复指数；$\Delta\varphi=\pi/2$ 的结果出现虚项。按 $\Delta\varphi=\varphi_2-\varphi_1$ 约定，该乘积指数应为 $-i\Delta\varphi$。同相、反相与不等幅最小振幅结论正确，但错误的一般式不足以证明这些结论。独立证明整体相位变换 $|e^{i\alpha}\tilde A|^2=|\tilde A|^2$ 正确（$\alpha$ 实数）。

![图 04：Q19 首次尝试（含原始错误）](images/2026-11-30/04-q19-first-attempt.jpg)

assisted（06）：AI 指出实部遗漏与相位差符号，要求从正确的交叉项重推；本人得到
$$
|\tilde A|^2=A_1^2+A_2^2+2A_1A_2\cos\Delta\varphi.
$$
正交相位 $\pi/2$ 得 $|\tilde A|=\sqrt{A_1^2+A_2^2}$；等幅时使用半角关系得到 $|\tilde A|^2=4A^2\cos^2(\Delta\varphi/2)$，与先前三角方法一致。AI 补充取非负平方根 $2A|\cos(\Delta\varphi/2)|$。不等幅不可能完全相消；整体相位与相对相位的独立完整几何解释未另提交。保留首次错误与补证；任意振幅公式待无提示迁移复测。

![图 06：Q19 提示后的纠错原稿](images/2026-11-30/06-q19-correction.jpg)

## Q20：复指数与波动方程

independent-first-attempt（05）：设 $\tilde y=\tilde A e^{i(kx-\omega t)}$、$c^2=T/\mu$，四项偏导数的系数 $ik,-k^2,-i\omega,-\omega^2$ 正确。对非零恒定复振幅代入实系数线性波动方程，消去公共因子，得 $\omega^2=c^2k^2$。原稿末尾写 $c=\omega/k$；AI 补充这是右行正频率、正波数情形，$\omega>0$ 时一般为 $\omega=c|k|$，相速度 $\omega/k=\pm c$（$k\ne0$）。左行波未另作独立复推。

![图 05：Q20 复指数代入弦波方程的原稿](images/2026-11-30/05-q20-wave-equation.jpg)

本人独立回答：线密度固定，张力四倍则波速两倍；固定波数时角频率两倍，固定角频率时波数减半、波长两倍。恢复力与惯性的解释正确，AI 补充相邻弦元的扰动传递及同曲率条件。本人正确解释复指数求导保留函数形式、仅改变系数，因此可消去公共因子。核心推导及物理解释通过本次独立尝试；未开展数值实验。

## 后续复测

Q15 任意初相位和唯一性、Q19 复共轭干涉关系与非负性检查融入后续课程；不把提示后完成标为无提示掌握。Q20 的传播方向约定在后续周期体系中继续使用。下一节从复向量、基底、内积、算符及简单矩阵本征问题进入。
