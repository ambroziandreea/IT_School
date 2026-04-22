# and -> inseamna adevarat doar daca toate conditiile sunt adevarate
# or -> daca una din conditii este adevarata.
# not -> inverseaza valoarea
from idlelib.autocomplete import FORCE

# Instructiunea FOR
print("Salut")
print("Salut")
print("Salut")
print("Salut")
print("Salut")

for i in range(5):
    print("Salut")

# Instructiunea FOR este folosita atunci cand vrei sa repeti o actiune pentru fiecare element dintr-o colectie sau pentru un anumit numar de pasi
# FOR -> ia pe rand fiecare valoare
# Executa acelasi bloc de cod pentru fiecare valoare

# Utilitati:
# afisam mai multe valori
# parcurgem o lista
# procesam literele dintr-un text
# calcule
# repetam instructiuni de un numar fix de ori

# Sintaxa generala

# for variablia in colectie:
#     instructiune_1
#     instructiune_2
#     instructiune_3

# for -> aici incepe bucla
# variabila -> ia pe rand valorile
# in -> din/in
# colectie -> de unde luam valorile
# instructiunile din interior care trebuie sa fie indentate

for i in range(5):
    print(i)

# range(5) nu inseamna de la 1 la 5
# porneste de la 0
# se opreste inainte de 5
# practic 0, 1, 2, 3, 4

# ce esre rante()
# genereaza o secventa de numere

# 3 variante
# range(stop) - range(5)
# range(start, stop) - range (0, 5)
# range(start, stop, pas) - range(0, 5, 2)

# functia range produce o serie de numere pe care bucla noastra FOR o foloseste unul cate unul
# practic ii spunem de cate ori vrem sa se repete ceva. (si) intre ce umere vrem sa mergem

# range(stop)

for i in range(5):
    print(i)

# range(start, stop)
for i in range(2 ,6):
    print(i)

# range(start, stop, pas/step)
for i in range(0, 10, 2):
    print(i)

# Pas negativ
for i in range(10, 0, -1):
    print(i)

for i in range(10, -10, -1):
    print(i)

# rolul variabilei din FOR

# i este o variabila care primeste pe rand valorile

for numar in range(5):
    print(numar)

# aceasta variabila este creata pentru bucla FOR
# isi schimba valoarea automat
# poate fi folosita in diferite operatii( calcule, conditii, afisari etc)

# Exemplu - calcul

for i in range(5):
    print(i + 10)

for i in range(3):
    x = i *2
    print(x)

# FOR nu este folosit doar pentru afisat valori
# se foloseste ca sa execute orice instructiune de mai multe ori

for i in range(3):
    print(i)
    print("Salut")


# Putem folosi FOR si variabile deja existente - poti folosi o variabila deja definta in interiorul buclei

a = 10 # a ramane 10, fiind in afara buclei

for i in range(3): # i ia valorile 0, 1 si 2
    print(a + 1) # se afiseaza suma dintre ele

    # FOR si conditii IF
# Putem pune un if in interiorul buclei, ca sa verificam o conditie la fiecare pas
# Exemplu:
for i in range(6): # Bucla merge prin valorile 0, 1, 2, 3, 4, 5
    if i % 2 == 0: # Pentru fiecare valoare verifica daca este para
        print(i) # Doar valorile pare sunt afsate

# Cum se citeste in pseudocod
# 1. Pentru fiecare numar i de la 0 pana la 5
# 2. daca i este par
# 3. atunci afseaza 1

# FOR controleaza repetarea
# IF controleaza decizia

# FOR cu IF/ELSE
for i in range(5):
    if i < 3:
        print(f"{i} - valoare mica")
    else:
        print(f"{i} - valoare mare")

# FOR cu operatori de comparatie
# Exemplu:
for i in range(5):
    if i == 3:
        print("am gasit 3")
    print(i)

# FOr si operatori logici

for i in range(10):
    if i > 2 and i < 6:
        print(i)

