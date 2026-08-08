tables = [24, 50, 29]
for table in tables:
    print("Table of", table)
    for i in range(1, 11):
        print(table, "x", i, "=", table * i)
    print()