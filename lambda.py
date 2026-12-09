# # Task 1
# is_even = lambda x : x%2 == 0

# # Task 2
# def sum_even(n):
#     if n<= 0:
#         return 0
#     if is_even(n):
#         return n + sum_even(n-1)
#     else:
#         return sum_even(n-1)

# Task 3 : Print the output
n = int(input("Enter n:"))
#print("sum of even numbers from 1 to",n,"is:",sum_even(n))

sum_even = lambda n:0 if n<=0 else (n if n%2 == 0 else 0)+sum_even(n-1)
print(sum_even(n))



