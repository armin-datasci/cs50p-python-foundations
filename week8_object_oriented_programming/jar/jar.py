class Jar:
    def __init__(self, capacity=12):
        """
        Docstring for __init__
            leading underscore before an attribute by convention means the attribute is meant to be private
        :param _self: is a private attribute
        :param _capacity: is a private attribute
        """
        if capacity < 0:
            raise ValueError("Invalid number!")
        self._capacity = capacity
        self._size = 0
    
    def __str__(self):
        return "🍪" * self._size
    
    def deposit(self, n):
        if self._size + n > self._capacity:
            raise ValueError("Jar is full!")
        self._size += n
    
    def withdraw(self, n):
        if self._size - n < 0:
            raise ValueError("Cookie is already empty")
        self._size -= n
    
    @property
    def capacity(self):
        """
        Docstring for size
        public interface to access the private attribute _size
        """
        # Read-only: cannot directly set the capacity
        return self._capacity

    @property
    def size(self):
        """
        Docstring for size
        public interface to access the private attribute _size
        """
        # Read-only: cannot directly set the size
        return self._size

def main():
    jar = Jar()
    print(jar.capacity)
    print(jar.size)
    # jar.deposit(2)
    # jar.withdraw(1)
    # jar.deposit(12)

if __name__ == "__main__":
    main()