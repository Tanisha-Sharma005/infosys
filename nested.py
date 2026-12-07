# Nested fxn
def outer():
    msg="Hi from outer"
    def inner():
        print(msg)
    inner()

outer()

# nonlocal keyword
def outer1():
    count =0
    def inner1():
        nonlocal count 
        count +=1
        print("inner",count)
    inner1()
    print("Outer",count)

outer1()


# LEGB 
x = "global"
def outer2():
    x = "enclosing"
    def inner2():
        x = "local"
        print(x)
    inner2()
    print(x)

outer2()
print(x)