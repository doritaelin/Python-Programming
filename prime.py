n = int(input())
f = 0
for i in range(2, n):
    if n % i == 0:
        f = 1
        break
print("Prime" if n > 1 and f == 0 else "Not Prime")