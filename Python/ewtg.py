a = int(input("Введите: "))
a1 = a // 100000
a2 = a // 10000 % 10
a3 = a // 1000 % 10
a4 = a // 100 % 10
a5 = a // 10 % 10
a6 = a % 10
count = 0
if a1 % 3 == 0:
    count += 1
if a2 % 3 == 0:
    count += 1
if a3 % 3 == 0:
    count += 1
if a4 % 3 == 0:
    count += 1
if a5 % 3 == 0:
    count += 1
if a6 % 3 == 0:
    count += 1
print(count)


