from pathlib import Path
from shapely.geometry import box
import pytest
import zks_geometry as zks

def test_experimental_export_reimports_hole_and_rejects_production():
    original=(Path(__file__).resolve().parents[2]/'calibracion'/'CAL-06a.svg').read_text()
    drawing=zks.import_svg(original)
    exported=zks.export_svg(drawing.geometry, drawing.canvas_mm, box(.5,.5,5.5,5.5))
    assert exported.status=='experimental'
    assert 'width="6mm"' in exported.svg
    assert zks.import_svg(exported.svg).geometry.equals(drawing.geometry)
    with pytest.raises(zks.GeometryError):
        zks.export_svg(drawing.geometry, drawing.canvas_mm, box(.5,.5,5.5,5.5), production=True)
    with pytest.raises(zks.GeometryError):
        zks.export_svg(drawing.geometry, drawing.canvas_mm, box(2,2,5.5,5.5))
