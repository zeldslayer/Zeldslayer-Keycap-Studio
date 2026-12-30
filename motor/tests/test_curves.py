import math
import pytest
import zks_geometry as zks


def svg(body, width=6, height=6, extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" viewBox="0 0 6 6" {extra}>{body}</svg>'


def test_quadratic_physical_bounds_and_area():
    source = svg('<path d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>')
    drawing = zks.import_svg(source)
    assert drawing.original_svg == source
    assert drawing.bounds_mm == pytest.approx((1, 0, 5, 3), abs=.001)
    assert drawing.area_mm2 == pytest.approx(28/3, abs=.004)


def test_quadratic_smooth_relative_and_implicit_repetition():
    a = zks.import_svg(svg('<path d="M1 2 q1 -2 2 0 t2 0  1 0 L6 4 H1 Z"/>'))
    b = zks.import_svg(svg('<path d="M1 2 Q2 0 3 2 Q4 4 5 2 Q6 0 6 2 L6 4 H1 Z"/>'))
    assert a.geometry.equals(b.geometry)
    reset = zks.import_svg(svg('<path d="M1 2 Q2 0 3 2 L4 2 T5 2 L5 4 H1 Z"/>'))
    assert reset.bounds_mm == pytest.approx((1,1,5,4))


def test_cubic_bounds_relative_and_source():
    source=svg('<path d="M1 1 c0 4 4 4 4 0 L5 0 H1 Z"/>')
    drawing=zks.import_svg(source)
    assert drawing.bounds_mm == pytest.approx((1,0,5,4),abs=.001)
    assert drawing.area_mm2 == pytest.approx(13.6,abs=.004)
    assert drawing.original_svg == source


def test_smooth_cubic_reflection_and_reset():
    a=zks.import_svg(svg('<path d="M1 2 C1 0 2 0 3 2 s1 2 2 0 L5 5 H1 Z"/>'))
    b=zks.import_svg(svg('<path d="M1 2 C1 0 2 0 3 2 C4 4 4 4 5 2 L5 5 H1 Z"/>'))
    assert a.geometry.equals(b.geometry)
    a=zks.import_svg(svg('<path d="M1 2 Q2 0 3 2 S4 4 5 2 L5 5 H1 Z"/>'))
    b=zks.import_svg(svg('<path d="M1 2 Q2 0 3 2 C3 2 4 4 5 2 L5 5 H1 Z"/>'))
    assert a.geometry.equals(b.geometry)


def test_elliptic_arc_flags_radii_and_degeneracies():
    a=zks.import_svg(svg('<path d="M1 3 A2 1 0 0 1 5 3 Z"/>'))
    assert a.bounds_mm == pytest.approx((1,2,5,3),abs=.001)
    assert a.area_mm2 == pytest.approx(math.pi,abs=.003)
    b=zks.import_svg(svg('<path d="M1 3 a1 .5 0 0 0 4 0 Z"/>'))
    assert b.bounds_mm == pytest.approx((1,3,5,4),abs=.001)
    c=zks.import_svg(svg('<path d="M1 1 A0 2 0 0 1 5 1 A2 2 0 0 1 5 1 V5 H1 Z"/>'))
    assert c.area_mm2 == 16
    with pytest.raises(zks.GeometryError):
        zks.import_svg(svg('<path d="M1 3 A2 1 0 2 1 5 3 Z"/>'))


def test_primitives_ellipse_circle_and_rounded_rect():
    a=zks.import_svg(svg('<ellipse cx="3" cy="3" rx="2" ry="1"/>'))
    assert a.bounds_mm == pytest.approx((1,2,5,4),abs=.001)
    assert a.area_mm2 == pytest.approx(2*math.pi,abs=.004)
    b=zks.import_svg(svg('<circle cx="3" cy="3" r="2"/>'))
    assert b.area_mm2 == pytest.approx(4*math.pi,abs=.004)
    c=zks.import_svg(svg('<rect x="1" y="1" width="4" height="4" rx="1"/>'))
    assert c.bounds_mm == pytest.approx((1,1,5,5),abs=.001)
    assert c.area_mm2 == pytest.approx(12+math.pi,abs=.004)
    with pytest.raises(zks.GeometryError): zks.import_svg(svg('<circle r="-1"/>'))


def test_stroke_butt_open_path():
    a=zks.import_svg(svg('<path fill="none" stroke="black" stroke-width=".4" d="M2 3 H4"/>'))
    assert a.bounds_mm == pytest.approx((2,2.8,4,3.2))
    assert a.area_mm2 == pytest.approx(.8)


def test_stroke_caps_joins_and_hole():
    def stroke(d, attrs):
        return zks.import_svg(svg(f'<path fill="none" stroke="black" stroke-width=".4" d="{d}" {attrs}/>'))
    a=stroke('M2 3 H4','stroke-linecap="round"')
    assert a.bounds_mm == pytest.approx((1.8,2.8,4.2,3.2),abs=.001)
    assert a.area_mm2 == pytest.approx(.8+.04*math.pi,abs=.001)
    b=stroke('M2 3 H4','stroke-linecap="square"')
    assert b.area_mm2 == pytest.approx(.96)
    c=stroke('M1 1 H5 V5 H1 Z','stroke-linejoin="miter"')
    assert c.area_mm2 == pytest.approx(6.4)
    assert len(c.geometry.interiors)==1
    d=stroke('M1 1 H5 V5 H1 Z','stroke-linejoin="bevel"')
    assert d.area_mm2 == pytest.approx(6.32)
    e=stroke('M1 1 H5 V5 H1 Z','stroke-linejoin="round"')
    assert e.area_mm2 == pytest.approx(6.24+.04*math.pi,abs=.001)
    f=stroke('M1 1 H5 V5 H1 Z','stroke-linejoin="miter" stroke-miterlimit="1"')
    assert f.area_mm2 == pytest.approx(d.area_mm2)


def test_adaptive_flattening_in_physical_mm_and_transformed_stroke():
    # Independent point on Q at t=0.1234, under x*100 and y*100.
    from shapely.geometry import Point
    source=svg('<g transform="scale(100)"><path d="M1 1 Q3 5 5 1 L5 0 H1 Z"/></g>')
    t=.1234
    point=Point(100*(1+4*t),100*(1+8*t*(1-t)))
    a=zks.import_svg(source)
    assert a.geometry.boundary.distance(point)<.001
    # Local butt stroke becomes a parallelogram after shear and anisotropic scaling.
    b=zks.import_svg(svg('<g transform="matrix(2 0 1 1 0 0)"><path fill="none" stroke="black" stroke-width=".4" d="M2 3 H4"/></g>'))
    assert b.bounds_mm == pytest.approx((6.8,2.8,11.2,3.2))
    assert b.area_mm2 == pytest.approx(1.6)


def test_curved_open_stroke_does_not_create_spurious_holes():
    a=zks.import_svg(svg('<path fill="none" stroke="black" stroke-width=".4" d="M1 1 Q3 5 5 1"/>'))
    assert a.geometry.geom_type=='Polygon'
    assert len(a.geometry.interiors)==0
    # Integral of sqrt(16+64(1-2t)^2) = 2 sqrt(5) + asinh(2).
    assert a.area_mm2 == pytest.approx(.4*(2*math.sqrt(5)+math.asinh(2)),abs=.002)
    b=zks.import_svg(svg('<circle cx="3" cy="3" r="2" fill="none" stroke="black" stroke-width=".4"/>'))
    assert len(b.geometry.interiors)==1
    assert b.area_mm2 == pytest.approx(1.6*math.pi,abs=.003)


def test_curved_holes_and_uncertain_geometry_guard():
    from shapely.geometry import box
    ring='M1 3 A2 2 0 0 1 5 3 A2 2 0 0 1 1 3 Z M2 3 A1 1 0 0 1 4 3 A1 1 0 0 1 2 3 Z'
    a=zks.import_svg(svg(f'<path fill-rule="evenodd" d="{ring}"/>'))
    assert len(a.geometry.interiors)==1
    assert a.area_mm2==pytest.approx(3*math.pi,abs=.004)
    assert a.analysis_error.flattening_bound_mm==.00025
    assert a.analysis_error.total_bound_mm is None
    assert a.topology_status=='unverified'
    # The inscribed polygon can fit while the actual curve exceeds the boundary.
    safe=box(0,0,5,6)
    assert zks.assess_containment(a,safe)=='uncertain'
    assert not zks.contained(a,safe)
    assert zks.reposition_rectangle(a,safe).status=='uncertain'
    with pytest.raises(zks.GeometryError): zks.collides(a,box(5,0,6,6))
    # Linear geometry retains the existing exact-polygon policy.
    linear=zks.import_svg(svg('<rect x="1" y="1" width="2" height="2"/>'))
    assert zks.assess_containment(linear,safe)=='valid'


def test_near_tangent_curved_rings_report_topological_uncertainty():
    outer='M1 3 A2 2 0 0 1 5 3 A2 2 0 0 1 1 3 Z'
    inner='M1.0001 3 A1 1 0 0 1 3.0001 3 A1 1 0 0 1 1.0001 3 Z'
    a=zks.import_svg(svg(f'<path fill-rule="evenodd" d="{outer} {inner}"/>'))
    assert any(x.startswith('NEAR_CONTOURS') for x in a.diagnostics)
    assert a.topology_status=='unverified'


def test_editable_and_expanded_export_roundtrip_preserves_master_and_holes():
    from shapely.geometry import box
    source=svg('<circle cx="3" cy="3" r="2" fill="none" stroke="black" stroke-width=".4"/>')
    a=zks.import_svg(source)
    master=zks.export_master_svg(a)
    assert master.svg==source
    assert zks.import_svg(master.svg).geometry.equals(a.geometry)
    safe=box(.5,.5,5.5,5.5)
    with pytest.raises(zks.GeometryError): zks.export_svg(a,a.canvas_mm,safe)
    expanded=zks.export_svg(a,a.canvas_mm,safe,allow_uncertain=True)
    assert expanded.status=='experimental'
    assert any('POLYGONAL' in d for d in expanded.diagnostics)
    assert any('STROKE_ERROR_UNVERIFIED' in d for d in expanded.diagnostics)
    assert '<circle' not in expanded.svg and 'stroke=' not in expanded.svg
    b=zks.import_svg(expanded.svg)
    assert b.geometry.equals(a.geometry)
    assert len(b.geometry.interiors)==1
    assert b.area_mm2==a.area_mm2
    assert b.bounds_mm==a.bounds_mm
    with pytest.raises(zks.GeometryError): zks.export_svg(a,a.canvas_mm,safe,production=True,allow_uncertain=True)


def test_resource_and_xml_processing_instruction_fail_closed():
    malicious='<?xml-stylesheet href="https://example.org/style.css" type="text/css"?>'+svg('<circle r="1"/>')
    with pytest.raises(zks.GeometryError): zks.import_svg(malicious)
    with pytest.raises(zks.GeometryError):
        zks.import_svg(svg('<path d="M1 1 Q1e308 1e308 5 1 L5 0 H1 Z"/>'))
    with pytest.raises(zks.GeometryError):
        zks.import_svg(svg('<path d="M1 1 A1e-320 1e-320 0 0 1 5 1 L5 0 H1 Z"/>'))


def test_stroke_closing_negative_space_is_reported():
    a=zks.import_svg(svg('<rect x="2" y="2" width="2" height="2" fill="none" stroke="black" stroke-width="2.1"/>'))
    assert a.geometry.geom_type=='Polygon'
    assert len(a.geometry.interiors)==0
    assert any(x.startswith('STROKE_HOLE_CLOSED') for x in a.diagnostics)


def test_curved_parts_merging_is_reported():
    a=zks.import_svg(svg('<circle cx="2" cy="3" r="1.01"/><circle cx="4" cy="3" r="1.01"/>'))
    assert a.geometry.geom_type=='Polygon'
    assert any(x.startswith('PARTS_MERGED') for x in a.diagnostics)


@pytest.mark.parametrize('large,sweep,expected', [(0,0,math.pi-2),(0,1,math.pi-2),(1,0,3*math.pi+2),(1,1,3*math.pi+2)])
def test_arc_large_sweep_segment_area(large,sweep,expected):
    a=zks.import_svg(svg(f'<path d="M1 3 A2 2 0 {large} {sweep} 3 1 Z"/>'))
    assert a.area_mm2==pytest.approx(expected,abs=.004)


def test_rotated_ellipse_and_physical_anisotropy():
    a=zks.import_svg(svg('<path d="M3 1 A2 1 90 0 1 3 5 Z"/>',width=12,extra='preserveAspectRatio="none"'))
    assert a.bounds_mm==pytest.approx((6,1,8,5),abs=.001)
    assert a.area_mm2==pytest.approx(2*math.pi,abs=.004)
    b=zks.import_svg(svg('<g transform="scale(2 1)"><path fill="none" stroke="black" stroke-width=".4" stroke-linecap="round" d="M1 3 H2"/></g>'))
    assert b.bounds_mm==pytest.approx((1.6,2.8,4.4,3.2),abs=.001)
    assert b.area_mm2==pytest.approx(2*(.4+.04*math.pi),abs=.002)


def test_fill_and_stroke_combination():
    a=zks.import_svg(svg('<rect x="1" y="1" width="4" height="4" stroke="black" stroke-width=".4"/>'))
    assert a.bounds_mm==pytest.approx((.8,.8,5.2,5.2))
    assert a.area_mm2==pytest.approx(19.36)
    assert len(a.geometry.interiors)==0


@pytest.mark.parametrize('body',[
    '<path d="M1 1 Q2 2"/>',
    '<path d="M1 3 A-2 1 0 0 1 5 3 Z"/>',
    '<rect width="-1" height="2"/>',
    '<ellipse rx="2" ry="0"/>',
    '<path fill="none" stroke="black" stroke-width="-1" d="M1 1 H4"/>',
    '<path fill="none" stroke="black" stroke-linecap="triangle" d="M1 1 H4"/>',
    '<path fill="none" stroke="black" stroke-miterlimit=".5" d="M1 1 H4"/>',
    '<path fill="none" stroke="black" vector-effect="non-scaling-stroke" d="M1 1 H4"/>',
    '<g fill="black"><circle r="1"/></g>',
    '<circle r="1" style="fill:black"/>',
])
def test_additional_unsupported_or_invalid_svg(body):
    with pytest.raises(zks.GeometryError): zks.import_svg(svg(body))


def test_dense_analytic_samples_after_nested_affines():
    from shapely.geometry import Point
    source=svg('<g transform="translate(1 2) scale(30 10)"><path transform="matrix(1 .2 .3 1 0 0)" d="M1 1 C1 5 5 5 5 1 L5 0 H1 Z"/></g>',width=12,extra='preserveAspectRatio="none"')
    a=zks.import_svg(source)
    errors=[]
    for i in range(257):
        t=(i+.37)/257
        x=1+4*(3*t*t-2*t*t*t); y=1+12*t*(1-t)
        p=Point(2*(1+30*(x+.3*y)),2+10*(.2*x+y))
        errors.append(a.geometry.boundary.distance(p))
    assert 0 < max(errors)<=a.analysis_error.flattening_bound_mm+1e-10
