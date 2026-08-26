s = input().lower()
v = sum(1 for i in s if i in "aeiou")
c = sum(1 for i in s if i.isalpha() and i not in "aeiou")
print(v, c)