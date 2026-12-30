"""Seven-iteration descriptive microbenchmark for the interval proof (v0.6)."""
from statistics import median
from time import perf_counter
from shapely.geometry import box
from zks_geometry import import_svg, assess_containment

SQUARE='M1 1 L2 1 L2 2 L1 2 Z'
CURVE='M1 1 Q3 5 5 1 L5 0 L1 0 Z'
HOLE='M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z'
CASES={
    'rot30_valid': (f'<path transform="rotate(30)" d="{SQUARE}"/>',box(-.14,0,2,3)),
    'rot30_outside': (f'<path transform="rotate(30)" d="{SQUARE}"/>',box(-.1339745,0,2,3)),
    'tangencia': ('<path transform="rotate(30)" d="M0 1 L1 1 L0 2 Z"/>',box(-1,0,2,3)),
    'rot15_curva': (f'<path transform="rotate(15 3 3)" d="{CURVE}"/>',box(-5,-5,12,9)),
    'rot30_cizalla_hueco': (f'<g transform="matrix(2 0.1 0.1 0.2 0.1 0.3)"><path fill-rule="evenodd" transform="rotate(30 3.1 3.2)" d="{HOLE}"/></g>',box(-5,-5,15,15)),
    'dos_rotaciones': (f'<g transform="translate(6 1) rotate(30)"><path transform="rotate(60)" d="{SQUARE}"/></g>',box(3,1,6,4)),
    'primitiva_no_certificada': ('<rect transform="rotate(30)" x="1" y="1" width="1" height="1"/>',box(-5,-5,12,9)),
}


def main():
    print('Caso | estado análisis | Guard | hojas ref. | vértices análisis | transformación mm | aplanado ref. mm | correspondencia mm | total mm | import ms | Guard ms')
    for name,(body,safe) in CASES.items():
        source=f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9">{body}</svg>'
        imports=[]; guards=[]
        for _ in range(7):
            start=perf_counter(); d=import_svg(source); imports.append(perf_counter()-start)
            start=perf_counter(); status=assess_containment(d,safe); guards.append(perf_counter()-start)
        cert=d.boundary_certificate
        n=len(d.geometry.exterior.coords)-1+sum(len(r.coords)-1 for r in d.geometry.interiors)
        print(f'{name} | {d.topology_status} | {status} | {len(cert.segments) if cert else 0} | {n} | {getattr(cert,"transform_bound_mm",None)} | {getattr(cert,"bound_mm",None)} | {d.analysis_error.rounding_bound_mm} | {d.analysis_error.total_bound_mm} | {1000*median(imports):.3f} | {1000*median(guards):.3f}')


if __name__=='__main__': main()
