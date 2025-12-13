from seasons import birth

def test_birth_one():
    assert birth("1999-01-01") == "fourteen million, one hundred fifty-nine thousand, five hundred twenty"

def test_birth_two():
    assert birth("1995-06-22") == "sixteen million, fifteen thousand, six hundred eighty"