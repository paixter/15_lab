f = open("en-ru.txt", encoding = "utf-8")

a = []
for i in f:
    i = i.replace("\n", "")
    a.append(i.split(" - "))

d = dict()
for i in a:
    for j in i[1].split(", "):
        if j in d:
            d[j].append(i[0])
        else:
            d[j] = [i[0]]

a = []
for i in d.items():
    a.append(i)
a = sorted(a, key = lambda x: x[0])

f = open("ru-en.txt", "w", encoding = "utf-8")

for i in a:
    x = str(i[1]).replace("[", "").replace("]", "").replace("'","")
    print(f"{i[0]} - {x}", file = f)
    
f.close()
