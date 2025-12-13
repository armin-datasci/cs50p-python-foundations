from jar import Jar

def test_init_capacity():
    jar = Jar()
    assert jar.capacity == 12

def test_init_size():
    jar = Jar()
    assert jar.size == 0

def test_deposit():
    jar = Jar()
    jar.deposit(10)
    assert jar.size == 10

def test_withdraw():
    jar = Jar()
    jar.deposit(10)
    jar.withdraw(10)
    assert jar.size == 0

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"