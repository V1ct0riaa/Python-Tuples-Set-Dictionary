set1 = {1, 2, 3, 4, 5}

set2 = set1.copy()
set2 = set(set1)
set2.update(set1)

print(set2)