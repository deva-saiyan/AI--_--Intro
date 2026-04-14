def my_decorator(func):
    def wrapper():
        print("Before the function runs...")
        func()
        print("After the function runs...")
    return wrapper

@my_decorator   # applying decorator
def say_hello():
    print("Hello, World!")

def fact_code(fun):
    def wrapper(*args, **kwargs):
        print('is a code of execution factorial')
        print('start')
        result = fun(*args, **kwargs)   # call original function with args
        print('result:', result)
        return result
    return wrapper


@fact_code
def mathi(n):   # accept parameter
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact


# Call with an argument
mathi(5)
