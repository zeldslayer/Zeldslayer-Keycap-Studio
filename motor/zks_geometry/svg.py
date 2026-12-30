"""Subconjunto SVG monocromo experimental, fuente y análisis separados."""
from dataclasses import dataclass
from fractions import Fraction
import math
import re
from defusedxml import ElementTree as ET
from defusedxml.common import DefusedXmlException
from xml.etree.ElementTree import ParseError
from shapely.geometry import Polygon, MultiPolygon, LineString
from shapely.affinity import affine_transform
from shapely.ops import unary_union, polygonize
from shapely.strtree import STRtree
from shapely.errors import GEOSException
from . import GeometryError, length_mm, _NUMBER
from .curves import bezier, arc
from .stroke import expand
from .certification import BoundaryCertificate, EllipseCertificate, ArcCapCertificate, ArcPairCertificate, ArcRingCertificate, certify, matches_analysis, rounded_analysis_bound, requires_rotation_certificate

NS = '{http://www.w3.org/2000/svg}'
MAX_POINTS = 65536
MAX_COORD = 1e9

def numbers(text):
    # Restrict grammar; malformed strings are rejected rather than guessed.
    pattern = rf'\s*{_NUMBER}(?:(?:\s*,\s*|\s+|(?=[+-])){_NUMBER})*\s*'
    if not re.fullmatch(pattern,text):
        raise GeometryError('Lista numérica no admitida')
    result = [float(x) for x in re.findall(_NUMBER,text)]
    if not all(math.isfinite(x) and abs(x)<=MAX_COORD for x in result):
        raise GeometryError('Coordenada no finita')
    return result

@dataclass(frozen=True)
class AnalysisError:
    # Cota de interpolación en aritmética real, NO de GEOS ni de booleanas.
    flattening_bound_mm: float = 0.
    round_stroke_target_mm: float = 0.
    total_bound_mm: Fraction | None = None
    rounding_bound_mm: Fraction | None = None

@dataclass(frozen=True)
class Drawing:
    original_svg: str
    canvas_mm: tuple[float,float]
    geometry: object
    analysis_error: AnalysisError = AnalysisError()
    topology_status: str = 'polygonal'
    diagnostics: tuple[str,...] = ()
    boundary_certificate: BoundaryCertificate | EllipseCertificate | ArcCapCertificate | ArcPairCertificate | ArcRingCertificate | None = None
    @property
    def bounds_mm(self): return self.geometry.bounds
    @property
    def area_mm2(self): return self.geometry.area


