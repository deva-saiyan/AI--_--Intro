a=10
b=21
d=11

try:
    c=a+b+c
    e=d
    
except :
    print('error')
else:
    print(c)
    print(e)
finally:
    print('code execute')


try:
    x = 10 / 0
except ZeroDivisionError as e:
    print("Error:", e)
finally:
    print("Execution complete")


try:
    x = int("hello")   # ValueError
    y = 10 / 0         # ZeroDivisionError
except ValueError:
    print("ValueError: invalid conversion")
except ZeroDivisionError:
    print("ZeroDivisionError: division by zero")
