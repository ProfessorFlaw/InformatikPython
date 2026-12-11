import random

liste = []
n = 10
i = 0
k = 0
indexmin = 0
min = 0
for i in range(n):
    liste.append(random.randint(100,999))
print(liste)
i=0
n = 10
for i in range(0, n):
    indexmin = i
    for k in range(i + 1, n):
       if liste[k] < liste[indexmin]:
           indexmin = k
    #liste[i], liste[indexmin] = liste[indexmin], liste[i]
    min = liste[i]
    liste[i] = liste[indexmin]
    liste[indexmin] = min
print(liste)