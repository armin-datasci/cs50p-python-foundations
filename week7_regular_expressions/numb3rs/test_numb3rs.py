from numb3rs import validate

def test_validate_ip_127_0_0_1():
    assert validate("127.0.0.1") == True

def test_validate_ip_255_255_255_255():
    assert validate("255.255.255.255") == True

def test_validate_ip_1921680011_():
    assert validate("192.168.001.1") == False

def test_validate_ip_1_2_3_1000():
    assert validate("1.2.3.1000") == False