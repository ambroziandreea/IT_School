# # Conditionale - if/elif-else
# # O conditie este o expresie care poate fii adevarata (True) sau (False).
# # Pe baza ei, putem decide daca anumite blocuri de cod se vor executa sau nu.
# from encodings.palmos import decoding_table
#
# # if conditie:
#     # asta e sitaxa - spatiul de dupa este intendarea
#     # codul se executa doar daca conditia este True
# # elif alta conditie:
#     # codul se executa daca prima conditie nu a fost True, dar aceasta este
# # else:
# #     alfel, orice altceva
#     # codul se executa daca nici una dintre conditiile de mai sus, nu a fost adevarata sau indeplinita.
#
# # Exemplu:
# varsta = 18
#
# if varsta >= 18:
#     print("Ai voie sa votezi")
# else:
#     print("Esti prea tanar sa votezi")
#
# # Python foloseste identare pentru a stii ce cod apartine blocului if/else etc. Nu folosim acolade ca in alte limbaje.
#
# x = 11
# if x > 10:
#     print("Mai mare")
# print("Final")
#
#
# # Operatori de compartie
#
# # 1. == -> egal cu
# # a = 5
# # b = 3
# # a == b -> False
#
# # 2. != -> diferit de
# # a != b -> True
#
# #3. . -> mai mare decat
# # a > b -> True
#
# # 4. a < b -> mai mic decat
# # a < b -> False
#
# # 5. >= -> mai mare sau egal
# #  a >= b -> False
#
# # 6. <= mai mic sau egal
# # a <= b -> False
#
#
# # Exemplu1:
# x = 5
#
# if x == 5:
#     print("x este egal cu 5")
#
# # Exemplu2:
#
# if x != 10:
#     print("x Nu este egal cu 10")
#
# # Exemplu3: Mai mare decat ->
# temperatura = 30
# if temperatura > 25:
#     print("afara este cald")
#
# # Exemplul 4: - Mai mic decat <
# elevi = 18
#
# if elevi < 20:
#     print("Clasa este mica")
#
# # Exemplul 5: mai mare sau egal >=
# varsta = 18
#
# if varsta >= 18:
#     print("Ai voie sa votezi")
#
# # Exemplul 6: mai mic sau ega;
# pret = 99
# if pret <= 100:
#     print("Produsul este ieftin")
#
#
# #  Operatori logici
#
# # 1. AND -> ambele conditii trebuie sa fie True / Adevarate
# # 2. OR -> cel putin una din conditii
# # 3. NOT -> inverseaza valoarea - True -> False
#
# # 1. AND
# varsta = 20
# nationalitate = "roman"
#
# if varsta > 18 and nationalitate == "roman":
#     print("Poti vota in Romania")
# else:
#     print("Nu poti vota in Romania")
#
# varsta = 20
# nationalitate = "romani"
# if varsta > 18 and nationalitate == "roman":
#     print("Poti vota in Romania")
# else:
#     print("Nu poti vota in Romania")
#
# # 2. OR
# zi = "sambata"
#
# if zi == "sambata" or zi == "duminica":
#     print("este weekend")
#
#
# # 3. NOT
# ploua = False
#
# if not ploua:
#     print("Vremea este frumoasa")
#
# ploua = True
# if ploua:
#     print("Vremea este frumoasa")
#
# # if not ex: x -> aceasta este o veridicare de tip "falsy", practic Python o sa interpreteze valoarea lui "x" in contextul de adevar sau fals
# # if x: verifica daca "x" este adevarat (Truthy)
# # if not x: verifica x daca este false (falsy)
#
#
# # Ce valori sunt considerate falsy in Python
# # Toate vor face ca not x sa fie True, adica sa execute codul din interiorul if:
# """
# 1. None
# 2. False
# 3.0 (orice numar0)
# 4.'' -> sir gol
# 5. [] -> lista goala
# 6. {} -> dictionar gol
# 7. set() -> set gol
# 8. () -> tuplu gol
#
# 5, 6, 7, 8 -> colectii de date
# """
#
# # Exemple concrete
# x = 0
# if not x:
#     print("Este zero")
#
# x = ''
# if not x:
#     print("String gol")
#
#     x = [1, 2, 3]
# if not x:
#     print("Lista este goala") # Nu se va afisa in cod, pentru ca lista cintine elemente
#
# # Alte modalitati de a scrie if
#
# # 1. if pe o singura linie
# x = 3
# if x % 2 ==0: print("Numar par")
#
# x = 3
# if x % 2 !=0: print("Numar impar")
#
# # 2. if ternar(pe o singura linie - inlocuieste if/else)
#
# x = 7
# rezultat = "Par" if x % 2 == 0 else "Impar"
# print(rezultat)
#
# if x % 2 == 0:
#     rezultat = "Par"
# else:
#     rezultat = "Impar"
# print(rezultat)
#
#
# # 3. if cu in ( verificare apartenenta)
# litera = 'b'
# if litera in "aeiou":
#     print('Este vocala')
# else:
#     print("Este consoana")
#
# # 4. if cu bool() (conditie implicita)
# nume = "Maria"
#
# if nume:
#     print("Ai introdus un nume")
#
# # 5. if comparativ cu mai multe valori
# x = 7
#
# if 5 < x < 10:
#     print("x este intre 5 si 10")
#
#
# # Nested if - if in interiorul altui if- folosit pentru mai multe niveluri de verificare
# varsta = int(input("Introdu varsta ta: "))
#
# if varsta >=18:
#     print("esti adult")
#
#     if varsta >= 65:
#         print("Esti pensionar")
#     else:
#         print("Inca muncesti")
#
# else:
#     print("Esti minor")
#
# Exercitiul 1: Introdu un numar de la tastatura sau introdu un numar de la tastatura

# numar = int(input("Introdu numar: "))
# if numar % 2 == 0:
#     print("Par")
# else:
#     print("Impar")

# Exercitiul 2:
# Afiseaza daca un numar introdu este pozitiv, negativ sau zero.

# numar_1 = int(input("Valoare: "))
# if numar_1 == 0:
#     print("Este zero")
# elif numar_1 > 0:
#     print("Pozitiv")
# else:
#     print("Negativ")

# Exercitiul 3: Verifica daca un un numar introdus de la tastatura este intre 1 si 100 inclusiv
# numar_2 = int(input("Introdu un numar: "))
# if numar_2 > 1 and numar_2  <= 100:
#     print("In interval")
# else:
#     print("Inafara intervalului")

# if 1 < numar_2 <= 100:
#     print("In interval")
# else:
#     print("Inafara intervalului")

# Exercitiul 4: Daca temperatura este sub 0 - ger. Intre 0 si 15 frig. Intre 16 - 25 lacut si peste 25 cald.
temperatura = int(input("Mentioneaza temperatura de afara: "))

if temperatura < 0:
    print("Ger")
elif temperatura >= 0 and temperatura <= 15:
    print("Frig")
elif temperatura >= 16 and temperatura<= 25:
    print("Placut")
elif temperatura > 25:
    print("Cald")
else:
    print("De ce?")