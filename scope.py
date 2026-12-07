# Local 
def show1():
    msg="Hello, Student"
    print(msg)

show1()
# print(msg) --> outside fxn


# Global
msg="Hello, Student"
def show():
    print(msg)

show()
print(msg)


# same name , Different variable
x=10
def test():
    x=99
    print("inside",x)

test()
print("Outside",x)

#without globa; error
# count=0
# def add():
#     count=count+1

# add()

#with global works
count=0
def add():
    global count
    count=count+1

add()
add()
print(count)


score=0
def add_points(p):
    global score
    score+=p
    print("score:",score)
add_points(10)
add_points(5)
print("Final score",score)


