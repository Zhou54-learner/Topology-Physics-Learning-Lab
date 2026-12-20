"""2026-12-20 归档复核。与三个原程序、三张 CSV 放在同一个文件夹；只读，不改表。
Python 3.10+ 和 NumPy。与报告同一带序、基底、方格次序，数值取 a = τ = 1。
"""
from pathlib import Path
import csv
from math import isclose, pi
from cmath import phase
import numpy as np
from 从本征态复算小方格 import K, upper, loop, square, CORNERS
from P02至03_从实空间跃迁表到Berry曲率 import honeycomb, bloch, square as diag_square

ROOT = Path(__file__).resolve().parent

def rows(name):
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))[1:]

def check(a, b, tol=2e-9):
    if not isclose(float(a), float(b), abs_tol=tol, rel_tol=1e-10):
        raise ValueError((a, b))

def valley(v):
    if v not in ('K', 'K′'):
        raise ValueError(v)
    return 1 if v=='K' else -1

def boundary(xi, h, n):
    """四边分别均匀插值，保留每边起点、排除末点。相位按逆时针负辐角。"""
    assert n%4==0
    states=[]
    for i, (x,y) in enumerate(CORNERS):
        X,Y = CORNERS[(i+1)%4]
        for j in range(n//4):
            f = j/(n//4)
            states.append(upper(xi*K+h*(x+f*(X-x))/2, h*(y+f*(Y-y))/2))
    return loop(states)[0]

def main():
    tab=rows('四角与四边.csv'); conv=rows('小方格收敛.csv'); dense=rows('P10_沿边加密与缩小方格.csv')
    assert (len(tab),len(conv),len(dense))==(48,12,30)
    model=honeycomb(); maxdiff=0.
    for row in tab:
        v,h,j=row[:3];h=float(h);j=int(j)-1
        g,us,z,rot=square(valley(v),h); a,b=us[j]; w=b/a;x,y=CORNERS[j]
        for a1,b1 in zip(row[3:10],[h*x/2,h*y/2,w.real,w.imag,a.real,b.real,b.imag]): check(a1,b1)
        assert row[10]==f'{j+1}→{(j+1)%4+1}'
        for a1,b1 in zip(row[11:],[z[j].real,z[j].imag,phase(z[j]),phase(rot[j])]): check(a1,b1)
    for v,h,g,est,exact,err in conv:
        xi=valley(v); h=float(h); center=np.array([xi*K,0.]); gamma=square(xi,h)[0]
        check(g,gamma); check(est,gamma/h**2); check(exact,-12.5*xi);check(err,abs(float(exact)-float(est)))
        g2,omega=diag_square(model,center,h,1);check(gamma,g2);check(est,omega,1e-7)
        maxdiff=max(maxdiff,abs(omega-float(est)))
    refs={}
    for mode,v,h,n,S,g,ref,ratio,avg,exact in dense:
        xi=valley(v); h=float(h); n=int(n); key=(xi,h)
        if key not in refs: refs[key]=boundary(xi,h,16384)
        q=boundary(xi,h,n);check(S,h*h); check(g,q,1e-11); check(ref,refs[key],1e-11)
        check(ratio,q/(h*h),1e-7); check(avg,refs[key]/(h*h),1e-7); check(exact,-12.5*xi)
    for t,expected in [(0.,.3),(.05,.15)]:
        m=honeycomb(t2=t);center=np.array([K,0.]); e=np.linalg.eigvalsh(bloch(m,center))[-1]
        check(e,expected);check(diag_square(m,center,.001,1)[1],-12.4999203131,1e-7)
    print('检查通过：48 行角点与边，12 行收敛，30 行沿边加密 / 收缩记录，2 组次近邻对照。')
    print('两种计算路线的曲率估计最大绝对差（以 a² 为单位）：',format(maxdiff,'.3g'))

if __name__=='__main__': main()
