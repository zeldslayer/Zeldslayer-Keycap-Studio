import pytest
import zks_geometry as zks

@pytest.mark.parametrize('length,expected', [('6mm',6),('22.6771653543px',6),('17.0078740157pt',6),('1in',25.4)])
def test_physical_units(length,expected):
    assert zks.length_mm(length) == pytest.approx(expected, abs=1e-9)

@pytest.mark.parametrize('length', ['6','100%','0mm','-1mm','1e999mm','NaNmm'])
def test_ambiguous_or_invalid_length_rejected(length):
    with pytest.raises(zks.GeometryError):
        zks.length_mm(length)
