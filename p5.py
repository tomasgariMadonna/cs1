n = int(input("Enter a number: "))

if n <= 1:
    print(n, "is not a prime number.")
else:
    divisor = 2
    is_prime = True

    while divisor <= n // 2:
        if n % divisor == 0:
            print(n, "is not a prime number.")
            print("It is divisible by", divisor)
            is_prime = False
            break  # quit as soon as a divisor is found
        divisor += 1

    if is_prime:
        print(n, "is a prime number.")