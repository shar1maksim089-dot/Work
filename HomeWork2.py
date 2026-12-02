#Первая задача

day = int(input("Номер дня:"))
if day == 1:
    print("Понедельник")
elif day == 2:
    print("Вторник")
elif day == 3:
    print("Среда")
elif day == 4:
    print("Четверг")
elif day == 5:
    print("Пятница")
elif day == 6:
    print("Суббота")
elif day == 7:
    print("Воскресенье")
else: 
    print("НеТу ТоКоГо")

#Вторая Задача
month = int(input("Номер месяца: "))
if month == 1:
    print("Январь")
elif month == 2:
    print("Февраль")
elif month == 3:
    print("Март")
elif month == 4:
    print("Апрель")
elif month == 5:
    print("Май")
elif month == 6:
    print("Июнь")
elif month == 7:
    print("Июль")
elif month == 8:
    print("Август")
elif month == 9:
    print("Сентябрь")
elif month == 10:
    print("Октябрь")
elif month == 11:
    print("Ноябрь")
elif month == 12:
    print("Декабрь")
else:
    print("Такого месяца нет")
#Третья задача
num1 = int(input("Ваше Число:"))
if num1 > 0:
    print("Number is positive")
elif num1 < 0:
    print("Number is negative")
elif num1 == 0:
    print("Number is equal to zero")
#Четвёртая задача
num1 = int(input("Первое Число:"))
num2 = int(input("Второе Число:"))
if num1 == num2:
    print("Числа Равны")
elif num1 > num2:
    print(num2, num1)
elif num2 > num1:
    print(num1, num2)
