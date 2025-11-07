dictonary = {}

lst = []

def get_top_user(data: list[tuple[str, int]]) -> str:
    for name, score in data:
        if name not in dictonary:
            dictonary[name] = score
        else:
            dictonary[name] += score
        
    for name, scores in dictonary.items():
        lst.append([scores, name])

    lst.sort(reverse=True)


    return f"{lst[0][1]}"


data = [
    ("user1", 50),
    ("user2", 60),
    ("user1", 40),
    ("user3", 30)
]

print(get_top_user(data))