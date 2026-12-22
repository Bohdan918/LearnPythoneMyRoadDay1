#1
age = int(input("Введіть свій вік: "))
if age >= 18:
    print("Доступ дозволено")
else:
    print("Доступ заборонено")
#2
password = input("Введіть пароль: ")
if password == "admin123":
    print("Вхіди виконано")
else:
    print("Невірний пароль")
#3
num = float(input("Введіть число: "))
if num > 0:
    print("Додатне число")
elif num < 0:
    print("Від'ємне число")
else:
    print("Нуль")
#4
traffic = int(input("Введіть швидкість (мб/с): "))
if traffic >= 1000:
    print("Гігабітний тариф")
elif traffic >= 0:
    print("Мегабітний тариф")
else:
    print("Ви точно маєте інтернет?")
#5
status = input("Введіть статус (online/offline): ")
if status == "online":
    print("Сервер в мережі")
elif status == "offline":
    print("Сервер не в мережі")
else:
    print("Ви впевнені що написали вірно?")
#6 трішки вдосконалив
signal = float(input("Введіть рівень сигналу: "))
if signal >= 0:
    print("Сигнал додатній та надто хороший потрібен майстер")
elif signal >= -7:
    print("Сигнал хороший")
elif signal >= -14:
    print("Сигнал ідеальний")
elif signal >= -18:
    print("Сигнал все ще ідеальний")
elif signal >= -23:
    print("Сигнал нормальний")
elif signal >= -27:
    print("Сигнал поганий")
else:
    print("У вас точно є сигнал?")
