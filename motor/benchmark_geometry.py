"""Microbenchmark experimental (sin umbrales de rendimiento)."""
from statistics import median
from time import perf_counter
from shapely.geometry import box
from zks_geometry import import_svg, assess_containment

CASES={
    'base': '<path d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>',
    'anisotropica': '<path transform="scale(2 0.1)" d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>',
    'cizalla': '<path transform="matrix(2 0.1 0.1 0.2 0.1 0.3)" d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>',
    'hueco': '<path fill-rule="evenodd" transform="scale(2 0.1)" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/>',
    'cubica': '<path d="M1 6.7 C2 7.2 3 7.4 4 4.6 L4 1 L1 1 Z"/>',
}


def main():
    safe=box(0,0,12,9)
    print('Caso | estado análisis | Guard | hojas ref. | vértices análisis | cota total mm | import ms | Guard ms')
    for name,body in CASES.items():
        source=f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9">{body}</svg>'
        imports=[]; guards=[]
        for _ in range(7):
            start=perf_counter(); d=import_svg(source); imports.append(perf_counter()-start)
            start=perf_counter(); status=assess_containment(d,safe); guards.append(perf_counter()-start)
        n=len(d.geometry.exterior.coords)-1+sum(len(r.coords)-1 for r in d.geometry.interiors)
        print(f'{name} | {d.topology_status} | {status} | {len(d.boundary_certificate.segments)} | {n} | {d.analysis_error.total_bound_mm} | {1000*median(imports):.3f} | {1000*median(guards):.3f}')


if __name__=='__main__': main()
