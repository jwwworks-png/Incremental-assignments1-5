salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]
for row in salaries:
    for salary in row:
        print(f"${salary}", end="\t")
    print()
