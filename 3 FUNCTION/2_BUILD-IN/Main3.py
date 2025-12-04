# Function using return
def fun1():
    return "Anuarg"

# Function using print
def fun2():
    print("Tiwari")

# Call and check types
print(fun1())                               # Output: Anurag
print("Type of fun1():", type(fun1()))      # <class 'str'>

fun2()                                      # Output: Tiwari
print("Type of fun2():", type(fun2()))      # <class 'NoneType'>
