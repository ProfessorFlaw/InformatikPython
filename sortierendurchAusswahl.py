import random

liste = []
n = 10
i = 0
k = 0
min_index = 0
min = 0
for i in range(n):
    liste.append(random.randint(100,999))
print(liste)
i=0
n = 10
for i in range(0, n - 1 + 1):
    min_index = i
    for j in range(i + 1, n - 1 + 1):
       if liste[j] < liste[min_index]:
           min_index = j
    liste[i], liste[min_index] = liste[min_index], liste[i]
print(liste)