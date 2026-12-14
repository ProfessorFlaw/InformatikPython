import random

liste = []
n = 10
for i in range(n):
    liste.append(random.randint(100, 999))
print(liste)

for i in range(n - 1):
    for k in range(i + 1, n):
        if liste[i] > liste[k]:
            hilf = liste[i]
            liste[i] = liste[k]
            liste[k] = hilf
print(liste)