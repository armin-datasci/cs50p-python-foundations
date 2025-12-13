from fuel import convert, gauge

def test_convert_half():
    assert convert('1/2') == 50
def test_convert_one_thrid():
    assert convert('1/3') == 33
def test_convert_one_fourth():    
    assert convert('1/4') == 25

def test_gauage_empty():
    assert gauge(1) == 'E'
def test_gauge_full():
    assert gauge(99) == 'F'
def test_gauage_fifty():
    assert gauge(50) == '50%'
def test_gauage_thirty_three():
    assert gauge(33) == '33%'

# This one causes an error
def test_gauage_twenty_five():
    assert gauge(25) == '25 %'