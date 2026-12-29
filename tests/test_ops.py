from calc.ops import add, sub


def test_add():
    assert add(2, 3) == 5


def test_sub():
    assert sub(5, 3) == 2


def test_f3():
    from calc.ops import f3
    assert f3(0) == 3
