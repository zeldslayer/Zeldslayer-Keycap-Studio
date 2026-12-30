from dataclasses import dataclass
import math
from decimal import Decimal
from shapely.geometry import box, Polygon
from . import GeometryError, import_svg
from .guard import contained
from .svg import Drawing

@dataclass(frozen=True)
class Exported:
    svg: str
    status: str
    diagnostics: tuple[str,...]


def export_svg(geometry,canvas_mm,safe_region, *, production=False,allow_uncertain=False):
    if production: raise GeometryError('Producción bloqueada: perfil no calibrado y motor parcial')
    diagnostics=['POLYGONAL: exportación del contorno de análisis, no del maestro curvo.',
                 'Perfil sin calibrar; no certificado para producción.']
    exact_export=False
    if isinstance(geometry,Drawing):
        if geometry.canvas_mm!=tuple(canvas_mm): raise GeometryError('Lienzo del maestro no coincide')
        if geometry.topology_status=='certified' and geometry.analysis_error.total_bound_mm is not None:
            exact_export=(contained(geometry,safe_region) and contained(geometry,box(0,0,*canvas_mm)))
        if geometry.topology_status!='polygonal' and not exact_export and not allow_uncertain:
            raise GeometryError('Análisis o contención inciertos; se requiere allow_uncertain=True para ensayo poligonal')
        if exact_export:
            diagnostics.append('CERTIFIED_ANALYSIS_EXPORT: polígono certificado, serialización decimal exacta; no es producción.')
        diagnostics.extend(geometry.diagnostics)
        geometry=geometry.geometry
    w,h=canvas_mm
    if not all(math.isfinite(v) and v>0 for v in (w,h)): raise GeometryError('Lienzo inválido')
    if not contained(geometry,safe_region) or not contained(geometry,box(0,0,w,h)):
        raise GeometryError('Exportación fuera de región segura o lienzo')
    def f(n): return format(Decimal.from_float(float(n)), 'f') if exact_export else format(n,'.17g')
    def ring(coords):
        points=list(coords)[:-1]
        return 'M'+' L'.join(f(x)+' '+f(y) for x,y in points)+' Z'
    polygons=[geometry] if isinstance(geometry,Polygon) else list(geometry.geoms)
    paths=[]
    for p in polygons:
        d=' '.join(ring(r.coords) for r in (p.exterior,*p.interiors))
        paths.append(f'<path fill="#000" fill-rule="evenodd" d="{d}"/>')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(w)}mm" height="{f(h)}mm" viewBox="0 0 {f(w)} {f(h)}">'+''.join(paths)+'</svg>'
    reread=import_svg(svg)
    if not reread.geometry.equals(geometry) or not contained(reread.geometry,safe_region):
        raise GeometryError('Relectura no conserva geometría exactamente')
    return Exported(svg,'experimental',tuple(diagnostics))


def export_master_svg(drawing: Drawing, *, production=False):
    if production: raise GeometryError('Maestro editable no es exportación de producción')
    reread=import_svg(drawing.original_svg)
    if reread.canvas_mm!=drawing.canvas_mm or not reread.geometry.equals(drawing.geometry):
        raise GeometryError('Maestro fuente no corresponde al análisis actual')
    return Exported(drawing.original_svg,'editable',('Maestro fuente intacto; no representa ediciones ni producción.',*reread.diagnostics))
