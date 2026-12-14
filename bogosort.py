import random

liste = []
n = 10
for i in range(n):
    liste.append(random.randint(100, 999))
print(liste)

durchlauf = 0
gefunden = False
while not gefunden:
    durchlauf += 1
    random.shuffle(liste)
    print(liste)
    gefunden = True
    for i in range(n-1):
        if liste[i] > liste[i+1]:
            gefunden = False
print(liste)
print("Durchläufe benötigt:", durchlauf)