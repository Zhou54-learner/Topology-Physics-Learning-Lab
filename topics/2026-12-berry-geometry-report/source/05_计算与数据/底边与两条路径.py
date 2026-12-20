"""第 7–12 页：用同一模型独立核对底边、两路、共轭关系及任意中心的极限。只用标准库，无文件写入。"""
from 从本征态复算小方格 import K, upper, loop, square, CORNERS, M
from math import degrees, sqrt, cos, sin, isclose, pi
from cmath import phase, exp

def analytic(x,y):
    """a=τ=1；用整个结构因子，不是谷心小 q 近似。"""
    v=sqrt(3)/2
    f=exp(1j*y)+2*exp(-.5j*y)*cos(v*x)
    fx=-2*v*exp(-.5j*y)*sin(v*x)
    fy=1j*(exp(1j*y)-exp(-.5j*y)*cos(v*x))
    return M*(fx.conjugate()*fy).imag/(2*(M*M+abs(f)**2)**1.5)

def run():
    g,us,z,zrot=square(1,.10)
    gp,up,zp,_=square(-1,.10)
    w=[b/a for a,b in us]; bterm=w[0].conjugate()*w[1]
    print('w1, w2:',*w[:2]);print('A weight:',abs(us[0][0])**2)
    print('B term, z12:',bterm,z[0]); print('B, overlap, rephased, alignment (deg):',*[degrees(phase(i)) for i in (bterm,z[0],zrot[0],z[0].conjugate())]);
    t2=-phase(z[0])-phase(z[1]);t4=phase(z[3])+phase(z[2]);assert isclose(t2-t4,g,abs_tol=1e-13)
    print('via 2, via 4, difference (deg):',*[degrees(t) for t in (t2,t4,g)]);print('gamma (rad):',g)
    for j in range(4):
        assert abs(z[j].conjugate()-zp[(j+2)%4])<1e-12
    # 两组不规则的局部相位。原始重叠从头计算，而非只检查期望的乘法因子。
    for phases in [(.3,-.71,.58,pi),(1,-.2,-1.3,.8)]:
        changed=[tuple(u*exp(1j*angle) for u in state) for state,angle in zip(us,phases)]
        assert abs(loop(changed)[0]-g)<1e-12
    # 在谷心与一般波矢处比较直接四点法与全模型局部曲率。
    h=1e-4
    for x,y in ((-K,0),(K,0),(K+.14,.07),(2,.2),(-1.8,.36),(.2,-.4)):
        states=[upper(x+s*h/2,y+t*h/2) for s,t in CORNERS]
        estimate=loop(states)[0]/h**2; target=analytic(x,y)
        print('center:',x,y,'loop:',estimate,'exact:',target);assert abs(target-estimate)<1.5e-6
        assert abs(target+analytic(-x,-y))<1e-12

if __name__=='__main__':run()
