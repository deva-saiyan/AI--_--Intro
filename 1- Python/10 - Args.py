def add (*args):
    a=0
    for i in args:
        a += i
    return a
    
print(add(1,3,4,5,6,7,3,2,9))

def demo_args(*args):
    print("Args:", args)

demo_args(1, 2, 3, "hello")
# Output: Args: (1, 2, 3, 'hello')


def demo_kwargs(**kwargs):
    print("Kwargs:", kwargs)

demo_kwargs(name="Deva", age=23, country="India")
# Output: Kwargs: {'name': 'Deva', 'age': 23, 'country': 'India'}


def mix_demo(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)

mix_demo(1, 2, 3, name="Deva", age=23)
# Output:
# Args: (1, 2, 3)
# Kwargs: {'name': 'Deva', 'age': 23}
