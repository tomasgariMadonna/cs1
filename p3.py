#a.
n = int(input("Enter a positive integer: "))

count = 1
total = 0

while count <= n:
    total += count
    count += 1

print("The sum of the first", n, "counting numbers is:", total)


#c.
total2 = 0
num = int(input("Enter a number (999 to stop): "))

while num != 999:
    total2 += num
    num = int(input("Enter a number (999 to stop): "))

print("The sum of the numbers is:", total2)


