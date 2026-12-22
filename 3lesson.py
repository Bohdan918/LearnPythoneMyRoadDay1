#Калькулятор
work = True
while work:
    question = input("Введіть дію (+, -, *, /): ")
    if question == "+" or question == "-" or question == "*" or question == "/":
        print("------------------------------------------------")
        print("Вітаю у калькуляторі")
        print("------------------------------------------------")
        num1 = float(input("Введіть перше число: "))
        num2 = float(input("Введіть друге число: "))
        if question == "+":
            print(num1 + num2)
        elif question == "-":
            print(num1 - num2)
        elif question == "*":
            print(num1 * num2)
        elif question == "/":
            if num2 != 0:
                print(num1 / num2)
            else:
                print("На нуль ділити не можна")
        else:
            print("Невірна дія")
        break
    else:
        print("Схоже ви обрали не вірну відповідь")

print("Капець ти молодець ти ввів все правильно")