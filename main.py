a = float(input("Первое число"))
b = float(input("Второе число"))
g = input("Что сделать?")

if g == "+":
    print(a + b)
elif g == "-":
    print(a - b)
elif g == "*":
    print(a * b)
elif g == "/":
     if b == 0:
          print("Ошибка: Деление на ноль невозможно")
     else:
          print(a / b)
elif g == "**":
    print(a ** b)
elif g == "%":
    if b == 0:
        print("Ошибка:Остатка от нуля нету")
    else:
        print(a % b)
elif g == "//":
    if b == 0:
        print("Ошибка: Деление на ноль невозможно")
    else:
        print(a // b)
else:
    print("Что ты черт возьми напечатал") 