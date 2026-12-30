"""Expansión local de polilíneas; miter SVG cae a bevel, no a miter recortado."""
import math
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
from . import GeometryError


def expand(points, closed, width, cap, join, limit, tolerance):
    r=width/2
    p=[]
    for v in points:
        if not p or v!=p[-1]: p.append(v)
    if closed and p and p[-1]==p[0]: p.pop()
    if len(p)<2 or (not closed and p[0]==p[-1]):
        raise GeometryError('Trazo de longitud cero o extremos abiertos coincidentes no soportado')
    line=LineString(p+p[:1] if closed else p)
    # Error de interpolación circular <= r * (pi/(2*n))**2 / 8.
    n=max(1,math.ceil(math.pi/2*math.sqrt(r/(8*tolerance))))
    if n>16384 or (cap=='round' or join=='round') and n*len(p)>2_000_000: raise GeometryError('Límite de segmentos de stroke')
    cap_style={'butt':'flat','round':'round','square':'square'}[cap]
    if join!='miter':
        return line.buffer(r,cap_style=cap_style,join_style=join,quad_segs=n)
    # GEOS recorta un miter que supera el límite; SVG lo sustituye por bevel.
    # Usar buffer continuo para evitar microhuecos entre rectángulos de segmentos.
    directions=[]
    for a,b in zip(p,p[1:]+(p[:1] if closed else [])):
        dx,dy=b[0]-a[0],b[1]-a[1]; length=math.hypot(dx,dy)
        if not math.isfinite(length) or length==0: raise GeometryError('Segmento de stroke inválido')
        directions.append((dx/length,dy/length))
    def cross(a,b): return a[0]*b[1]-a[1]*b[0]
    tips=[]; rejected=False
    for i in range(0 if closed else 1,len(p) if closed else len(p)-1):
        v=p[i]; u,w=directions[i-1],directions[i%len(directions)]
        turn=cross(u,w); dot=u[0]*w[0]+u[1]*w[1]
        if abs(turn)<1e-14:
            if dot<0: raise GeometryError('Inversión de dirección de stroke no soportada')
            continue
        side=-1 if turn>0 else 1
        a=(v[0]-side*r*u[1],v[1]+side*r*u[0]); b=(v[0]-side*r*w[1],v[1]+side*r*w[0])
        t=cross((b[0]-a[0],b[1]-a[1]),w)/turn
        m=(a[0]+t*u[0],a[1]+t*u[1])
        if math.dist(v,m)<=limit*r: tips.append(Polygon([v,a,m,b]))
        else: rejected=True
    if not rejected:
        return line.buffer(r,cap_style=cap_style,join_style='mitre',mitre_limit=limit,quad_segs=n)
    base=line.buffer(r,cap_style=cap_style,join_style='bevel',quad_segs=n)
    return unary_union([base,*tips])
