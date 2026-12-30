"""Aplanado por subdivisión, sin modificar el SVG maestro."""
import math
from . import GeometryError


def bezier(points, tolerance):
    # Error de interpolación lineal <= sup ||B''|| / 8, en cada subintervalo.
    result = []
    def split(p, depth):
        n = len(p)-1
        bound = n*(n-1)/8 * max(math.hypot(c[0]-2*b[0]+a[0], c[1]-2*b[1]+a[1])
                                   for a,b,c in zip(p,p[1:],p[2:]))
        if not math.isfinite(bound):
            raise GeometryError('Curva fuera del rango numérico')
        if bound <= tolerance:
            result.append(p[-1])
            if len(result)>16384: raise GeometryError('Límite de segmentos de curva')
            return
        if depth>=20: raise GeometryError('No se alcanza tolerancia de curva')
        left=[p[0]]; right=[p[-1]]
        while len(p)>1:
            p=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(p,p[1:])]
            left.append(p[0]); right.append(p[-1])
        split(left,depth+1); split(right[::-1],depth+1)
    split(points,0)
    return result


def arc(start, end, rx, ry, rotation, large, sweep, tolerance):
    if rx<0 or ry<0: raise GeometryError('Radio negativo')
    if start==end: return []
    if rx==0 or ry==0: return [end]
    phi=math.radians(rotation % 360); c,s=math.cos(phi),math.sin(phi)
    dx,dy=(start[0]-end[0])/2,(start[1]-end[1])/2
    xp,yp=c*dx+s*dy,-s*dx+c*dy
    u,v=xp/rx,yp/ry
    norm=math.hypot(u,v)
    if not math.isfinite(norm) or norm==0: raise GeometryError('Arco fuera del rango numérico')
    if norm>1:
        rx*=norm; ry*=norm; u/=norm; v/=norm; norm=1.
    k=math.sqrt(max(0.,1-norm*norm))/norm
    if large==sweep: k=-k
    cxp,cyp=k*rx*v,-k*ry*u
    cx=c*cxp-s*cyp+(start[0]+end[0])/2
    cy=s*cxp+c*cyp+(start[1]+end[1])/2
    ux,uy=u-cxp/rx,v-cyp/ry
    vx,vy=-u-cxp/rx,-v-cyp/ry
    theta=math.atan2(uy,ux)
    delta=math.atan2(ux*vy-uy*vx,ux*vx+uy*vy)
    if sweep and delta<0: delta+=math.tau
    if not sweep and delta>0: delta-=math.tau
    # ||p''(theta)|| <= max(rx,ry); interpolación lineal por ángulo.
    n=max(2,math.ceil(abs(delta)*math.sqrt(max(rx,ry)/(8*tolerance))))
    if n>16384: raise GeometryError('Límite de segmentos de arco')
    result=[]
    for i in range(1,n):
        t=theta+delta*i/n; x,y=rx*math.cos(t),ry*math.sin(t)
        result.append((cx+c*x-s*y,cy+s*x+c*y))
    return result+[end]
