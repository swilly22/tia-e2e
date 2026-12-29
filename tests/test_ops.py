from calc.ops import add, sub


def test_add():
    assert add(2, 3) == 5


def test_sub():
    assert sub(5, 3) == 2


def test_f2():
    from calc.ops import f2
    assert f2(0) == 2
