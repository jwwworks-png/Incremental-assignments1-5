total = 0
count = 0
inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]
for row in inventory:
    for item in row:
        print(item, end="\t")
        total += item
        if item > 20:
            count += 1
    print()
print("\nTotal Inventory =", total)
print("Products Above 20 Units =", count)
