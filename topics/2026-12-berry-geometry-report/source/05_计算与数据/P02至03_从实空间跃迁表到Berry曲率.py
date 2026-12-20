"""从实空间跃迁表构造 H(k)，对一条孤立带计算局部 Berry 曲率。依赖 NumPy。

约定：晶格基矢按行排成 lattice，轨道的实际胞内坐标按行放在 rho，
k 用笛卡尔坐标（含 2π，单位为长度的倒数）。t = <0,α|H|R,β>。
每个跃迁只列一个方向；程序自动加厄米共轭。仅用于正交、位置算符取格点坐标的紧束缚模型。
"""
import numpy as np


def bloch(model, k):
    """对原胞编号作傅里叶变换。空间维度、轨道数、近邻范围均由输入决定。"""
    lattice, rho, onsite, bonds = model
    H = np.diag(np.asarray(onsite, dtype=complex))
    for alpha, beta, n, t in bonds:
        R = np.asarray(n) @ lattice
        d = R + rho[beta] - rho[alpha]  # 行轨道指向列轨道的实际位移
        if alpha == beta and not np.any(n):
            raise ValueError('同一轨道的在位能请放到 onsite，不能再补厄米共轭')
        z = t * np.exp(1j * np.dot(k, d))
        H[alpha, beta] += z
        H[beta, alpha] += z.conjugate()
    if not np.allclose(H, H.conj().T):
        raise ValueError('哈密顿量非厄米，请检查输入')
    return H


def square(model, center, ell, band):
    """二维小方格：按能量从低到高，从 0 编号。不使用解析振幅比或手动选相。
    假设整块区域内目标带孤立，回路足够小，k 连续取值，不折回第一布里渊区。
    """
    if ell <= 0:
        raise ValueError('边长应为正数')
    states = []
    for x, y in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
        k = np.asarray(center) + (ell / 2) * np.array([x, y])
        E, U = np.linalg.eigh(bloch(model, k))
        gaps = np.abs(np.delete(E, band) - E[band])
        if np.any(gaps < 1e-10 * max(1.0, np.max(np.abs(E)))):
            raise ValueError('角点处目标带未分离，单带公式不适用')
        states.append(U[:, band])
    product = 1.0 + 0j
    for u, v in zip(states, states[1:] + states[:1]):
        z = np.vdot(u, v)  # 左侧取共轭
        if abs(z) < 1e-10:
            raise ValueError('相邻态重叠接近零，需加密并检查带隙')
        product *= z / abs(z)
    phase = -np.angle(product)  # 与报告 A = i<u|∇_k u> 的符号一致
    return phase, phase / ell**2


def honeycomb(a=1., tau=1., M=.3, t2=0.):
    """模型输入：直立键在胞内。可选再加 A、B 等强的实次近邻矩阵元 t2。"""
    lattice = a * np.array([[-np.sqrt(3)/2, 1.5], [np.sqrt(3)/2, 1.5]])
    rho = a * np.array([[0., 0.], [0., 1.]])
    onsite = [M, -M]
    bonds = [(0, 1, (0, 0), -tau), (0, 1, (-1, 0), -tau),
             (0, 1, (0, -1), -tau)]
    if t2:
        for alpha in (0, 1):
            for n in [(1, 0), (0, 1), (1, -1)]:
                bonds.append((alpha, alpha, n, t2))
    return lattice, rho, onsite, bonds


if __name__ == '__main__':
    model = honeycomb()  # a=τ=1，M=0.3；第二条带是导带
    K = np.array([4*np.pi/(3*np.sqrt(3)), 0.])
    print('ell*a       phase(K)       Omega(K)/a^2      Omega(K-prime)/a^2')
    for ell in [.1, .05, .025, .001]:
        phase, omega = square(model, K, ell, band=1)
        _, other = square(model, -K, ell, band=1)
        print(f'{ell:.3f}   {phase:14.9f}   {omega:16.8f}   {other:18.8f}')
    # 演示换耦合：同强度实次近邻只给两条带加相同的能量修正。
    for t2 in [0., .05]:
        changed = honeycomb(t2=t2)
        E = np.linalg.eigvalsh(bloch(changed, K))
        _, omega = square(changed, K, .001, band=1)
        print(f't2={t2:.2f}, E(K)={E}, Omega(K)~{omega:.8f}')
