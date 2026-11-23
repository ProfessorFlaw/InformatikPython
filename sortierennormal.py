import random

liste = []
sortierteListe = []
hilf = 0
j = 0
i = 0
for i in range(7):
    liste.append(random.randint(100,999))
print(liste)
i = 1
while i <= 6:
    hilf = liste[i]
    j = i
    while j > 0 and liste[j-1] > hilf:
        liste[j] = liste[j-1]
        j -=1
    liste[j] = hilf
    i += 1
    print(liste)
print(liste)