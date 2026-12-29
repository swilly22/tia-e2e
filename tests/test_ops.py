from calc.ops import add, sub


def test_add():
    assert add(2, 3) == 5


def test_sub():
    assert sub(5, 3) == 2


def test_f1():
    from calc.ops import f1
    assert f1(0) == 1


def test_f1():
    from calc.ops import f1
    assert f1(0) == 1
