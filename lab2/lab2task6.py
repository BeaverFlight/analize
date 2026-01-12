f = open("mbox.txt", 'r')

lines = [line for line in f]
names = {}
for line in lines:
    if line[:5] == "From ":
        name = line.split()[1]
        if name in names:
            names[name] += 1
        else:
            names[name] = 1

names = list(sorted(names.items(), key = lambda x: x[1], reverse=True))
for i in names:
    print(f"Пользователь {i[0]} написал {i[1]} писем")
print(f"Чаще всех пишет {names[0][0]} он написал {names[0][1]} писем")



f.close()
