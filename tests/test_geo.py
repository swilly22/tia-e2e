from calc.geo import rect, square


def test_square():
    assert square(3) == 9


def test_rect():
    assert rect(2, 4) == 8


def test_f2():
    from calc.geo import f2
    assert f2(0) == 2
