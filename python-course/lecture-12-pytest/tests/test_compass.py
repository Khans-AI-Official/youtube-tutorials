import pytest

from compass import compass


@pytest.mark.parametrize("degrees, expected", [
    (0, "N"), (44, "NE"), (90, "E"), (180, "S"), (225, "SW"), (359, "N"),
])
def test_compass(degrees, expected):
    assert compass(degrees) == expected
