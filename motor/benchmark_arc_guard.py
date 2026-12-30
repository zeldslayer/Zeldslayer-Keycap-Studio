"""Repeatable arc-cap Guard microbenchmark; no performance gate."""
from statistics import median
from time import perf_counter
from shapely.geometry import box
from zks_geometry import import_svg, assess_containment

CASES = [
    ('semielipse', 'M1 3 A2 1 0 0 1 5 3 Z', '', (1,2,5,3)),
    ('radios_corregidos', 'm1,3 a1,.5 0 0 0 4,0 z', '', (1,3,5,4)),
    ('arco_mayor', 'M1 3 A2 2 0 1 1 3 1 Z', '', (1,1,3,3)),
    ('centro_irracional', 'M1 3 A3 2 0 0 1 5 3 Z', '', (1,2.49,5,3)),
    ('rot30_valid', 'M1 3 A2 1 30 0 1 5 3 Z', '', (.6,1.2499999,5.0001,3)),
    ('rot30_tangencia', 'M1 3 A2 1 30 0 1 5 3 Z', '', (.6,1.25,5.0001,3)),
    ('rot30_outside', 'M1 3 A2 1 30 0 1 5 3 Z', '', (.6,1.2500001,5.0001,3)),
    ('rotacion_afin', 'M1 3 A2 2 0 0 1 5 3 Z', 'transform="rotate(30 3 3)"', (.9,.9,5.1,4.000001)),
    ('dos_arcos_complementarios', 'M1 3 A2 2 0 0 1 5 3 A2 2 0 0 1 1 3 Z', '', (-10,-10,10,10)),
    ("cuatro_arcos", "M1 3 A2 2 0 0 1 3 1 A2 2 0 0 1 5 3 A2 2 0 0 1 3 5 A2 2 0 0 1 1 3 Z", "", (1,1,5,5)),
    ('circulo_rotaciones_internas', 'M1 3 A2 2 30 0 1 3 1 A2 2 45 0 1 5 3 A2 2 60 0 1 3 5 A2 2 17 0 1 1 3 Z', '', (1,1,5,5)),
    ('elipse_ejes_irracionales', 'M7 8 A5 3 45 0 1 2 3 A3 5 135 0 1 5 0 A5 3 225 0 1 10 5 A3 5 315 0 1 7 8 Z', '', (1.8768943,-.1231057,10.1231057,8.1231057)),
    ('elipses_casi_iguales', 'M7 8 A5 3 45 0 1 2 3 A3 5.0000001 135 0 1 5 0 A5 3 225 0 1 10 5 A3 5 315 0 1 7 8 Z', '', (-10,-10,20,20)),
    ('cuadratica30', 'M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z', '', (0, 0, 12, 9)),
    ('cuadratica30_outside', 'M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z', '', (0, 0, 7, 9)),
    ('cuadratica60', 'M2 4.4875 A2.8721 1.3055 60 0 0 2 7.5125 A2.8721 1.3055 60 1 0 4.1175 6 A2.8721 1.3055 60 0 0 2 4.4875 Z', '', (0, 0, 12, 12)),
    ('cuadratica_casi_igual', 'M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721001 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z', '', (-10, -10, 20, 20)),
]

if __name__=='__main__':
    print('Caso | referencia | estado análisis | Guard | cota total mm | import ms | Guard ms')
    for name,path,transform,bounds in CASES:
        source=f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><path {transform} d="{path}"/></svg>'
        region=box(*bounds)
        imports,guards=[],[]
        for _ in range(7):
            t=perf_counter(); d=import_svg(source); imports.append((perf_counter()-t)*1000)
            t=perf_counter(); status=assess_containment(d,region); guards.append((perf_counter()-t)*1000)
        print(f'{name} | {type(d.boundary_certificate).__name__} | {d.topology_status} | {status} | {d.analysis_error.total_bound_mm} | {median(imports):.3f} | {median(guards):.3f}')
