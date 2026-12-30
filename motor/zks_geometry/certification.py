"""Independent, exact rational boundary reference for a restricted SVG subset.

No GEOS predicate, binary float or numerical trigonometry enters this proof.
Failure to construct a certificate means unsupported/inconclusive, not invalid SVG.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import re
from math import isqrt
from . import _NUMBER
from .intervals import Interval, sin_cos_degrees

NS = '{http://www.w3.org/2000/svg}'
TOL = F(1, 4000)
MAX_LEAVES = 2048


class Uncertifiable(ValueError):
    pass


def number(s):
    # Bound rational arithmetic cost, even for tiny decimal exponents.
    if not re.fullmatch(_NUMBER, s) or len(s) > 48:
        raise Uncertifiable()
    if 'e' in s.lower() and abs(int(s.lower().split('e')[1])) > 24:
        raise Uncertifiable()
    return F(s)


@dataclass(frozen=True)
class SegmentCertificate:
    control_mm: tuple[tuple[F, F], ...]
    error_mm: F

    @property
    def start_mm(self): return self.control_mm[0]

    @property
    def end_mm(self): return self.control_mm[-1]

    @property
    def bounds_mm(self):
        x, y = zip(*self.control_mm)
        return min(x), min(y), max(x), max(y)


@dataclass(frozen=True)
class BoundaryCertificate:
    rings: tuple[tuple[SegmentCertificate, ...], ...]
    fill_rule: str
    topology_status: str = 'unverified'
    # Global L1 displacement of ideal master versus nominal rational map.
    transform_bound_mm: F = F(0)

    @property
    def segments(self): return tuple(s for ring in self.rings for s in ring)

    @property
    def bound_mm(self):
        """Flattening of the nominal rational boundary, excluding transformation."""
        return max(s.error_mm for s in self.segments)


@dataclass(frozen=True)
class EllipseCertificate:
    """Exact support function of a full filled ellipse, not a chord bound."""
    center_mm: tuple[F,F]
    axes_mm: tuple[tuple[F,F],tuple[F,F]]


@dataclass(frozen=True)
class ArcCapCertificate:
    """Independent enclosure of one elliptical arc closed by its chord.

    No claim of correspondence to the polygon of analysis.
    """
    center_mm: tuple[Interval,Interval]
    axes_mm: tuple[tuple[Interval,Interval],tuple[Interval,Interval]]
    start_mm: tuple[Interval,Interval]
    end_mm: tuple[Interval,Interval]
    side: int


@dataclass(frozen=True)
class ArcPairCertificate:
    caps: tuple[ArcCapCertificate, ArcCapCertificate]


@dataclass(frozen=True)
class ArcRingCertificate:
    """One complete ellipse proved in source coordinates before affine mapping."""
    ellipse: ArcCapCertificate


@dataclass(frozen=True)
class _Q3:
    """Exact a+b sqrt(3), restricted to one quadratic field."""
    a: F
    b: F = F(0)

    def __post_init__(self):
        for v in (self.a, self.b):
            if max(F(v).numerator.bit_length(), F(v).denominator.bit_length()) > 4096:
                raise Uncertifiable()

    @staticmethod
    def of(x): return x if isinstance(x, _Q3) else _Q3(F(x))

    def __add__(self, other):
        other=self.of(other)
        return _Q3(self.a+other.a,self.b+other.b)
    __radd__=__add__

    def __neg__(self): return _Q3(-self.a,-self.b)
    def __sub__(self, other): return self+-self.of(other)
    def __rsub__(self, other): return self.of(other)+-self

    def __mul__(self, other):
        other=self.of(other)
        return _Q3(self.a*other.a+3*self.b*other.b,self.a*other.b+self.b*other.a)
    __rmul__=__mul__

    def __truediv__(self, other):
        return _Q3(self.a/F(other),self.b/F(other))

    def interval(self): return Interval.of(self.a)+Interval.of(self.b)*Interval.of(3).sqrt()


def _arc_ring_quadratic(child, physical):
    # A common exact shape in Q(sqrt(3)); three noncollinear rational
    # vertices determine the center by subtracting the conic equations.
    sep=r'(?:\s*,\s*|\s+)'; num=rf'({_NUMBER})'
    arc=re.compile(rf'\s*([Aa])\s*{num}{sep}{num}{sep}{num}{sep}([01]){sep}([01]){sep}{num}{sep}{num}')
    d=child.attrib['d']; m=re.match(rf'\s*[Mm]\s*{num}{sep}{num}',d)
    if not m: raise Uncertifiable()
    start=origin=tuple(map(number,m.groups())); pos=m.end()
    vertices=[]; flags=[]; key=None; direction=None; first=None
    while (m:=arc.match(d,pos)):
        if len(vertices)>=64: raise Uncertifiable()
        args=m.groups(); rx,ry,phi,large,sweep,X,Y=map(number,args[1:])
        if rx<=0 or ry<=0 or phi%30 or phi%90==0: raise Uncertifiable()
        if direction is not None and direction!=sweep: raise Uncertifiable()
        direction=sweep
        # cos(2phi) = +/- 1/2; sin(2phi) = +/- sqrt(3)/2.
        angle=phi%180
        cos2=F(1,2) if angle in (30,150) else F(-1,2)
        sin2=F(1,2) if angle in (30,60) else F(-1,2)
        total=(rx*rx+ry*ry)/2; diff=(rx*rx-ry*ry)/2
        current=(total+diff*cos2,_Q3(F(0),diff*sin2),total-diff*cos2)
        if key is not None and current!=key: raise Uncertifiable()
        key=current
        if first is None: first=(origin,args)
        vertices.append(origin); flags.append(large)
        origin=(X+origin[0],Y+origin[1]) if args[0]=='a' else (X,Y)
        pos=m.end()
    if not re.fullmatch(r'\s*[Zz]\s*',d[pos:]) or origin!=start or len(vertices)<3 or len(set(vertices))!=len(vertices): raise Uncertifiable()
    a,b,c=key; det=a*c-3*b.b*b.b
    if det<=0: raise Uncertifiable()
    def form(p):
        x,y=p
        return c*x*x-2*b*x*y+a*y*y
    p0,p1,p2=vertices[:3]; x1,y1=_sub(p1,p0); x2,y2=_sub(p2,p0)
    D=x1*y2-x2*y1
    if not D: raise Uncertifiable()
    h1=(form(p1)-form(p0))/2; h2=(form(p2)-form(p0))/2
    hx=(h1*y2-h2*y1)/D; hy=(h2*x1-h1*x2)/D
    center=((a*hx+b*hy)/det,(b*hx+c*hy)/det)
    if any(form(_sub(p,center))!=_Q3(det) for p in vertices): raise Uncertifiable()
    # Strict convex cyclic order; the center side determines whether the
    # gap is minor or major. Endpoints on the original ellipse imply no
    # radius correction. Diameters remain unsupported in this branch.
    sign=1 if direction else -1
    ci=tuple(v.interval() for v in center)
    for i,p in enumerate(vertices):
        q=vertices[(i+1)%len(vertices)]; dx,dy=_sub(q,p)
        for v in vertices:
            if v not in (p,q):
                x,y=_sub(v,p)
                if sign*(dx*y-dy*x)<=0: raise Uncertifiable()
        x,y=_sub(ci,p); side=sign*(dx*y-dy*x)
        if flags[i]:
            if side.hi>=0: raise Uncertifiable()
        elif side.lo<=0: raise Uncertifiable()
    # Independent interval enclosure of the first arc's axes and center.
    cap=_arc_from_args(*first,physical)
    return ArcRingCertificate(cap)


def _arc_ring(child, physical):
    try: return _arc_ring_rational(child,physical)
    except Uncertifiable: return _arc_ring_quadratic(child,physical)


def _arc_ring_rational(child, physical):
    sep=r'(?:\s*,\s*|\s+)'
    num=rf'({_NUMBER})'
    arc=re.compile(rf'\s*([Aa])\s*{num}{sep}{num}{sep}{num}{sep}([01]){sep}([01]){sep}{num}{sep}{num}')
    d=child.attrib['d']
    m=re.match(rf'\s*[Mm]\s*{num}{sep}{num}',d)
    if not m: raise Uncertifiable()
    start=origin=tuple(map(number,m.groups())); pos=m.end()
    caps=[]; vertices=[]; sweep=None
    def exact_key(cap, origin, args):
        u,v=cap.axes_mm
        values=(*cap.center_mm,*u,*v)
        if all(t.lo==t.hi for t in values):
            return tuple(t.lo for t in cap.center_mm), tuple(u[i].lo*u[j].lo+v[i].lo*v[j].lo for i,j in ((0,0),(0,1),(1,1)))
        # At odd multiples of 45 degrees the squared sine/cosine are
        # exactly 1/2, even though the axes themselves are irrational.
        rx,ry,phi,large,sweep,X,Y=map(number,args[1:])
        if phi%90!=45: raise Uncertifiable()
        if args[0]=='a': X,Y=X+origin[0],Y+origin[1]
        a=c=(rx*rx+ry*ry)/2
        b=(rx*rx-ry*ry)/2*(1 if phi%180==45 else -1)
        dx,dy=(X-origin[0])/2,(Y-origin[1])/2
        lam=(c*dx*dx-2*b*dx*dy+a*dy*dy)/(a*c-b*b)
        if not 0<lam<1: raise Uncertifiable()
        nx,ny=-dy,dx
        qx,qy=a*nx+b*ny,b*nx+c*ny
        rad=(1-lam)/(nx*qx+ny*qy)
        rn,rd=isqrt(rad.numerator),isqrt(rad.denominator)
        if rn*rn!=rad.numerator or rd*rd!=rad.denominator: raise Uncertifiable()
        k=F(rn,rd)*(1 if sweep else -1)
        center=((X+origin[0])/2+k*qx,(Y+origin[1])/2+k*qy)
        return center,(a,b,c)
    key=None
    while (m:=arc.match(d,pos)):
        if len(caps)>=64: raise Uncertifiable()
        args=m.groups()
        if args[4]!='0' or (sweep is not None and sweep!=args[5]): raise Uncertifiable()
        sweep=args[5]
        cap=_arc_from_args(origin,args,lambda x,y:(x,y))
        current=exact_key(cap,origin,args)
        if key is not None and current!=key: raise Uncertifiable()
        key=current
        vertices.append(origin); caps.append(cap)
        p=tuple(map(number,args[6:8]))
        origin=tuple(x+y for x,y in zip(origin,p)) if args[0]=='a' else p
        pos=m.end()
    if not re.fullmatch(r'\s*[Zz]\s*',d[pos:]) or origin!=start or len(caps)<3 or len(set(vertices))!=len(vertices): raise Uncertifiable()
    # Every directed chord must strictly support the vertex polygon, with
    # the center on its interior side. This proves cyclic order, one turn,
    # and that each selected minor arc follows that order.
    center=key[0]
    sign=1 if sweep=='1' else -1
    for i,a in enumerate(vertices):
        b=vertices[(i+1)%len(vertices)]; dx,dy=_sub(b,a)
        for p in [center]+[p for p in vertices if p not in (a,b)]:
            x,y=_sub(p,a)
            if sign*(dx*y-dy*x)<=0: raise Uncertifiable()
    c=tuple(map(Interval.of,physical(*center)))
    axes=tuple(_sub(tuple(map(Interval.of,physical(*(x+v for x,v in zip(center,axis))))),c) for axis in caps[0].axes_mm)
    u,v=axes; det=u[0]*v[1]-u[1]*v[0]
    if det.lo<=0<=det.hi: raise Uncertifiable()
    return ArcRingCertificate(ArcCapCertificate(c,axes,c,c,1))


def _arc_pair(child, physical):
    # Explicit two-arc closed ring. Equal sweep flags imply opposite
    # physical halfplanes because the second chord reverses direction.
    sep=r'(?:\s*,\s*|\s+)'
    num=rf'({_NUMBER})'
    arc=rf'([Aa])\s*{num}{sep}{num}{sep}{num}{sep}([01]){sep}([01]){sep}{num}{sep}{num}'
    m=re.fullmatch(rf'\s*[Mm]\s*{num}{sep}{num}\s*{arc}\s*{arc}\s*[Zz]\s*',child.attrib['d'])
    if not m: raise Uncertifiable()
    g=m.groups(); start=tuple(map(number,g[:2])); a,b=g[2:10],g[10:18]
    def endpoint(origin, args):
        p=tuple(map(number,args[6:8]))
        return tuple(x+y for x,y in zip(origin,p)) if args[0]=='a' else p
    mid=endpoint(start,a)
    if endpoint(mid,b)!=start or a[5]!=b[5]: raise Uncertifiable()
    # Preserve original decimal tokens for the first origin; use exact
    # rational coordinates directly for the second, without decimal conversion.
    caps=tuple(_arc_from_args(origin,args,physical) for origin,args in ((start,a),(mid,b)))
    if caps[0].side!=caps[1].side: raise Uncertifiable()
    return ArcPairCertificate(caps)


def _arc_cap(child, physical):
    # One explicit M/m, A/a, Z/z. Deliberately require separators.
    sep=r'(?:\s*,\s*|\s+)'
    num=rf'({_NUMBER})'
    pattern=rf'\s*[Mm]\s*{num}{sep}{num}\s*([Aa])\s*{num}{sep}{num}{sep}{num}{sep}([01]){sep}([01]){sep}{num}{sep}{num}\s*[Zz]\s*'
    m=re.fullmatch(pattern,child.attrib['d'])
    if not m: raise Uncertifiable()
    return _arc_from_args(tuple(map(number,m.groups()[:2])),m.groups()[2:],physical)

def _arc_from_args(origin,args,physical):
    x,y=origin
    rx,ry,phi,large,sweep,X,Y=map(number,args[1:])
    if args[0]=='a': X,Y=X+x,Y+y
    if rx<=0 or ry<=0 or (x,y)==(X,Y): raise Uncertifiable()
    # A circle is invariant under its internal axis rotation.
    if rx==ry: phi=F(0)
    sine,cosine=sin_cos_degrees(phi)
    dx,dy=(x-X)/2,(y-Y)/2
    xp,yp=cosine*dx+sine*dy,-sine*dx+cosine*dy
    lam=(xp/rx).square()+(yp/ry).square()
    if lam.lo<=0: raise Uncertifiable()
    # Unified enclosure of both radius-correction branches, including
    # uncertainty at lambda=1. Center shift uses the ORIGINAL radii.
    factor=Interval(max(1,lam.lo),max(1,lam.hi)).sqrt()
    k2=Interval.of(1)/lam-1
    k=Interval(max(0,k2.lo),max(0,k2.hi)).sqrt()
    if large==sweep: k=-k
    cxp,cyp=k*rx*yp/ry,-k*ry*xp/rx
    cx,cy=cosine*cxp-sine*cyp+(x+X)/2,sine*cxp+cosine*cyp+(y+Y)/2
    rx,ry=rx*factor,ry*factor
    center=tuple(map(Interval.of,physical(cx,cy)))
    u=_sub(tuple(map(Interval.of,physical(cx+rx*cosine,cy+rx*sine))),center)
    v=_sub(tuple(map(Interval.of,physical(cx-ry*sine,cy+ry*cosine))),center)
    det=u[0]*v[1]-u[1]*v[0]
    if det.lo<=0<=det.hi: raise Uncertifiable()
    side=(1 if det.lo>0 else -1)*(1 if not sweep else -1)
    return ArcCapCertificate(center,(u,v),tuple(map(Interval.of,physical(x,y))),
                             tuple(map(Interval.of,physical(X,Y))),side)


def _arc_containment(cert, planes):
    # Linear minimum on an ellipse cap occurs at an endpoint of the chord
    # or at the unconstrained ellipse minimum, if the latter is in the cap.
    if planes is None: return 'uncertain'
    unresolved=False
    for a,n in planes:
        try:
            endpoints=[_dot(_sub(p,a),n) for p in (cert.start_mm,cert.end_mm)]
            if any(p.hi<0 for p in endpoints): return 'outside'
            u,v=cert.axes_mm
            h,k=_dot(u,n),_dot(v,n)
            norm=(h.square()+k.square()).sqrt()
            margin=_dot(_sub(cert.center_mm,a),n)-norm
            if margin.lo>=0: continue
            p=tuple(c-(U*h+V*k)/norm for c,U,V in zip(cert.center_mm,u,v))
            dx,dy=_sub(cert.end_mm,cert.start_mm)
            px,py=_sub(p,cert.start_mm)
            membership=cert.side*(dx*py-dy*px)
            if membership.lo>=0 and margin.hi<0: return 'outside'
            if membership.hi<0 and all(q.lo>=0 for q in endpoints): continue
        except ValueError:
            pass
        unresolved=True
    return 'uncertain' if unresolved else 'valid'


def _flatten(controls, result, depth=0, *, euclidean=False):
    n = len(controls)-1
    bound = F(0) if n == 1 else F(n*(n-1), 8)*max(
        sum(abs(c[i]-2*b[i]+a[i]) for i in range(2))
        for a,b,c in zip(controls, controls[1:], controls[2:]))
    if euclidean and n>1:
        # Compare the squared Euclidean bound exactly, and round its root
        # UP to a rational grid (never use a float in the proof).
        sq=F(n*(n-1),8)**2*max(
            sum((c[i]-2*b[i]+a[i])**2 for i in range(2))
            for a,b,c in zip(controls,controls[1:],controls[2:]))
        if sq<=TOL**2:
            scale=10**15
            scaled=sq*scale**2
            k=isqrt(scaled.numerator//scaled.denominator)
            if k*k<scaled: k+=1
            bound=min(TOL,F(k,scale))
        else:
            bound=TOL+1  # exact inequality proves subdivision is needed
    if bound <= TOL:
        if len(result) >= MAX_LEAVES: raise Uncertifiable()
        result.append(SegmentCertificate(tuple(controls), bound))
        return
    if depth >= 20: raise Uncertifiable()
    left, right = [controls[0]], [controls[-1]]
    while len(controls)>1:
        controls = [tuple((x+y)/2 for x,y in zip(a,b)) for a,b in zip(controls,controls[1:])]
        left.append(controls[0]); right.append(controls[-1])
    _flatten(left, result, depth+1, euclidean=euclidean)
    _flatten(right[::-1], result, depth+1, euclidean=euclidean)


def _path(d, physical, *, euclidean=False):
    # Interpret in exact LOCAL coordinates, then apply the affine map to
    # controls. Reflection and relative accumulation precede transformation.
    token = re.compile(rf'[MmLlHhVvQqTtCcSsZz]|{_NUMBER}')
    tokens=[]; end=0
    for m in token.finditer(d):
        gap=d[end:m.start()]
        if not re.fullmatch(r'\s*(?:,\s*)?',gap): raise Uncertifiable()
        if ',' in gap and (not tokens or tokens[-1].isalpha() or m.group().isalpha()): raise Uncertifiable()
        if tokens and not tokens[-1].isalpha() and not m.group().isalpha() and not gap and m.group()[0] not in '+-':
            raise Uncertifiable()
        tokens.append(m.group()); end=m.end()
    if d[end:].strip(): raise Uncertifiable()
    i=0; start=None; current=(F(0),F(0)); result=[]; rings=[]; leaves=0
    cmd=None; previous=None; control=None
    while i<len(tokens):
        if tokens[i].isalpha():
            cmd=tokens[i]; i+=1
            if cmd.upper()=='Z':
                if start is None or not result: raise Uncertifiable()
                if current!=start: _flatten([physical(*current),physical(*start)],result,euclidean=euclidean)
                leaves+=len(result)
                if leaves>MAX_LEAVES or len(rings)>=64: raise Uncertifiable()
                rings.append(tuple(result)); result=[]; current=start; start=None
                cmd=previous=control=None; continue
        if cmd is None: raise Uncertifiable()
        op=cmd.upper(); rel=cmd.islower()
        n={'M':2,'L':2,'H':1,'V':1,'Q':4,'T':2,'C':6,'S':4}[op]
        args=tokens[i:i+n]; i+=n
        if len(args)!=n: raise Uncertifiable()
        vals=[number(a) for a in args]
        x,y=current
        def point(a,b): return (x+a,y+b) if rel else (a,b)
        if op=='M':
            if start is not None: raise Uncertifiable()
            start=current=point(*vals); cmd='l' if rel else 'L'; previous='M'; continue
        if start is None: raise Uncertifiable()
        if op=='H': points=[(x+vals[0] if rel else vals[0],y)]
        elif op=='V': points=[(x,y+vals[0] if rel else vals[0])]
        else: points=[point(*vals[j:j+2]) for j in range(0,n,2)]
        if op in ('S','T'):
            compatible=('C','S') if op=='S' else ('Q','T')
            reflected=(2*x-control[0],2*y-control[1]) if previous in compatible else current
            points.insert(0,reflected)
        _flatten([physical(*p) for p in [current,*points]],result,euclidean=euclidean)
        current=points[-1]; previous=op
        control=points[-2] if op in ('C','S','Q','T') else None
    if start is not None or not rings: raise Uncertifiable()
    return tuple(rings)


def requires_rotation_certificate(value):
    """Inspect exact lexical degrees, not a rounded float quadrant test."""
    for match in re.finditer(r'rotate\s*\(\s*('+_NUMBER+r')', value or ''):
        try:
            if number(match.group(1)) % 90: return True
        except ValueError:
            return True
    return False


def _transformed(value, parent, *, allow_interval=False):
    if not value: return parent
    # Exact decimal affine maps; nonquadrantal rotations use outward intervals
    # only in the opt-in reference route.
    ops=[]; end=0
    for m in re.finditer(r'(matrix|translate|scale|rotate)\s*\(([^()]*)\)',value):
        if value[end:m.start()].strip(): raise Uncertifiable()
        end=m.end(); kind=m.group(1); args=[number(v) for v in m.group(2).split()]
        if kind=='matrix' and len(args)==6: op=args
        elif kind=='translate' and len(args) in (1,2): op=(1,0,0,1,args[0],args[1] if len(args)==2 else 0)
        elif kind=='scale' and len(args) in (1,2): op=(args[0],0,0,args[-1],0,0)
        elif kind=='rotate' and len(args) in (1,3):
            if args[0]%90==0:
                c,s=((1,0),(0,1),(-1,0),(0,-1))[int(args[0]/90)%4]
            elif allow_interval:
                s,c=sin_cos_degrees(args[0])
            else: raise Uncertifiable()
            x,y=args[1:] if len(args)==3 else (0,0)
            op=(c,s,-s,c,x-c*x+s*y,y-s*x-c*y)
        else: raise Uncertifiable()
        ops.append(op)
    if value[end:].strip() or not ops or len(ops)>16: raise Uncertifiable()
    def apply(x,y):
        for a,b,c,d,e,f in reversed(ops):
            x,y=a*x+c*y+e,b*x+d*y+f
        return parent(x,y)
    return apply


def _interval_reference(physical):
    # Recover an enclosure of the complete affine map from its images of
    # the origin and basis. Dependency loss widens, never narrows it.
    origin=tuple(map(Interval.of,physical(F(0),F(0))))
    u=tuple(Interval.of(p)-o for p,o in zip(physical(F(1),F(0)),origin))
    v=tuple(Interval.of(p)-o for p,o in zip(physical(F(0),F(1)),origin))
    det=u[0]*v[1]-u[1]*v[0]
    if det.lo<=0<=det.hi: raise Uncertifiable()
    # Every matrix on the straight motion from midpoint to ideal lies
    # in the same entrywise box, so no affine map in that motion is singular.
    errors=[F(0)]
    def nominal(x,y):
        values=tuple(a*x+b*y+c for a,b,c in zip(u,v,origin))
        pts=tuple(a.mid*x+b.mid*y+c.mid for a,b,c in zip(u,v,origin))
        error=sum(max(abs(i.lo-p),abs(i.hi-p)) for i,p in zip(values,pts))
        errors[0]=max(errors[0],error)
        return pts
    return nominal,errors


def certify(root, *, euclidean=False):
    try:
        w=number(root.attrib['width'].removesuffix('mm'))
        h=number(root.attrib['height'].removesuffix('mm'))
        if not all(root.attrib[k].endswith('mm') for k in ('width','height')): raise Uncertifiable()
        vx,vy,vw,vh=map(number,root.attrib['viewBox'].split())
        sx,sy=w/vw,h/vh
        if root.get('preserveAspectRatio','xMidYMid meet')!='none' and sx!=sy: raise Uncertifiable()
        if len(root)!=1: raise Uncertifiable()
        child=root[0]
        interval_mode=any(requires_rotation_certificate(e.get('transform')) for e in root.iter())
        # Limit work on the interval path even with nested groups.
        if interval_mode and sum((e.get('transform') or '').count('(') for e in root.iter())>64:
            raise Uncertifiable()
        physical=lambda x,y: ((x-vx)*sx,(y-vy)*sy)
        while child.tag==NS+'g':
            if set(child.attrib)-{'transform'} or len(child)!=1: raise Uncertifiable()
            physical=_transformed(child.get('transform'),physical,allow_interval=interval_mode)
            child=child[0]
        if child.tag==NS+'path' and child.get('stroke','none')!='none':
            if interval_mode: raise Uncertifiable()
            return _straight_stroke(child,_transformed(child.get('transform'),physical))
        if child.get('fill','black') not in ('black','#000','#000000'): raise Uncertifiable()
        if child.tag in (NS+'circle',NS+'ellipse'):
            if interval_mode: raise Uncertifiable()
            return _ellipse(child,_transformed(child.get('transform'),physical))
        if child.tag!=NS+'path' or set(child.attrib)-{'d','fill','fill-rule','transform'}: raise Uncertifiable()
        if child.get('fill','black') not in ('black','#000','#000000'): raise Uncertifiable()
        physical=_transformed(child.get('transform'),physical,allow_interval=interval_mode)
        if re.search('[Aa]',child.attrib['d']):
            if sum((e.get('transform') or '').count('(') for e in root.iter())>64: raise Uncertifiable()
            try: return _arc_cap(child,physical)
            except Uncertifiable:
                try: return _arc_pair(child,physical)
                except Uncertifiable: return _arc_ring(child,physical)
        errors=[F(0)]
        if interval_mode: physical,errors=_interval_reference(physical)
        rings=_path(child.attrib['d'],physical,euclidean=euclidean)
        return BoundaryCertificate(rings,child.get('fill-rule','nonzero'),
                                   'certified' if _simple_homotopy(rings) else 'unverified',errors[0])
    except (ValueError, KeyError, ZeroDivisionError):
        return None


def _straight_stroke(child,physical):
    # Exactly one straight, open segment; no joins or curved caps. Expand in
    # local units before applying the complete affine map.
    if set(child.attrib)-{'d','fill','stroke','stroke-width','stroke-linecap','stroke-linejoin','stroke-miterlimit','transform'}:
        raise Uncertifiable()
    if child.get('fill')!='none' or child.get('stroke') not in ('black','#000','#000000'):
        raise Uncertifiable()
    cap=child.get('stroke-linecap','butt')
    if cap not in ('butt','square'): raise Uncertifiable()
    m=re.fullmatch(rf'\s*M\s*({_NUMBER})\s+({_NUMBER})\s*L\s*({_NUMBER})\s+({_NUMBER})\s*',child.attrib['d'])
    if not m: raise Uncertifiable()
    x,y,X,Y=map(number,m.groups())
    r=number(child.get('stroke-width','1'))/2
    dx,dy=X-x,Y-y; norm_sq=dx*dx+dy*dy
    if r<=0 or not norm_sq: raise Uncertifiable()
    a,b=isqrt(norm_sq.numerator),isqrt(norm_sq.denominator)
    if a*a!=norm_sq.numerator or b*b!=norm_sq.denominator: raise Uncertifiable()
    norm=F(a,b); ux,uy=dx/norm,dy/norm; nx,ny=-r*uy,r*ux
    if cap=='square': x,y,X,Y=x-r*ux,y-r*uy,X+r*ux,Y+r*uy
    points=[physical(x+nx,y+ny),physical(X+nx,Y+ny),physical(X-nx,Y-ny),physical(x-nx,y-ny)]
    if len(set(points))!=4: raise Uncertifiable()
    ring=tuple(SegmentCertificate((a,b),F(0)) for a,b in zip(points,points[1:]+points[:1]))
    rings=(ring,)
    return BoundaryCertificate(rings,'nonzero','certified' if _simple_homotopy(rings) else 'unverified')


def _ellipse(child,physical):
    circle=child.tag==NS+'circle'
    if set(child.attrib)-({'cx','cy','fill','fill-rule','transform'}|({'r'} if circle else {'rx','ry'})):
        raise Uncertifiable()
    x,y=number(child.get('cx','0')),number(child.get('cy','0'))
    rx,ry=(number(child.attrib['r']),)*2 if circle else (number(child.attrib['rx']),number(child.attrib['ry']))
    if rx<=0 or ry<=0: raise Uncertifiable()
    p=physical(x,y)
    u,v=_sub(physical(x+rx,y),p),_sub(physical(x,y+ry),p)
    if u[0]*v[1]-u[1]*v[0]==0: raise Uncertifiable()
    return EllipseCertificate(p,(u,v))


def _convex_halfplanes(region):
    # Exact rational interpretation of the supplied binary64 vertices.
    # Strict convexity: every other vertex is strictly on the interior side
    # of each edge. Reject holes, collinear vertices, concavity and multipart.
    if region.geom_type!='Polygon' or len(region.interiors): return None
    pts=tuple(tuple(F(v) for v in pt) for pt in region.exterior.coords)
    if not 4<=len(pts)<=65 or any(len(pt)!=2 for pt in pts): return None
    vertices=pts[:-1]
    if len(set(vertices))!=len(vertices): return None
    area=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pts,pts[1:]))
    if not area: return None
    sign=1 if area>0 else -1
    planes=[]
    for a,b in zip(pts,pts[1:]):
        dx,dy=_sub(b,a); normal=(-sign*dy,sign*dx)
        if any(_dot(_sub(p,a),normal)<=0 for p in vertices if p not in (a,b)): return None
        planes.append((a,normal))
    return planes


def _surd_sign(r,s,d):
    """Exact sign of r+s*sqrt(d), d>=0 rational."""
    sign=lambda x: (x>0)-(x<0)
    if not s or not d: return sign(r)
    if not r: return sign(s)
    if sign(r)==sign(s): return sign(r)
    return sign(r)*sign(r*r-s*s*d)


def _nonnegative_projection(vals):
    """Exact minimum-sign test of a scalar Bernstein polynomial of degree <=3."""
    if min(vals)>=0: return True
    if min(vals[0],vals[-1])<0: return False
    if len(vals)==2: return True
    d=vals[0]
    if len(vals)==3:
        a=F(0); b=vals[0]-2*vals[1]+vals[2]; c=2*(vals[1]-vals[0])
    else:
        a=-vals[0]+3*vals[1]-3*vals[2]+vals[3]
        b=3*(vals[0]-2*vals[1]+vals[2]); c=3*(vals[1]-vals[0])
    if not a:
        if b>0 and 0 < -c < 2*b: return d-c*c/(4*b)>=0
        return True
    disc=b*b-3*a*c
    if disc<0: return True
    # Stationary roots t=r+s*sqrt(disc), evaluate p(t) in the same
    # quadratic field by Horner; no approximate root or trig required.
    for sign in (1,-1):
        r=-b/(3*a); s=F(sign)/(3*a)
        if _surd_sign(r,s,disc)<=0 or _surd_sign(1-r,-s,disc)<=0: continue
        u,v=a,F(0)
        for k in (b,c,d):
            u,v=u*r+v*s*disc+k,u*s+v*r
        if _surd_sign(u,v,disc)<0: return False
    return True


def certified_containment(cert, region):
    planes=_convex_halfplanes(region)
    if isinstance(cert,ArcRingCertificate):
        if planes is None: return "uncertain"
        try:
            margins=[_dot(_sub(cert.ellipse.center_mm,a),n)-sum((_dot(v,n).square() for v in cert.ellipse.axes_mm),Interval.of(0)).sqrt() for a,n in planes]
            return "outside" if any(m.hi<0 for m in margins) else "valid" if all(m.lo>=0 for m in margins) else "uncertain"
        except ValueError: return "uncertain"
    if isinstance(cert,ArcPairCertificate):
        states=[_arc_containment(cap,planes) for cap in cert.caps]
        return "outside" if "outside" in states else "valid" if all(s=="valid" for s in states) else "uncertain"
    if isinstance(cert,ArcCapCertificate): return _arc_containment(cert,planes)
    if isinstance(cert,BoundaryCertificate) and cert.transform_bound_mm:
        if planes is None: return 'uncertain'
        # The global L1 control displacement bounds every Bézier point.
        # A halfplane projection loses at most ||n||_inf times that bound.
        if all(_dot(_sub(p,a),n)>=cert.transform_bound_mm*max(map(abs,n))
               for s in cert.segments for p in s.control_mm for a,n in planes):
            return 'valid'
        if cert.topology_status=='certified':
            effective=_effective_rings(cert)
            all_inside=True
            for shell,holes in effective.items():
                for i in (shell,*holes):
                    for segment in cert.rings[i]:
                        for a,n in planes:
                            delta=cert.transform_bound_mm*max(map(abs,n))
                            vals=[_dot(_sub(p,a),n) for p in segment.control_mm]
                            if not _nonnegative_projection([v+delta for v in vals]):
                                return 'outside'
                            if not _nonnegative_projection([v-delta for v in vals]):
                                all_inside=False
            if effective and all_inside: return 'valid'
        return 'uncertain'
    if planes is None: return _nonconvex_containment(cert,region)
    def inside(p): return all(_dot(_sub(p,a),n)>=0 for a,n in planes)
    if isinstance(cert,EllipseCertificate):
        for a,n in planes:
            radius_sq=sum(_dot(v,n)**2 for v in cert.axes_mm)
            margin=_dot(_sub(cert.center_mm,a),n)
            if margin<0 or margin**2<radius_sq: return 'outside'
        return 'valid'
    if all(inside(p) for s in cert.segments for p in s.control_mm):
        # Convex safe region contains the entire control hull and bounded fill.
        return 'valid'
    # Every point of a certified effective ring belongs to the closed fill.
    # Exact scalar polynomial extrema decide containment for all its leaves,
    # including stationary points at non-dyadic or irrational parameters.
    if cert.topology_status=='certified':
        effective=_effective_rings(cert)
        rings=[cert.rings[i] for shell,holes in effective.items() for i in (shell,*holes)]
        for ring in rings:
            for s in ring:
                for a,n in planes:
                    vals=[_dot(_sub(p,a),n) for p in s.control_mm]
                    if not _nonnegative_projection(vals): return 'outside'
        if rings: return 'valid'
    segments=cert.segments
    # Search for an exact point outside the safe rectangle and strictly inside
    # the actual fill. Failure to find a witness is inconclusive.
    attempts=0
    for s in segments:
        x0,y0=s.start_mm; x1,y1=s.end_mm
        dx,dy=x1-x0,y1-y0
        length=abs(dx)+abs(dy)
        if length==0: continue
        mx,my=(x0+x1)/2,(y0+y1)/2
        for sign in (1,-1):
            p=(mx-sign*2*TOL*dy/length,my+sign*2*TOL*dx/length)
            if inside(p): continue
            attempts+=1
            if _filled_witness(cert,segments,p): return 'outside'
            if attempts>=64: return 'uncertain'
    return 'uncertain'


def _distance_sq(p,a,b):
    u=tuple(y-x for x,y in zip(a,b)); v=tuple(y-x for x,y in zip(a,p))
    norm=sum(x*x for x in u)
    t=max(F(0),min(F(1),sum(x*y for x,y in zip(u,v))/norm)) if norm else F(0)
    return sum((y-t*x)**2 for x,y in zip(u,v))


def _filled_witness(cert,segments,p):
    # The linear homotopy from each exact Bézier to its chord cannot cross p
    # if p is strictly outside that segment's error tube. Winding is invariant.
    winding=0; x,y=p
    for s in segments:
        a,b=s.start_mm,s.end_mm
        if _distance_sq(p,a,b)<=s.error_mm**2: return False
        ax,ay=a; bx,by=b
        cross=(bx-ax)*(y-ay)-(by-ay)*(x-ax)
        if ay<=y<by and cross>0: winding+=1
        if by<=y<ay and cross<0: winding-=1
    return winding%2!=0 if cert.fill_rule=='evenodd' else winding!=0


def _sub(a,b): return (a[0]-b[0],a[1]-b[1])
def _dot(a,b): return a[0]*b[0]+a[1]*b[1]


def _separated_at_join(a,b):
    # A separating line through the shared vertex. Weak inequalities for
    # controls, strict for opposite endpoints -> strict inside each curve.
    p=a.end_mm
    if p!=b.start_mm: return False
    u=_sub(p,a.start_mm); v=_sub(b.end_mm,p)
    if u==(0,0) or v==(0,0): return False
    vectors=[_sub(p,c) for c in a.control_mm]+[_sub(c,p) for c in b.control_mm]
    def accepts(direction):
        return (_dot(u,direction)>0 and _dot(v,direction)>0
                and all(_dot(q,direction)>=0 for q in vectors))
    if accepts((0,1)) or accepts((0,-1)): return True
    # Every nonvertical separating normal can be rescaled to (±1,t).
    # Intersect the exact closed intervals for t, then verify strict endpoints.
    for x in (1,-1):
        lo=hi=None
        for a0,b0 in vectors:
            if b0==0:
                if a0*x<0: break
            elif b0>0:
                bound=-a0*x/b0
                lo=bound if lo is None else max(lo,bound)
            else:
                bound=-a0*x/b0
                hi=bound if hi is None else min(hi,bound)
        else:
            if lo is not None and hi is not None and lo>hi: continue
            t=(lo+hi)/2 if lo is not None and hi is not None else lo+1 if lo is not None else hi-1 if hi is not None else F(0)
            if accepts((x,t)): return True
    return False


def _strictly_separated_hulls(a,b):
    """Sufficient exact separating-axis proof for two small control hulls."""
    # Hull edges are among pairs of supplied vertices. Testing their
    # perpendiculars, plus parallel axes for degenerate segments, avoids
    # relying on a floating-point hull computation.
    for points in (a,b):
        for i,p in enumerate(points):
            for q in points[i+1:]:
                u=_sub(q,p)
                if u==(0,0): continue
                for axis in ((-u[1],u[0]),u):
                    pa=[_dot(x,axis) for x in a]; pb=[_dot(x,axis) for x in b]
                    if max(pa)<min(pb) or max(pb)<min(pa): return True
    return False


def _simple_homotopy(rings):
    # Each moving segment is injective (strict monotone projection), adjacent
    # pairs meet only at their fixed common endpoint, non-adjacent control
    # hulls are strictly disjoint (boxes are the fast first check). These sufficient tests apply at every time
    # of the linear homotopy to chords, not merely at sampled parameters.
    entries=[]
    for ri,ring in enumerate(rings):
        if len(ring)<3: return False
        for i,s in enumerate(ring):
            direction=_sub(s.end_mm,s.start_mm)
            if direction==(0,0) or any(_dot(_sub(b,a),direction)<0 for a,b in zip(s.control_mm,s.control_mm[1:])):
                return False
            if not _separated_at_join(s,ring[(i+1)%len(ring)]): return False
            entries.append((s.bounds_mm,ri,i))
    entries.sort()
    checks=0
    for k,(bounds,ri,i) in enumerate(entries):
        _,y0,x1,y1=bounds
        for j in range(k+1,len(entries)):
            (a,b,_,d),r,l=entries[j]
            if a>x1: break
            checks+=1
            if checks>100_000: return False
            if ri==r and (i-l)%len(rings[ri]) in (1,len(rings[ri])-1): continue
            if b<=y1 and d>=y0 and not _strictly_separated_hulls(rings[ri][i].control_mm,rings[r][l].control_mm): return False
    return True


def _winding(ring,p):
    n=0; x,y=p
    for s in ring:
        ax,ay=s.start_mm; bx,by=s.end_mm
        cross=(bx-ax)*(y-ay)-(by-ay)*(x-ax)
        if ay<=y<by and cross>0: n+=1
        if by<=y<ay and cross<0: n-=1
    return n


def _edge_key(points):
    # GEOS can insert vertices along an exact straight side (square cap).
    # Remove only exactly collinear, forward intermediate points; never
    # simplify approximately or erase a reversal.
    if points[0]!=points[-1]: raise Uncertifiable()
    def redundant(a,b,c):
        u,v=_sub(b,a),_sub(c,b)
        return u[0]*v[1]==u[1]*v[0] and _dot(u,v)>0
    stack=[]
    for p in points[:-1]:
        while len(stack)>=2 and redundant(stack[-2],stack[-1],p): stack.pop()
        stack.append(p)
    while len(stack)>3:
        if redundant(stack[-2],stack[-1],stack[0]): stack.pop()
        elif redundant(stack[-1],stack[0],stack[1]): stack.pop(0)
        else: break
    if len(stack)<3: raise Uncertifiable()
    edges=[tuple(sorted((a,b))) for a,b in zip(stack,stack[1:]+stack[:1])]
    if len(edges)!=len(set(edges)) or any(a==b for a,b in edges): raise Uncertifiable()
    return frozenset(edges)


def matches_analysis(cert, geometry):
    """Exact comparison of filled ring structure, not GEOS equality/tolerance.

    The certificate's topology proof concerns the path homotopy. Only when
    every effective reference edge and shell/hole association matches the
    actual polygon can its bound be applied to the analysis geometry.
    """
    if not isinstance(cert,BoundaryCertificate) or cert.topology_status!='certified': return False
    try:
        rings=cert.rings
        ancestors=[{j for j,r in enumerate(rings) if i!=j and _winding(r,ring[0].start_mm)!=0}
                   for i,ring in enumerate(rings)]
        orientations=[1 if sum(s.start_mm[0]*s.end_mm[1]-s.end_mm[0]*s.start_mm[1] for s in ring)>0 else -1 for ring in rings]
        shells=set(); holes=set()
        for i,parents in enumerate(ancestors):
            outside=sum(orientations[j] for j in parents)
            inside=outside+orientations[i]
            if cert.fill_rule=='evenodd': outside,inside=outside%2,inside%2
            if outside==0 and inside!=0: shells.add(i)
            if outside!=0 and inside==0: holes.add(i)
        keys=[_edge_key([s.start_mm for s in ring]+[ring[-1].end_mm]) for ring in rings]
        expected={i:set() for i in shells}
        for i in holes:
            parents=ancestors[i]&shells
            if not parents: return False
            expected[max(parents,key=lambda j:len(ancestors[j]))].add(keys[i])
        reference={(keys[i],frozenset(hs)) for i,hs in expected.items()}
        if geometry.geom_type=='Polygon': polygons=(geometry,)
        elif geometry.geom_type=='MultiPolygon': polygons=tuple(geometry.geoms)
        else: return False
        def actual_key(ring):
            return _edge_key([tuple(F(v) for v in p) for p in ring.coords])
        actual={(actual_key(p.exterior),frozenset(actual_key(h) for h in p.interiors)) for p in polygons}
        return len(actual)==len(polygons) and reference==actual
    except (ValueError,ZeroDivisionError):
        return False


def _effective_rings(cert):
    """Shell indices and their effective holes, using exact winding."""
    rings=cert.rings
    ancestors=[{j for j,r in enumerate(rings) if i!=j and _winding(r,ring[0].start_mm)!=0}
               for i,ring in enumerate(rings)]
    orientations=[1 if sum(s.start_mm[0]*s.end_mm[1]-s.end_mm[0]*s.start_mm[1] for s in ring)>0 else -1 for ring in rings]
    shells=set(); holes=set()
    for i,parents in enumerate(ancestors):
        outside=sum(orientations[j] for j in parents)
        inside=outside+orientations[i]
        if cert.fill_rule=='evenodd': outside,inside=outside%2,inside%2
        if outside==0 and inside!=0: shells.add(i)
        if outside!=0 and inside==0: holes.add(i)
    result={i:[] for i in shells}
    for i in holes:
        parents=ancestors[i]&shells
        if not parents: raise Uncertifiable()
        result[max(parents,key=lambda j:len(ancestors[j]))].append(i)
    return result


def _l1(a,b): return sum(abs(x-y) for x,y in zip(a,b))


def _align_ring(reference,actual):
    # No nearest-neighbour snapping: a cyclic bijection must cover EVERY
    # actual edge in order, in either orientation. Reject ambiguity.
    if len(reference)!=len(actual): return None
    starts=[i for i,p in enumerate(actual) if _l1(reference[0],p)<=TOL]
    if len(starts)>8: return None
    choices=[]
    for i in starts:
        for direction in (1,-1):
            aligned=tuple(actual[(i+j*direction)%len(actual)] for j in range(len(actual)))
            bound=max(_l1(a,b) for a,b in zip(reference,aligned))
            if bound<=TOL: choices.append((aligned,bound))
    return choices[0] if len(choices)==1 else None


def _refine_ring(coarse, fine):
    """Subdivide chords exactly; require unique, cyclic, ordered anchors.

    Inserted points lie on the original chords, not on the master curve.
    The displacement of every point in each paired edge is bounded by
    the maximum L1 displacement of its endpoints.
    """
    if not 3 <= len(coarse) < len(fine) or len(coarse)*len(fine)>100_000:
        return None
    anchors=[]
    for a in coarse:
        candidates=[j for j,b in enumerate(fine) if _l1(a,b)<=TOL]
        if len(candidates)!=1: return None
        anchors.append(candidates[0])
    if len(set(anchors))!=len(anchors): return None
    n=len(fine); choices=[]
    for direction in (1,-1):
        steps=[((b-a)*direction)%n for a,b in zip(anchors,anchors[1:]+anchors[:1])]
        if sum(steps)!=n: continue
        old=[]; new=[]; valid=True
        for i,count in enumerate(steps):
            a,b=coarse[i],coarse[(i+1)%len(coarse)]
            u=_sub(b,a); norm=_dot(u,u)
            if not norm: valid=False; break
            prev=F(0)
            for k in range(count):
                q=fine[(anchors[i]+direction*k)%n]
                t=_dot(_sub(q,a),u)/norm if k else F(0)
                if k and not prev<t<1: valid=False; break
                p=tuple(x+t*y for x,y in zip(a,u))
                if _l1(p,q)>TOL: valid=False; break
                old.append(p); new.append(q); prev=t
            if not valid: break
        if valid and len(old)==n:
            choices.append((tuple(old),tuple(new),max(_l1(a,b) for a,b in zip(old,new))))
    return choices[0] if len(choices)==1 else None


def _paired_ring(reference, actual, refine):
    aligned=_align_ring(reference,actual)
    if aligned is not None:
        new,bound=aligned
        return reference,new,bound
    if not refine: return None
    if len(reference)<len(actual): return _refine_ring(reference,actual)
    result=_refine_ring(actual,reference)
    if result is not None:
        new,old,bound=result
        return old,new,bound
    return None


def _polygon_motion_simple(pairs):
    """Prove straight-line vertex motion is an isotopy of all effective rings.

    An edge never collapses if old and new directions have positive dot
    product. Adjacent edges cannot overlap if their directed vectors have
    positive dot product or nonzero cross product throughout the motion.
    Quadratic Bernstein coefficients bound those products exactly.
    Nonadjacent moving edges must have strictly disjoint swept convex hulls.
    """
    entries=[]
    def hull(ri,i):
        old,new=pairs[ri]; j=(i+1)%len(old)
        return old[i],old[j],new[i],new[j]
    def cross(a,b): return a[0]*b[1]-a[1]*b[0]
    def coefficients(f,u,U,v,V):
        return f(u,v), (f(u,V)+f(U,v))/2, f(U,V)
    for ri,(old,new) in enumerate(pairs):
        n=len(old)
        for i in range(n):
            j,k=(i+1)%n,(i+2)%n
            u,U=_sub(old[j],old[i]),_sub(new[j],new[i])
            v,V=_sub(old[k],old[j]),_sub(new[k],new[j])
            if _dot(u,U)<=0: return False
            c=coefficients(cross,u,U,v,V)
            d=coefficients(_dot,u,U,v,V)
            if not (min(c)>0 or max(c)<0 or min(d)>0): return False
            x,y=zip(old[i],old[j],new[i],new[j])
            entries.append(((min(x),min(y),max(x),max(y)),ri,i))
    entries.sort(); checks=0
    for k,((_,y0,x1,y1),ri,i) in enumerate(entries):
        for j in range(k+1,len(entries)):
            (a,b,_,d),r,l=entries[j]
            if a>x1: break
            checks+=1
            if checks>100_000: return False
            if ri==r and (i-l)%len(pairs[ri][0]) in (1,len(pairs[ri][0])-1): continue
            if b<=y1 and d>=y0 and not _strictly_separated_hulls(hull(ri,i),hull(r,l)): return False
    return True


def rounded_analysis_bound(cert, geometry, *, refine=False):
    """Exact L1 vertex displacement bound, or None if no proof.

    Matches shell/hole associations bijectively, then certifies simultaneous
    motion of their boundaries. With refine=True, an exact common refinement
    may account for different chord subdivisions as well as rounding.
    No assumption about GEOS arithmetic.
    """
    if not isinstance(cert,BoundaryCertificate) or cert.topology_status!='certified': return None
    try:
        expected=_effective_rings(cert)
        if geometry.geom_type=='Polygon': polygons=(geometry,)
        elif geometry.geom_type=='MultiPolygon': polygons=tuple(geometry.geoms)
        else: return None
        if len(polygons)!=len(expected): return None
        reference=[tuple(s.start_mm for s in r) for r in cert.rings]
        def points(r): return tuple(tuple(F(v) for v in p) for p in list(r.coords)[:-1])
        actual=[(points(p.exterior),[points(h) for h in p.interiors]) for p in polygons]
        if sum(len(r)+sum(map(len,hs)) for r,hs in actual)>MAX_LEAVES: return None
        pairs=[]; bounds=[]; used=set()
        for i,holes in expected.items():
            candidates=[]
            for j,(r,hs) in enumerate(actual):
                if j in used or len(hs)!=len(holes): continue
                a=_paired_ring(reference[i],r,refine)
                if a is not None: candidates.append((j,a))
            if len(candidates)!=1: return None
            j,(old,aligned,bound)=candidates[0]; used.add(j)
            pairs.append((old,aligned)); bounds.append(bound)
            used_holes=set()
            for h in holes:
                candidates=[]
                for k,r in enumerate(actual[j][1]):
                    if k in used_holes: continue
                    a=_paired_ring(reference[h],r,refine)
                    if a is not None: candidates.append((k,a))
                if len(candidates)!=1: return None
                k,(old,aligned,bound)=candidates[0]; used_holes.add(k)
                pairs.append((old,aligned)); bounds.append(bound)
        if not pairs or sum(len(a) for a,b in pairs)>MAX_LEAVES or not _polygon_motion_simple(pairs): return None
        return max(bounds)
    except (ValueError,ZeroDivisionError):
        return None


def _segment_distance_sq(a,b,c,d):
    """Exact squared distance of two closed planar segments."""
    def orient(p,q,r):
        u,v=_sub(q,p),_sub(r,p)
        return u[0]*v[1]-u[1]*v[0]
    def bounds_overlap(i):
        return max(min(a[i],b[i]),min(c[i],d[i]))<=min(max(a[i],b[i]),max(c[i],d[i]))
    if all(bounds_overlap(i) for i in (0,1)) and orient(a,b,c)*orient(a,b,d)<=0 and orient(c,d,a)*orient(c,d,b)<=0:
        return F(0)
    return min(_distance_sq(a,c,d),_distance_sq(b,c,d),_distance_sq(c,a,b),_distance_sq(d,a,b))


def _nonconvex_containment(cert,region):
    """Strict-separation proof for one rational polygon, possibly with holes.

    Refuse if ANY reference boundary tube touches the region boundary.
    Then winding is invariant across the curve/chord homotopy on the region
    boundary, and membership in the region is invariant on each master ring.
    """
    if not isinstance(cert,BoundaryCertificate) or cert.topology_status!='certified' or region.geom_type!='Polygon': return 'uncertain'
    try:
        points=[tuple(tuple(F(v) for v in p) for p in list(r.coords)[:-1]) for r in (region.exterior,*region.interiors)]
        if sum(map(len,points))>64 or any(len(r)<3 or any(len(p)!=2 for p in r) for r in points): return 'uncertain'
        if not _polygon_motion_simple([(r,r) for r in points]): return 'uncertain'
        rings=[tuple(SegmentCertificate((a,b),F(0)) for a,b in zip(r,r[1:]+r[:1])) for r in points]
        if any(not _winding(rings[0],r[0].start_mm) for r in rings[1:]): return 'uncertain'
        if any(_winding(r,p[0].start_mm) for i,r in enumerate(rings[1:]) for j,p in enumerate(rings[1:]) if i!=j): return 'uncertain'
        segments=cert.segments
        if len(segments)*sum(map(len,rings))>100_000: return 'uncertain'
        for r in rings:
            for edge in r:
                if any(_segment_distance_sq(edge.start_mm,edge.end_mm,s.start_mm,s.end_mm)<=s.error_mm**2 for s in segments):
                    return 'uncertain'
        def inside(p):
            return bool(_winding(rings[0],p)) and not any(_winding(r,p) for r in rings[1:])
        # Effective master boundary outside the region has nearby filled points
        # outside (strict separation). Redundant nonzero rings are not evidence.
        effective=_effective_rings(cert)
        if any(not inside(cert.rings[i][0].start_mm) for i in list(effective)+[h for hs in effective.values() for h in hs]): return 'outside'
        # A region boundary strictly in the master fill has complement on one
        # side. Otherwise no region boundary can separate an outside portion
        # of the fill from its contained boundary. The unbounded face is empty.
        if any(_filled_witness(cert,segments,r[0].start_mm) for r in rings): return 'outside'
        return 'valid'
    except (ValueError,ZeroDivisionError):
        return 'uncertain'
