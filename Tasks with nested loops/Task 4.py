import math

print("Простые числа")
try:
    a = int(input("Введите начало диапазона: "))
    b = int(input("Введите конец диапазона: "))

except ValueError:
    print("ОШИБКА! ВВЕДЕНО НЕКОРРЕКТНОЕ ЗНАЧЕНИЕ!")

else:
    if b > a:
        print("Простые числа в данном диапазоне: ")
        for i in range (a, b + 1):
            if i == 1:
                continue
            is_prime_num = True
            for j in range (2, int(math.sqrt(i))):
                if i % j == 0:
                    is_prime_num = False
                    break
            if is_prime_num:
                print(i)


    elif 0 > a or 0 > b:
        print("Ошибка!Одно или оба числа не натуральные")

    else:
        print("Ошибка! Первое число диапазона больше или равно последнему числу диапазона")