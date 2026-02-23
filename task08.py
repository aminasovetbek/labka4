def prime(n):
    for num in range(2, n + 1):
        if all(num % i != 0 for i in range(2, num)):
            yield num
n = int(input())
for p in prime(n):
    print(p, end = " ")