def paths_from_path(d, tolerance=.00025, *, allow_open=False):
    # Gramática deliberadamente restringida; no se adivinan comandos.
    token = re.compile(rf'{_NUMBER}|[MmLlHhVvZzQqTtCcSsAa]')
    tokens = []
    end = 0
    for m in token.finditer(d):
        gap = d[end:m.start()]
        if not re.fullmatch(r'\s*(?:,\s*)?', gap):
            raise GeometryError('Comando de path no soportado')
        if ',' in gap and (not tokens or tokens[-1].isalpha() or m.group().isalpha()):
            raise GeometryError('Separador de path inválido')
        tokens.append(m.group()); end=m.end()
    if d[end:].strip() or not tokens:
        raise GeometryError('Path no admitido')
    i=0; x=y=0.; ring=[]; rings=[]; cmd=None; control=None; previous=None; completed=0
    while i<len(tokens):
        if completed+len(ring)>MAX_POINTS or len(rings)>256: raise GeometryError('Límite de vértices o subtrayectos')
        if tokens[i].isalpha():
            cmd=tokens[i]; i+=1
            if cmd in 'Zz':
                if len(ring)<2: raise GeometryError('Contorno degenerado')
                completed+=len(ring); rings.append((ring,True)); x,y=ring[0]; ring=[]; cmd=None; previous=None; control=None
                continue
        if cmd is None: raise GeometryError('Comando ausente')
        n={'H':1,'V':1,'Q':4,'C':6,'S':4,'A':7}.get(cmd.upper(),2)
        args=tokens[i:i+n]
        if len(args)!=n or any(a.isalpha() for a in args): raise GeometryError('Path incompleto')
        vals=list(map(float,args)); i+=n
        if not all(math.isfinite(v) and abs(v)<=MAX_COORD for v in vals): raise GeometryError('Coordenada no finita')
        rel=cmd.islower(); op=cmd.upper()
        if op=='M':
            if ring:
                if not allow_open: raise GeometryError('Subtrayecto abierto no soportado')
                completed+=len(ring); rings.append((ring,False))
            x,y=(x+vals[0],y+vals[1]) if rel else vals
            ring=[(x,y)]; cmd='l' if rel else 'L'; previous='M'
            continue
        if not ring: raise GeometryError('Path debe comenzar con M')
        if op=='A':
            if args[3] not in ('0','1') or args[4] not in ('0','1'): raise GeometryError('Flags de arco inválidos')
            endpoint=(vals[5]+(x if rel else 0),vals[6]+(y if rel else 0))
            ring.extend(arc((x,y),endpoint,*vals[:5],tolerance)); x,y=endpoint; previous=op; continue
        if op=='S':
            c=(2*x-control[0],2*y-control[1]) if previous in ('C','S') else (x,y)
            p=[(x,y),c]+[(vals[j]+(x if rel else 0),vals[j+1]+(y if rel else 0)) for j in (0,2)]
            ring.extend(bezier(p,tolerance)); x,y=p[-1]; control=p[-2]; previous=op; continue
        if op=='T':
            endpoint=(vals[0]+(x if rel else 0), vals[1]+(y if rel else 0))
            c=(2*x-control[0],2*y-control[1]) if previous in ('Q','T') else (x,y)
            p=[(x,y),c,endpoint]
            ring.extend(bezier(p,tolerance)); x,y=endpoint; control=c; previous=op; continue
        if op in ('Q','C'):
            p=[(x,y)]+[(vals[j]+(x if rel else 0),vals[j+1]+(y if rel else 0)) for j in range(0,n,2)]
            ring.extend(bezier(p,tolerance)); x,y=p[-1]; control=p[-2]; previous=op; continue
        if op=='L': x,y=(x+vals[0],y+vals[1]) if rel else vals
        elif op=='H': x=x+vals[0] if rel else vals[0]
        else: y=y+vals[0] if rel else vals[0]
        ring.append((x,y)); previous=op
    if completed+len(ring)>MAX_POINTS or len(rings)>256: raise GeometryError('Límite de vértices o subtrayectos')
    if ring:
        if not allow_open: raise GeometryError('Se requieren contornos cerrados')
        rings.append((ring,False))
    if not rings: raise GeometryError('Path vacío')
    if any(not math.isfinite(v) or abs(v)>MAX_COORD for r,_ in rings for pt in r for v in pt): raise GeometryError('Coordenada acumulada fuera de rango')
    return rings


def filled(rings, rule):
    if rule not in ('nonzero','evenodd'): raise GeometryError('Regla de relleno no soportada')
    for ring in rings:
        if len(set(ring))<3: raise GeometryError('Contorno individual degenerado')
        poly=Polygon(ring)
        if not poly.is_valid or poly.area<=0: raise GeometryError('Contorno individual inválido o degenerado')
    # Split edges at intersections; classify atomic faces by winding number.
    lines=[LineString(r if r[-1]==r[0] else r+[r[0]]) for r in rings]
    def winding(r, x, y):
        result=0
        for (ax,ay),(bx,by) in zip(r,r[1:]+r[:1]):
            cross=(bx-ax)*(y-ay)-(by-ay)*(x-ax)
            if ay<=y<by and cross>0: result+=1
            if by<=y<ay and cross<0: result-=1
        return result
    selected=[]
    for face in polygonize(unary_union(lines)):
        pt=face.representative_point()
        n=sum(winding(r,pt.x,pt.y) for r in rings)
        if (n%2!=0 if rule=='evenodd' else n!=0): selected.append(face)
    g=unary_union(selected)
    if g.is_empty or not g.is_valid: raise GeometryError('Relleno vacío o inválido')
    return g


def hole_count(g):
    if isinstance(g,Polygon): return len(g.interiors)
    if isinstance(g,MultiPolygon): return sum(len(p.interiors) for p in g.geoms)
    return 0


def check_attrs(element, allowed):
    if set(element.attrib)-set(allowed):
        raise GeometryError('Atributo no soportado: '+', '.join(sorted(set(element.attrib)-set(allowed))))



