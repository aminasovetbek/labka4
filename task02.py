def even(n):
    for i in range(0, n + 1, 2):
        yield i
n = int(input())
first = True
for x in even(n):
    if not first:
        print(",", end = "")
    print(x, end = "")
    first = False