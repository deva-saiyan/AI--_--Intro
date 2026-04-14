class Demo:
    def __init__(self, value):
        # Called when object is created
        self.value = value

    def __str__(self):
        # String representation for users
        return f"Demo object with value = {self.value}"

    def __repr__(self):
        # Official string representation (for debugging)
        return f"Demo(value={self.value})"

    def __len__(self):
        # Length of object (if value is iterable)
        if hasattr(self.value, "__len__"):
            return len(self.value)
        return 1   # if it's not iterable, return 1

    def __add__(self, other):
        # Defines + operator
        return self.value + other.value

    def __eq__(self, other):
        # Defines == operator
        return self.value == other.value
    
    def __del__(self):
        # destructor called automatically when object is deleted
        print(f"Object with value {self.value} is being deleted")


# ---------------- USAGE ----------------
if __name__ == "__main__":
    a = Demo(5)
    b = Demo(10)
    c = Demo([1, 2, 3])

    print("== INIT ==")
    print(a)        # Calls __str__
    print(repr(a))  # Calls __repr__

    print("\n== LEN ==")
    print(len(c))   # Calls __len__

    print("\n== ADD ==")
    print(a + b)    # Calls __add__

    print("\n== EQ ==")
    print(a == Demo(5))   # Calls __eq__
    print(a == b)

  


