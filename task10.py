def repeat(numbers, k):
    for i in range(k):    
        for num in numbers:  
            yield num

n = input().split()  
k = int(input())     
print(*repeat(n, k))
