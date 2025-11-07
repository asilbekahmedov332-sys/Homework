new=list()
lst = []


def sorted_by_price(products: list) -> list:
    for i in range(len(products)):
        products[i] = list(products[i])
        new.append(products[i])

    for i in range(len(new)):
        lst.append(int(new[i][1]))

    lst.sort(reverse=True)

    print(lst)

products = [
    ('Olma', '12000', '50'),
    ('Banan', '8000', '100'),
    ('Gilos', '15000', '70'),
    ('Apelsin', '9000', '80'),
    ('Anor', '30000', '20'),
    ('Uzum', '20000', '40'),
    ('Tarvuz', '25000', '15'),
    ('Shaftoli', '18000', '60'),
    ('Qovun', '40000', '25'),
    ('Qulupnay', '35000', '10')
]

print(sorted_by_price(products))