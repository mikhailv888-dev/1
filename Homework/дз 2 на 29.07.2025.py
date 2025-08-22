a = int(input("Введите трёхзначное число: "))
b = a // 10
c = b // 10 # первое число
d = b % 10 # второе число
e = a % 10 # третье число
if c == 7 or d == 7 or e == 7:
    print("yes")
elif c == 5 or d == 5 or e == 5:
    print("yes")
else:
    print("on")