def primitive_path(element):
    kind=element.tag[len(NS):]
    def num(key, default=None):
        raw=element.get(key,default)
        if raw is None: raise GeometryError('Dimensión de primitiva ausente')
        vals=numbers(raw)
        if len(vals)!=1: raise GeometryError('Dimensión de primitiva inválida')
        return vals[0]
    if kind in ('circle','ellipse'):
        x,y=num('cx','0'),num('cy','0')
        rx,ry=(num('r'),)*2 if kind=='circle' else (num('rx'),num('ry'))
        if min(rx,ry)<=0: raise GeometryError('Radio no positivo')
        return f'M{x-rx} {y} A{rx} {ry} 0 0 1 {x+rx} {y} A{rx} {ry} 0 0 1 {x-rx} {y} Z'
    x,y=num('x','0'),num('y','0'); w,h=num('width'),num('height')
    rx=num('rx',element.get('ry','0')); ry=num('ry',element.get('rx','0'))
    if min(w,h)<=0 or min(rx,ry)<0: raise GeometryError('Dimensión de rectángulo inválida')
    rx,ry=min(rx,w/2),min(ry,h/2)
    X,Y=x+w,y+h
    if rx==0 or ry==0: return f'M{x} {y} H{X} V{Y} H{x} Z'
    return (f'M{x+rx} {y} H{X-rx} A{rx} {ry} 0 0 1 {X} {y+ry} V{Y-ry} '
            f'A{rx} {ry} 0 0 1 {X-rx} {Y} H{x+rx} A{rx} {ry} 0 0 1 {x} {Y-ry} '
            f'V{y+ry} A{rx} {ry} 0 0 1 {x+rx} {y} Z')

def import_svg(source: str) -> Drawing:
    try:
        return _import_svg(source)
    except GeometryError:
        raise
    except (GEOSException, ValueError, OverflowError, ZeroDivisionError) as exc:
        raise GeometryError('Operación SVG o geométrica no representable') from exc


