from bank import value

def test_hello():
    assert value("hello") == '$0'

def test_hi():
    assert value("hi") == '$20'

def test_value():
    assert value("hallo") == '$20'

def test_good_day():
    assert value("Good day!") == '$100'