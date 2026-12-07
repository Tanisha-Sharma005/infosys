# unbounded error
n = 1
def f():
    global n
    n+=1
    print(n)

f()

# nameerror
y=5
def f1():
    y=5
f1()
print(y)

# syntax error nonlocal
def outer():
    z=5
    def inner():
        nonlocal z
        print(z)
    inner()
outer()

# syntax error global
a=2
def f2():
    global a
    print(a)
f2()
    