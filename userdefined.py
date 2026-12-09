# Define a custom exception class
class customError(Exception):
    def __init__(self,message):
        self.message = message
        super().__init__(self.message)

# Example function that raise the custom exception
def check_value(x):
    if x<0:
        raise customError("Number should be non-negative.")
    elif x>100:
        raise customError("Number is too large.")
    return x

# Example usage of the function that raise the custom exception
try:
    num = int(input("Enter a number (0-100):"))
    result = check_value(num)
    print("Valid number entered:",result)
except customError as ce:
    print("CustomError occured:",ce.message)
except ValueError:
    print("Invalid input. Please enter a valid number.")