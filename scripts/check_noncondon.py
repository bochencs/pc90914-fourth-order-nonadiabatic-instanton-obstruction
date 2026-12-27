"""Independent endpoint Gaussian and real-part identities for PC-90914."""
from itertools import product
import mpmath as mp

mp.mp.dps = 60
force = mp.mpf("1.17")
bias = mp.mpf("4.02")
h = mp.mpf("0.19")
thermal = mp.mpf("1.5")


def endpoint_gaussian(segments, frequency):
    # Kernel variables are the incoming positions in cyclic order.
    size = len(segments)
    hessian = mp.matrix(size)
    linear = mp.matrix(size, 1)
    for j, length in enumerate(segments):
        k = (j+1) % size
        sign = (-1)**j
        a = frequency * mp.coth(frequency*length)
        b = -frequency / mp.sinh(frequency*length)
        hessian[j,j] += a
        hessian[k,k] += a
        hessian[j,k] += b
        hessian[k,j] += b
        linear[j] += sign * force * (a+b) / frequency**2
        linear[k] += sign * force * (a+b) / frequency**2
    mean = mp.lu_solve(hessian,-linear)
    return 2*force*mean + bias*mp.ones(size,1), 4*force**2*h*mp.inverse(hessian)


def thermal_derivatives(segments, frequency):
    size = len(segments)
    L = thermal/2
    scale = 2*force**2/(frequency**3*mp.sinh(L*frequency))

    def q(u):
        return scale*(mp.cosh(L*frequency)-mp.cosh((L-u)*frequency))

    def action(s):
        if size == 2:
            return q(s[1])-bias*s[1]
        a,b,c,d = s
        return (q(a)+q(b)+q(c)+q(d)-q(a+b)-q(b+c)-bias*(b+d))

    differences = mp.matrix(size)
    for j in range(size):
        differences[j,j] = (-1)**j
        differences[j,(j-1)%size] = -(-1)**j
    lengths = mp.matrix(segments)
    mean = mp.matrix(size,1)
    covariance = mp.matrix(size)
    for i in range(size):
        derivative = differences[i,:].T
        mean[i] = mp.diff(lambda x: action(lengths+x*derivative),0)
        for j in range(size):
            if j == i:
                covariance[i,j] = -h*mp.diff(q,0,2)
            else:
                other = differences[j,:].T
                covariance[i,j] = -h*mp.diff(
                    lambda x,y: action(lengths+x*derivative+y*other),(0,0),(1,1))
    return mean,covariance


def compare():
    largest = mp.mpf(0)
    count = 0
    b = thermal
    for frequency in map(mp.mpf,("0.0002","0.5","2.1","7.4")):
        for z in (-b/4,b/3,b/5+mp.j*b/11):
            x = (b-z)/2
            w = z/2
            cases = [[b-z,z]]
            for r,s in ((b/17,b/19),(mp.j*b/4,mp.j*b/9)):
                cases.extend(([x+r,w+s,x-r,w-s],[b-z-r,s,r,z-s]))
            for lengths in cases:
                actual = endpoint_gaussian(lengths,frequency)
                expected = thermal_derivatives(lengths,frequency)
                for a,c in zip(actual,expected):
                    error = mp.norm(a-c)/(1+mp.norm(c))
                    assert error < mp.mpf("1e-40"),(frequency,lengths,error)
                    largest = max(largest,error)
                    count += 1
    print(count,"mean/covariance checks,",mp.nstr(largest,5),"maximum scaled error")


def check_phase():
    count = 0
    largest = mp.mpf(0)
    for omega,p,y,r,t in product([mp.mpf(".18"),mp.mpf("3.8")],
                                  [-thermal/4,thermal*5/4],
                                  [mp.mpf(".78"),mp.mpf("8.1")],
                                  [mp.mpf(".112"),mp.mpf("2.9")],
                                  [mp.mpf("-.59"),mp.mpf("4.3")]):
        j = mp.j
        z = p+j*t
        L = thermal/2
        c = mp.cosh(L*omega)
        ell = mp.cosh((L-p)*omega)
        def q(u):
            return c-mp.cosh((L-u)*omega)
        phase = q(z+j*y)+q(j*r)+q(j*y)+q(z-j*r)-q(z+j*y-j*r)-q(j*y+j*r)
        Z = mp.exp(j*y*omega)+mp.exp(-j*r*omega)-mp.exp(j*(y-r)*omega)
        defect = 1-mp.cos(y*omega)-mp.cos(r*omega)+mp.cos((r+y)*omega)
        expression = ell*abs(1-mp.exp(j*t*omega)*Z)**2/2-(ell-c)*defect
        error = abs(mp.re(phase)-q(p)-expression)/(1+abs(expression))
        assert error < mp.mpf("1e-50"),error
        largest = max(largest,error)
        count += 1
    print(count,"two-bounce real-part identities,",mp.nstr(largest,5),"maximum scaled error")


if __name__ == "__main__":
    compare()
    check_phase()
