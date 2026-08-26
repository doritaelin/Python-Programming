def p(n):
    for i in range(2, n):
        if n % i == 0:
            return False
    return n > 1

print("Prime" if p(int(input())) else "Not Prime")