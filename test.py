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