ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]
total = 0
for row in ratings:
    for rating in row:
        print(rating, end=" ")
        total += rating
    print()
print("\nTotal Rating =", total)
