from datetime import date
n = int(input("Введите количество заказов: "))


pizza = {}
dates = {}
maxi = 0

s = 0
count = 0

for i in range(n):
    print("Дату необходимо ввести в формате год месяц день. Пример: 2025 12 27")
    data = input("Введите через пробел дату, название пиццы и стоимости заказа: ").split()
    count += 1
    s += int(data[4])

    dat = date(int(data[0]), int(data[1]), int(data[2]))

    if dat in dates:
        dates[dat] += float(data[4])
    else:
        dates[dat] = float(data[4])

    if data[3] in pizza:
        pizza[data[3]] += 1
    else:
        pizza[data[3]] = 1

    if float(data[4]) > maxi:
        maxi = float(data[4])


pizza = dict(sorted(pizza.items(), key = lambda x: x[1], reverse=True))
dates = dict(sorted(dates.items(), key = lambda x: x[0]))

print("Пиццы")
for key, val in pizza.items():
    print(f"Пицца {key} была продана {val} раз")
print("Даты")
for key, val in dates.items():
    print(f"В дату {key} было продано {val} пицц")

print(f"Сумма максимального заказа {maxi}")
print(f"Средний чек {s/count}")
