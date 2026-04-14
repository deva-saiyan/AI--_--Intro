class Person:
    def __init__(self, name, mark):
        self.name = name
        self.set_mark(mark)   # use setter to validate mark

    def get_person(self):
        return self.__mark
    
    def set_mark(self, mark):
        if mark >= 35:
            self.__mark = mark
        else:
            print('minimum need 35')
            self.__mark = 35
           

    def display(self):
        print(f'{self.name} , {self.__mark}')


deva = Person('deva', 34)   # invalid, will trigger message
print("Mark =", deva.get_person())
deva.display()

deva.set_mark(30)           # valid update
print("Updated Mark =", deva.get_person())
deva.display()






class Person:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark   # will use the setter automatically

    @property
    def mark(self):
        """Getter for mark"""
        return self.__mark

    @mark.setter
    def mark(self, value):
        """Setter for mark with validation"""
        if value >= 35:
            self.__mark = value
        else:
            print("minimum need 35")
            self.__mark = 35  # fallback to minimum

    def display(self):
        print(f"{self.name} , {self.__mark}")


# --- Usage ---
deva = Person("deva", 34)   # invalid, auto-corrected to 35
print("Mark =", deva.mark)  # no need to call get_person()
deva.display()

deva.mark = 53              # updating using property
print("Updated Mark =", deva.mark)
deva.display()
