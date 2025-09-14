#example 1

# Taking one integer input from user
n = int(input("Enter a number: "))  # input() returns string, so we wrap it with int() to convert
print("You entered:", n)            # simple print statement

#example 2

# Input: 3 5 7
a, b, c = map(int, input("Enter 3 numbers: ").split())
print("Sum is:", a + b + c)

#example 3
# Input: 10 20 30 40
arr = list(map(int, input("Enter list elements: ").split()))
print("Array:", arr)

#example 4
# Let's say we want to take N integers one by one
n = int(input("Enter number of elements: "))
arr = []

for _ in range(n):
    num = int(input())
    arr.append(num)

print("Final list:", arr)
