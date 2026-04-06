import json

def load():
    f = open("1.json", "r", encoding = "utf-8")
    
    a = json.load(f)

    for i in a["products"]:

        print(f"Название: {i['name']}")
        print(f"Цена: {i['price']}")
        print(f"Вес: {i['weight']}")
        if str(i['available']) == "True":
            print("В наличии")
        else:
            print("Нет в наличии!")
        print()

    f.close()

load()

f = open("1.json", "r", encoding = "utf-8")

b = json.load(f)

a = {"name": input("Название продукта: "),
     "price": int(input("Цена продукта: ")),
     "weight": int(input("Вес продукта: ")),
     "available": input("В наличии? (True, False): ")}

b["products"].append(a)

f = open("1.json", "w", encoding = "utf-8")

json.dump(b, f)

f.close()

print()

load()
