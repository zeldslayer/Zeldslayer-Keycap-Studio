"""Geometry Guard: sin permiso implícito de desborde por tolerancia."""
from dataclasses import dataclass
import math
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.affinity import translate
from . import GeometryError
from .svg import Drawing
from .certification import certified_containment

def validate_polygon(g):
    if not isinstance(g,(Polygon,MultiPolygon)) or not g.is_valid or g.is_empty or not math.isfinite(g.area) or g.area<=0 or not all(map(math.isfinite,g.bounds)):
        raise GeometryError('Región poligonal inválida')

def assess_containment(geometry, safe_region):
    """Política conservadora: no perder la incertidumbre del maestro al validar."""
    validate_polygon(safe_region)
    if isinstance(geometry,Drawing):
        validate_polygon(geometry.geometry)
        if geometry.topology_status!='polygonal':
            if geometry.boundary_certificate is not None:
                return certified_containment(geometry.boundary_certificate, safe_region)
            return 'uncertain'
        geometry=geometry.geometry
    validate_polygon(geometry)
    return 'valid' if safe_region.covers(geometry) else 'outside'


def contained(geometry, safe_region):
    return assess_containment(geometry,safe_region)=='valid'


def _polygonal(value):
    if isinstance(value,Drawing):
        if value.topology_status!='polygonal': raise GeometryError('Análisis incierto; no validar maestro por polígono aproximado')
        return value.geometry
    return value

@dataclass(frozen=True)
class Placement:
    status: str
    offset_mm: tuple[float,float]
    geometry: object


def collides(a,b):
    a,b=_polygonal(a),_polygonal(b)
    validate_polygon(a);validate_polygon(b)
    return bool(a.intersects(b))


def reposition_rectangle(geometry,safe_region, *, obstacles=()):
    validate_polygon(safe_region)
    if isinstance(geometry,Drawing) and geometry.topology_status!='polygonal':
        return Placement('uncertain',(0.,0.),geometry.geometry)
    geometry=_polygonal(geometry)
    validate_polygon(geometry)
    if not safe_region.equals(box(*safe_region.bounds)):
        raise GeometryError('Reposicionamiento solo para región rectangular en este corte')
    obstacles=tuple(_polygonal(o) for o in obstacles)
    for obstacle in obstacles: validate_polygon(obstacle)
    if contained(geometry,safe_region):
        return Placement('collision_unresolved' if any(collides(geometry,o) for o in obstacles) else 'valid',(0.,0.),geometry)
    x0,y0,x1,y1=geometry.bounds; a,b,c,d=safe_region.bounds
    lo_x,hi_x=a-x0,c-x1;lo_y,hi_y=b-y0,d-y1
    if lo_x>hi_x or lo_y>hi_y: return Placement('no_fit',(0.,0.),geometry)
    dx=min(max(0.,lo_x),hi_x);dy=min(max(0.,lo_y),hi_y)
    candidate=translate(geometry,dx,dy)
    if not contained(candidate,safe_region): return Placement('uncertain',(0.,0.),geometry)
    if any(collides(candidate,o) for o in obstacles): return Placement('collision_unresolved',(0.,0.),geometry)
    return Placement('repositioned',(dx,dy),candidate)

@dataclass(frozen=True)
class Offsets:
    anchor: tuple[float,float]=(0.,0.)
    optical: tuple[float,float]=(0.,0.)
    manual: tuple[float,float]=(0.,0.)
    geometric: tuple[float,float]=(0.,0.)


def place_from_master(master, offsets: Offsets, *, manual_overrides_optical=False):
    master=_polygonal(master)
    validate_polygon(master)
    pairs=(offsets.anchor,offsets.optical,offsets.manual,offsets.geometric)
    if any(len(pair)!=2 or not all(map(math.isfinite,pair)) for pair in pairs): raise GeometryError('Offset inválido')
    if manual_overrides_optical: pairs=(offsets.anchor,offsets.manual,offsets.geometric)
    dx,dy=(math.fsum(pair[i] for pair in pairs) for i in range(2))
    result=translate(master,dx,dy);validate_polygon(result)
    return result
