"""ZKS: motor geométrico experimental."""

import math
import re

class GeometryError(ValueError):
    """Entrada no admitida: no se devuelve geometría parcial."""

_NUMBER = r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?'

def length_mm(value: str) -> float:
    match = re.fullmatch(rf'\s*({_NUMBER})(mm|px|pt|in)\s*', value)
    if not match:
        raise GeometryError('Se requiere una longitud física explícita (mm, px, pt, in)')
    number, unit = match.groups()
    result = float(number) * {'mm':1, 'px':25.4/96, 'pt':25.4/72, 'in':25.4}[unit]
    if not math.isfinite(result) or result <= 0:
        raise GeometryError('Longitud física no positiva o no finita')
    return result

from .svg import import_svg, Drawing, AnalysisError
from .guard import contained, assess_containment
from .guard import reposition_rectangle, Placement
from .guard import collides
from .guard import Offsets, place_from_master
from .export import export_svg, export_master_svg, Exported