for i in range(10):
    if i >= 2 and i < 6:
        print(i)
#

# RECAP
# 1. range(5) inseamna de la 0 pana la stop -1 (adica pana la 5 -1) 0, 1, 2, 3, 4 si 5 nu mai afiseaza, se opreste la 4.
# 2. Indentarea - Toate instructiunile pe care vrem sa le executam cu FOR trebuie sa fie indentate ( cu un TAB in interiorul FOR -ului)
# 3. Rolul variabilei i - i nu ramane mereu aceeasi: se schimba la fiecare pas: i este un nume dat de noi, putem folosi oricare alt nume pentru a il declara

# BREAK / CONTINUE in FOR

# 1. BREAK - opreste complet bucla
# In momentul in care Python intalneste break, iese din for si nu mai continua deloc cu restul iteratiilor
# Exemplu

# for numar in range(1, 6): # range(1, 6) -> produce 1, 2, 3, 4, 5
    # # if numar == 3: # la 1 -> se afiseaza; la 2 -> se afiseaza; la 3 -> conditia numar == 3 este adevarata/indeplinita
    #     break# se executa break; bucla se opreste imediat
    # print(numar) # 4 si 5 nu mai sunt parcurse

# 2. CONTINUE - nu se opreste bucla, doar sare peste iteratia curenta si trece la urmatoarea
# # Exemplu:

# for numar in range(1, 6): # range(1, 6) -> produce 1, 2, 3, 4, 5
#     if numar == 3: # la 1 -> afieaza: la 2 -> se afiseaza; la 3 -> se executa continue
#         continue # Python nu mai executa print(numar) pentru 3; trece la urmatoarea iteratie
#     print(numar) # 4 si 5 se afiseaza normal

# Exemplu: BREAK
for litera in "python":
    if litera == "h":
        break
    print(litera)

# Exemplu: CONTINUE
for litera in "python":
    if litera == "h":
        continue
    print(litera)

# Exercitii:
# sa se calculeze suma tuturor nr pare de la 1 la 20 (inclusiv)

suma = 0
for i in range(1, 21):
    if i % 2 == 0:
        suma = suma + i
print(suma)

suma = 0
for i in range(1, 21):
    if i % 2 == 0:
        suma += i
print(suma)

# Exercitiul 2: Sa se parcurga numere de la 1 la 30 inclusiv 30 si sa se afiseze cate numere sunt: >10 si pare

counter = 0
for i in range (1,31):
    if i >10 and i%2 ==0:
        counter = counter+1
        print(counter)

counter = 0
for i in range (1,31):
    if i >10 and i%2 ==0:
        counter = counter+1
print(counter) # total =10 numere pare intre(1,31)

# Exercitiul 3: Sa se caculeze suma numerelor de la 1 la 100 care sunt divizibile si cu 3 si cu 5
suma = 0
for i in range(1, 101):
    if i % 3 == 0 and i % 5==0:
        suma += i
        # print(i)
        # suma = suma +i
print("Suma este: ", suma)

#suma = 0
# i - 15
# suma += i
# devine suma = suma +i
# suma = 0 + 15
# suma = 15

# Exercitiu 4: Sa se parcurga numerele de la 1 la 10. Pentru fiecare numar se calculeaza: rezultat = i *3 - 2. Sa se afle cea mai mare valoare obtinuta
maxim = 0

for i in range(1, 11):
    rezultat = i * 3 - 2
    if rezultat > maxim:
        maxim = rezultat
print("Cea mai mare valoare este: ", maxim)

# Exercitiul 5: Se da un text. Pentru fiecare vocal, incrementam cu 2, iar pentru fiecare consoana cu 1 punct La final afiseaza totalul punctelor

text = "python"
puncte = 0

for litera in text:
    if litera == "a" or litera == "e" or litera == "i" or litera == "o" or litera == "u":
        puncte = puncte + 2
        # puncte += 2
    else:
        puncte = puncte + 1
print("Total puncte: ", puncte)

