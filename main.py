class customManage:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

        if step == 0:
            raise ValueError("step cannot be zero")

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0:
            if self.current >= self.stop:
                raise StopIteration
        else:
            if self.current <= self.stop:
                raise StopIteration

        value = self.current
        self.current += self.step

        return value


if __name__ == "__main__":
    # psotive step
    obj = customManage(1, 10, 2)
    for num in obj:
        print(num)

    # negative step
    obj2 = customManage(10, 1, -2)
    print("For neg step")
    for num in obj2:
        print(num)

    # Generator
    # fibonaaci
    def fib(n):
        a, b = 0, 1
        while a < n:
            yield a
            a, b = b, a + b

    fibi = fib(10)
    print("fiboannci series")
    for num in fibi:
        print(num) # 0 1 1 2 3 5 8

    # Decorator
    def my_decorator(func):
        def wrapper():
            print("Before function call")
            func()
            print("After function call")
        return wrapper

    @my_decorator
    def say_hello():
        print("Hello")

    say_hello()

    # Factorial using recursion
    def factorial(n):
        if n < 0:
            raise ValueError("factorial is not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        return n * factorial(n - 1)

    number = 5
    print(f"factorial({number}) =", factorial(number))

    # Lambda function for addition
    add = lambda a, b: a + b
    print("add(5, 3) =", add(5, 3))

    # Sort numbers in ascending order
    numbers = [5, 2, 9, 1, 7]
    print("sorted numbers =", sorted(numbers))

    # Keep only even numbers
    even_numbers = filter(lambda number: number % 2 == 0, numbers)
    print("even numbers =", list(even_numbers))

