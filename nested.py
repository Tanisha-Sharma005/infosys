# Nested fxn
def outer():
    msg="Hi from outer"
    def inner():
        print(msg)
    inner()

outer()