def _import_svg(source: str) -> Drawing:
    if len(source)>250_000: raise GeometryError('SVG excede límite experimental')
    # ElementTree ignora instrucciones de procesamiento; el maestro las preservaría.
    remainder=re.sub(r'^\ufeff?<\?xml\s+[^?]*\?>','',source,count=1)
    if '<?' in remainder: raise GeometryError('Instrucción XML no soportada')
    try:
        root=ET.fromstring(source,forbid_dtd=True,forbid_entities=True,forbid_external=True)
    except (ParseError,DefusedXmlException) as exc: raise GeometryError('XML no admitido') from exc
    if root.tag!=NS+'svg': raise GeometryError('Raíz SVG requerida')
    check_attrs(root,('width','height','viewBox','preserveAspectRatio'))
    if root.text and root.text.strip(): raise GeometryError('Texto no soportado')
    try:
        w,h=length_mm(root.attrib['width']),length_mm(root.attrib['height'])
        vx,vy,vw,vh=numbers(root.attrib['viewBox'])
    except (KeyError,ValueError) as exc: raise GeometryError('Dimensiones SVG inválidas') from exc
    if vw<=0 or vh<=0: raise GeometryError('viewBox inválido')
    sx,sy=w/vw,h/vh
    aspect=root.get('preserveAspectRatio','xMidYMid meet')
    if aspect not in ('none','xMidYMid meet'): raise GeometryError('preserveAspectRatio no soportado')
    if aspect!='none' and not math.isclose(sx,sy,rel_tol=1e-9): raise GeometryError('Escalado anisotrópico no explícito')
    def transforms(value):
        if not value: return []
        pattern=re.compile(r'(translate|scale|rotate|matrix)\s*\(([^()]*)\)')
        ops=[]; end=0
        for m in pattern.finditer(value):
            if not re.fullmatch(r'\s*(?:,\s*)?',value[end:m.start()]): raise GeometryError('Transformación no soportada')
            kind,args=m.group(1),numbers(m.group(2));end=m.end()
            if kind=='translate' and len(args) in (1,2):
                dx,dy=args[0],args[1] if len(args)==2 else 0
                ops.append([1,0,0,1,dx,dy])
            elif kind=='scale' and len(args) in (1,2):
                ops.append([args[0],0,0,args[-1],0,0])
            elif kind=='matrix' and len(args)==6:
                a,b,c,d,e,f=args;ops.append([a,c,b,d,e,f])
            elif kind=='rotate' and len(args) in (1,3):
                angle=math.radians(args[0]);c,s=math.cos(angle),math.sin(angle)
                x,y=args[1:] if len(args)==3 else (0,0)
                ops.append([c,-s,s,c,x-c*x+s*y,y-s*x-c*y])
            else: raise GeometryError('Transformación no admitida')
        if value[end:].strip() or not ops or len(ops)>64: raise GeometryError('Transformación no soportada')
        for op in reversed(ops):
            if op[0]*op[3]-op[1]*op[2]==0: raise GeometryError('Transformación singular')
        return ops
    has_curves=False; has_stroke=False; has_round=False; diagnostics=[]; point_count=0; element_count=0
    def combine(parts):
        result=unary_union(parts)
        if (has_curves or has_stroke) and len(parts)>1:
            def count(g): return 1 if isinstance(g,Polygon) else len(g.geoms) if isinstance(g,MultiPolygon) else 0
            if count(result)<sum(count(p) for p in parts):
                diagnostics.append('PARTS_MERGED: unión reduce componentes del análisis; revisar semántica')
        return result
    def visit(child, depth=0, scale=max(sx,sy)):
        nonlocal has_curves,has_stroke,has_round,point_count,element_count
        element_count+=1
        if element_count>1024: raise GeometryError('Límite de elementos SVG')
        ops=transforms(child.get('transform'))
        for a,b,c,d,_,_ in ops:
            # ||A||_2 <= sqrt(||A||_1 ||A||_inf); composición submultiplicativa.
            scale*=math.sqrt(max(abs(a)+abs(c),abs(b)+abs(d))*max(abs(a)+abs(b),abs(c)+abs(d)))
        if not math.isfinite(scale) or scale<=0: raise GeometryError('Escala física fuera de rango')
        tolerance=.00025/scale
        if tolerance==0: raise GeometryError('Tolerancia local fuera de rango')
        if depth>32: raise GeometryError('Grupos demasiado profundos')
        if (child.text and child.text.strip()) or (child.tail and child.tail.strip()): raise GeometryError('Contenido no soportado')
        if child.tag==NS+'g':
            check_attrs(child,('transform',))
            if not len(child): raise GeometryError('Grupo vacío')
            g=combine([visit(c,depth+1,scale) for c in child])
        elif child.tag in (NS+'path',NS+'circle',NS+'ellipse',NS+'rect'):
            kind=child.tag[len(NS):]
            attrs={'path':('d',),'circle':('cx','cy','r'),'ellipse':('cx','cy','rx','ry'),'rect':('x','y','width','height','rx','ry')}
            check_attrs(child,attrs[kind]+('fill','fill-rule','transform','stroke','stroke-width','stroke-linecap','stroke-linejoin','stroke-miterlimit'))
            if len(child): raise GeometryError('Contenido no soportado')
            fill=child.get('fill','black'); stroke=child.get('stroke','none')
            if fill not in ('black','#000','#000000','none') or stroke not in ('black','#000','#000000','none'): raise GeometryError('Solo negro o none en este corte')
            d=child.get('d','') if kind=='path' else primitive_path(child)
            curved=bool(re.search('[QqTtCcSsAa]',d))
            has_curves |= curved
            has_stroke |= stroke!='none'
            paths=paths_from_path(d,tolerance,allow_open=stroke!='none')
            point_count+=sum(len(r) for r,_ in paths)
            if point_count>MAX_POINTS: raise GeometryError('Límite global de vértices')
            if curved and len(paths)>1:
                boundaries=[LineString(r if r[-1]==r[0] or not closed else r+[r[0]]) for r,closed in paths]
                tree=STRtree(boundaries)
                for i,boundary in enumerate(boundaries):
                    if any(j>i for j in tree.query(boundary,predicate='dwithin',distance=2*tolerance)):
                        diagnostics.append('NEAR_CONTOURS: posible contacto, fusión o hueco estrecho')
                        break
            parts=[]
            if fill!='none': parts.append(filled([r for r,_ in paths],child.get('fill-rule','nonzero')))
            if stroke!='none':
                width=numbers(child.get('stroke-width','1'))
                if len(width)!=1 or width[0]<=0: raise GeometryError('stroke-width inválido')
                cap=child.get('stroke-linecap','butt'); join=child.get('stroke-linejoin','miter')
                limit=numbers(child.get('stroke-miterlimit','4'))
                if cap not in ('butt','round','square') or join not in ('miter','round','bevel') or len(limit)!=1 or limit[0]<1:
                    raise GeometryError('Cap/join/miterlimit no admitido')
                has_round |= cap=='round' or join=='round'
                for r,closed in paths:
                    outline=expand(r,closed,width[0],cap,join,limit[0],tolerance)
                    if closed and len(set(r))>=3 and Polygon(r).is_valid and Polygon(r).area>0 and hole_count(outline)==0:
                        diagnostics.append('STROKE_HOLE_CLOSED: trazo cerrado sin espacio negativo en análisis')
                    parts.append(outline)
            if not parts: raise GeometryError('Sin geometría visible')
            g=unary_union(parts)
            if stroke!='none' and fill!='none' and hole_count(g)<hole_count(parts[0]):
                diagnostics.append('STROKE_HOLE_CLOSED: expansión reduce huecos del relleno')
        else: raise GeometryError('Elemento no soportado')
        for op in reversed(ops): g=affine_transform(g,op)
        if g.is_empty or not g.is_valid or not all(math.isfinite(v) and abs(v)<=MAX_COORD for v in g.bounds): raise GeometryError('Geometría transformada inválida')
        return g
    parts=[visit(child) for child in root]
    if not parts: raise GeometryError('SVG vacío')
    g=affine_transform(combine(parts),[sx,0,0,sy,-vx*sx,-vy*sy])
    if not g.is_valid or g.is_empty or not all(math.isfinite(v) and abs(v)<=MAX_COORD for v in g.bounds): raise GeometryError('Geometría final inválida')
    rotated=any(requires_rotation_certificate(e.get('transform')) for e in root.iter())
    cert=certify(root) if has_curves or has_stroke or rotated else None
    exact_match=matches_analysis(cert,g)
    rounding=Fraction(0) if exact_match else rounded_analysis_bound(cert,g)
    # A different norm may choose a different dyadic subdivision. Try a
    # second rational proof, never change the analysis to force a match.
    if rounding is None and isinstance(cert,BoundaryCertificate) and has_curves:
        alternate=certify(root,euclidean=True)
        alternate_exact=matches_analysis(alternate,g)
        alternate_round=Fraction(0) if alternate_exact else rounded_analysis_bound(alternate,g)
        if alternate_round is not None:
            cert,exact_match,rounding=alternate,alternate_exact,alternate_round
            diagnostics.append('EUCLIDEAN_REFERENCE: cota cuadrática racional alternativa')
    if rounding is None and isinstance(cert,BoundaryCertificate) and has_curves:
        rounding=rounded_analysis_bound(cert,g,refine=True)
        if rounding is not None:
            diagnostics.append('REFINED_BOUNDARY_MATCH: refinamiento común racional sin modificar los contornos')
    transform_bound=cert.transform_bound_mm if isinstance(cert,BoundaryCertificate) else Fraction(0)
    certified=rounding is not None and cert.bound_mm+rounding+transform_bound<=Fraction(1,1000)
    if not certified: rounding=None; exact_match=False
    if rotated and isinstance(cert,BoundaryCertificate):
        diagnostics.append('INTERVAL_AFFINE_REFERENCE: referencia nominal racional y desplazamiento intervalar demostrado')
    if exact_match:
        diagnostics.append('EXACT_BOUNDARY_MATCH: análisis coincide con referencia racional; cota de Hausdorff demostrada')
    elif certified:
        diagnostics.append('ROUNDED_BOUNDARY_MATCH: correspondencia cíclica, homotopía y desplazamiento racional demostrados')
    else:
        if has_curves: diagnostics.append('CURVE_TOPOLOGY_UNVERIFIED: topología de curvas no certificada')
        if has_stroke: diagnostics.append('STROKE_ERROR_UNVERIFIED: error total de expansión no acotado')
        if has_curves or has_stroke or rotated: diagnostics.append('TOTAL_ERROR_UNVERIFIED: aritmética y booleanas sin cota total')
    return Drawing(source,(w,h),g,AnalysisError(.00025 if has_curves else 0., .00025 if has_round else 0.,cert.bound_mm+rounding+transform_bound if certified else None,rounding),
                   'certified' if certified else 'unverified' if has_curves or has_stroke or rotated else 'polygonal',tuple(diagnostics),cert)
