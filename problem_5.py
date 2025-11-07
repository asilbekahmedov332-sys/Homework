import json

dictonary = {}
lst = []

with open("sales.json", "r", encoding="utf-8") as file:
    data = json.load(file)

sales = data['sales']

for sale in sales:
    if dictonary.get(sale['product']):
        dictonary[sale['product']] = dictonary.get(sale['product']) + sale['price'] * sale['quantity']
    else:
        dictonary[sale['product']] = sale['price'] * sale['quantity']
summa = 0
print("Mahsulotlar bo'yicha tushum!")
for key, value in dictonary.items():
    print(f"-{key}: {value}")
    lst.append([value, key])
    lst.sort(reverse=True)
    summa += value
print(f"Eng ko'p daromad keltirgan maxsulot: {lst[0][1]} ({lst[0][0]} so'm)")
print(f"Umumiy tushum: {summa} so'm")