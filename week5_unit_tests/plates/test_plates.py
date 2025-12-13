from plates import is_valid


def test_cs50():
    assert is_valid('cs50') == True

def test_cs05():
    assert is_valid('cs05') == False

def test_AAA05():
    assert is_valid('AAA05') == False

def test_XY00Z():
    assert is_valid("XY00Z") == False

def test_XY0Z():
    assert is_valid("XY0Z") == False

def test_XYZ0Z():
    assert is_valid("XYZ0Z") == False