n = int(input("Enter the number of the Fibonaci series that you want to show: "))

count = 1
a= 0
b = 1

while count <= n:
    next_num = a + b
    a = b
    b = next_num
    count += 1

print("The Fibonacci number ", n, "is:", a)
