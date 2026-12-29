from calc.strs import shout, whisper


def test_shout():
    assert shout("hi") == "HI!"


def test_whisper():
    assert whisper("HI") == "hi..."


def test_f3():
    from calc.strs import f3
    assert f3(0) == 3
