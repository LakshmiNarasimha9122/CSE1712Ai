a = [[1, 2, 3], [4, 5, 6]]

t = [[a[j][i] for j in range(2)] for i in range(3)]

for row in t:
    print(row)
