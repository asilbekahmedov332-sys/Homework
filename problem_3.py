lst1 = []
lst2 = []
lst3 = []

def move_numbers(nums: list) -> list:
    for i in nums:
        if i > 0:
            lst1.append(i)
        elif i < 0:
            lst2.append(i)
        elif i == 0:
            lst3.append(i)
        
    return lst3+lst1+lst2


nums = [0, -1, 2, -3, 4, -5]

print(move_numbers(nums))