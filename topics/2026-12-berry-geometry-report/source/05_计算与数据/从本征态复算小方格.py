"""第 5 至 12 页核对：只用 Python 标准库。单位为 a=τ=1，M=0.3τ，导带。

从解析本征矢计算有向四边乘积；若有原始数据则比对，原件只读。
在脚本所在目录写出「四角与四边.csv」「小方格收敛.csv」。
"""
from pathlib import Path
import cmath, csv, math

HERE = Path(__file__).resolve().parent
TAU, M = 1.0, 0.30
s3 = math.sqrt(3.0)
D = ((0.,1.), (s3/2,-.5), (-s3/2,-.5))
K = 4*math.pi/(3*s3)
SIDES = (0.2,0.1,0.05,0.025,0.0125,0.001)
CORNERS = ((-1,-1),(1,-1),(1,1),(-1,1))


def upper(kx,ky):
    f = sum(cmath.exp(1j*(kx*dx+ky*dy)) for dx,dy in D)
    E = math.sqrt(M*M+TAU*TAU*abs(f)**2)
    w = -TAU*f.conjugate()/(E+M)  # 第 4、5 页：用 H 的第二行，A 分量取正实
    A = 1/math.sqrt(1+abs(w)**2)
    B = w*A
    assert abs(M*A-TAU*f*B-E*A) < 1e-12
    assert abs(-TAU*f.conjugate()*A-M*B-E*B) < 1e-12
    return (A,B)


def loop(states):
    pairs = zip(states, states[1:]+states[:1])
    overlaps = [a.conjugate()*c+b.conjugate()*d for (a,b),(c,d) in pairs]
    assert all(abs(z)>1e-12 for z in overlaps)
    return -cmath.phase(math.prod(overlaps)), overlaps


def square(xi,h):
    states = [upper(xi*K+x*h/2,y*h/2) for x,y in CORNERS]
    gamma, z = loop(states)
    # 第 7、9 页：第 2 角整体乘 i，两条相邻边的相位一增一减。
    rotated = states.copy()
    rotated[1] = tuple(1j*c for c in states[1])
    gamma2,z2 = loop(rotated)
    assert abs(gamma-gamma2)<1e-13
    assert max(abs(v-r*u) for u,v,r in zip(z,z2,(1j,-1j,1,1))) < 1e-13
    assert abs(loop(states[::-1])[0]+gamma) < 1e-13
    return gamma,states,z,z2


def run():
    archive = list((HERE/'原始素材').rglob('小回路复算.csv'))
    ref={}
    if archive:
        with archive[0].open(encoding='utf-8-sig',newline='') as f:
            for row in csv.reader(f):
                if row[0] in ('K','K prime'):
                    ref[(1 if row[0]=='K' else -1,float(row[1]))]=float(row[2])
        assert len(ref)==2*len(SIDES)
    with (HERE/'小方格收敛.csv').open('w',encoding='utf-8-sig',newline='') as f1, (HERE/'四角与四边.csv').open('w',encoding='utf-8-sig',newline='') as f2:
        curve=csv.writer(f1); data=csv.writer(f2)
        curve.writerow(['谷','边长 ℓa','闭路相位 γ₄ (rad)','γ₄/(ℓa)²','谷心解析值 Ω/a²','绝对误差'])
        data.writerow(['谷','边长 ℓa','角点 i','q_x a','q_y a','Re w','Im w','A 振幅','Re B','Im B','边 ij','Re z','Im z','arg z (rad)','u₂ 乘 i 后 arg z (rad)'])
        for h in SIDES:
            phases=[]
            for xi, name in ((1,'K'),(-1,'K′')):
                g,us,z,z2=square(xi,h); phases.append(g)
                if ref: assert abs(g-ref[(xi,h)])<1e-13
                exact=-2*xi*(3*TAU/(4*M))**2
                curve.writerow([name,h,g,g/h**2,exact,abs(g/h**2-exact)])
                for i,((x,y),(a,b),v,v2) in enumerate(zip(CORNERS,us,z,z2)):
                    w=b/a
                    data.writerow([name,h,i+1,x*h/2,y*h/2,w.real,w.imag,a,b.real,b.imag,f'{i+1}→{(i+1)%4+1}',v.real,v.imag,cmath.phase(v),cmath.phase(v2)])
                if h==.1:
                    print(name.encode('ascii','replace'), 'gamma=',g,'w1=',us[0][1]/us[0][0], 'z12=', z[0], 'edge phases=',[round(cmath.phase(v),9) for v in z])
                if h==min(SIDES): assert abs(g/h**2-exact)<1e-4
            assert abs(sum(phases))<1e-13
            print('h, Omega_K, Omega_Kprime:',h,*(round(g/h**2,9) for g in phases))
    print('Archive loops checked:',len(ref))

if __name__ == '__main__':
    run()