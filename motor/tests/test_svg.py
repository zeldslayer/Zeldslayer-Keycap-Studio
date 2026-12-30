from pathlib import Path
import pytest
import zks_geometry as zks
FIXTURES = Path(__file__).resolve().parents[2] / 'calibracion'

def load(name):
    return zks.import_svg((FIXTURES / (name + '.svg')).read_text())

def test_physical_equivalence_of_calibration_fixtures():
    a,b = load('CAL-01'),load('CAL-08')
    assert a.canvas_mm == pytest.approx((6,6),abs=1e-9)
    assert b.canvas_mm == pytest.approx((6,6),abs=1e-9)
    assert a.bounds_mm == pytest.approx((1,1,5,5),abs=1e-9)
    assert b.bounds_mm == pytest.approx((1,1,5,5),abs=1e-9)
    assert a.area_mm2 == pytest.approx(16)
    assert a.original_svg == (FIXTURES/'CAL-01.svg').read_text()

def test_compound_fill_preserves_holes_and_winding():
    a,b=load('CAL-06a'),load('CAL-06b')
    assert a.area_mm2 == b.area_mm2 == pytest.approx(12)
    assert a.geometry.equals(b.geometry)
    assert len(a.geometry.interiors)==1
    same_direction=a.original_svg.replace('evenodd','nonzero')
    assert zks.import_svg(same_direction).area_mm2==pytest.approx(16)

def test_group_transform_and_shifted_viewbox():
    a,b=load('CAL-07a'),load('CAL-07b')
    assert a.geometry.equals(b.geometry)
    shifted=b.original_svg.replace('0 0 6 6','10 20 6 6').replace('M1 1','M11 21')
    assert zks.import_svg(shifted).geometry.equals(b.geometry)

def test_anisotropic_scaling_only_when_explicit():
    s='<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="6mm" viewBox="0 0 6 6"><path d="M1 1H5V5H1Z"/></svg>'
    with pytest.raises(zks.GeometryError): zks.import_svg(s)
    assert zks.import_svg(s.replace(' viewBox=', ' preserveAspectRatio="none" viewBox=')).bounds_mm == (2,1,10,5)

@pytest.mark.parametrize('body', ['<script/>','<use href="https://example.org/x.svg#p"/>','<path d="M0 0 C1 1 2 2 3 3 Z"/>','<path stroke="black" stroke-dasharray="1 1" d="M1 1H5V5H1Z"/>','<path fill="red" d="M1 1H5V5H1Z"/>','<path d="M1 1H5V5H1"/>','<path d="M1 1H5V5H1Z" opacity="0.5"/>'])
def test_unsupported_features_fail_closed(body):
    with pytest.raises(zks.GeometryError): zks.import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="6mm" height="6mm" viewBox="0 0 6 6">{body}</svg>')

def test_external_entities_rejected():
    with pytest.raises(zks.GeometryError): zks.import_svg('<!DOCTYPE svg [<!ENTITY x SYSTEM "file:///etc/passwd">]><svg xmlns="http://www.w3.org/2000/svg">&x;</svg>')
