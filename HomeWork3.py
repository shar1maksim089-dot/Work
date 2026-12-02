#Первая задача
num1 = int(input("Перое Число:"))
num2 = int(input("Второе Число"))
for i in range(num1, num2 + 1):
    if i % 7 == 0:
        print(i)
#Вторая задача
num1 = int(input("Первое Число: "))
num2 = int(input("Второе Число: "))

print("Все числа в диапазоне:")
for i in range(num1, num2 + 1):
    print(i)
print("Все числа в убывающем порядке:")
for i in range(num2, num1 - 1, -1):
    print(i)
print("Числа что кратны 7:")
for i in range(num1, num2 + 1):
    if i % 7 == 0:
        print(i)
counti = 0
for i in range(num1, num2 + 1):
    if i % 5 == 0:
        counti += 1
print("всего количество чисел кратных 5:", counti)
#Третья задача
num1 = int(input("Перое Число:"))
num2 = int(input("Второе Число"))
for i in range(num1, num2 + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("Fizz Buzz")
    elif i % 3 ==0:
        print("Fizz")
    elif i % 5 ==0:
        print("Buzz")
    else: 
        print(i)

