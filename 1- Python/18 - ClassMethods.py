class Bunk:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    @classmethod
    def display(cls, obj):
        print(f'name = {obj.name} , {obj.balance}')

    @staticmethod
    def view(obj):
        print(f'balance = {obj.balance} , {obj.name}')


a = Bunk('deva', 100)

# Pass the object 'a', not raw values
Bunk.display(a)  
Bunk.view(a)
