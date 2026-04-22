# Functii in python - o functie este un bloc de cod reutilizabil, care executa o sarcina. Scop: scriem cod mai clar, usor de intretinut.
import turtle

# sintaxa
# def nume_functie(paramentru1, parametru2, ...):
#     bloc de cod
#     return de valoare
#
# def salut(nume):
#     print(f"Salut, {nume}")
#
# salut("Florin")

# Functii cu return
# def adunare(a, b):
#     return a + b
#
# rezultat = adunare(3, 5)
# print(rezultat)
#
# # Functii fara parametri sau return
# def afiseaza_mesaj():
#     print("functie fara parametri")
#
# afiseaza_mesaj()

# Parametri default/impliciti
# def salut(nume="user"):
#     print(f"Salut, {nume}")

# salut()
# salut("Florin")

# Domenii de vizibilitate/ scope

# Variabile:
# 1. globa - in afara functiilor
# 2. locale - in interiorul functiilor
# 3. enclosing - functii nested (imbricate)
# 4. built-in - functii/variabile predefine

x = 10 # variabila globala

# def test():
#     x = 5 # variabila locala
#     print("Local: ", x)
#
# test()
# print("Global: ", x)

# Modificare variabila globala dintr-o functie
# x = 10
#
# def modificat():
#     global x
#     x = 20
#
# print(x)
# modificat()
print(x)

# Scope enclosing (fnctii nested/imbricate)
# def functie_exterioara():
#     mesaj = "Exterior"
#
#     def functie_interioara():
#         print(mesaj)
#     functie_interioara()
# functie_exterioara()

# functii lambda (functii anonime)
# suma = lambda a, b: a + b
# print(suma(3, 4))
#
# def suma(a, b):
#     return a + b

# Enclosing scope (nonlocala)
# def exterior():
#     x = 10
#     def interior():
#         nonlocal x
#         x += 1
#         print(x)
#     interior()
# exterior()

# LEGB - [ython cauta variabile in urmaoarea ordine
# 1. Loca
# 2. Enclosing
# 3. Global
# 4. Built-in

# Exemplu LEGB

# x = "global" # global scope
#
# def functie_exterioara():
#     x = "exclosing" # enclosing scope (variabila definita in functia exterioara)
#
#     def functie_interioara():
#         x = "local" # local scope
#         print("in functia interioara: ", x) # afisam variabila locala
#     functie_interioara()
#     print("In functia exterioara: ", x) # afisam variabila din scope enclosing
# functie_exterioara()
# print("In afara functiilor: ", x) # afisam variabila global

# Exercitii:
# O functie care gaseste cel mai mare numar
#
# def cel_mai_mare_nr(a, b, c):
#     if a > b and a > c:
#         return a
#     elif b > a and b > c:
#         return b
#     else:
#         return c
# cel_mai_mare_nr(131, 10, 21)
# print("Cel mai mare numar este: ", rezultat)
#
# # o functie care verifica nr par
# def este_par(numar):
#     return numar % 2 == 0
#
# print(("este 4 par?: ", este_par(4)))
# print("este 5 par?: ", este_par(5))
#
# # Numaratoarea inversa
# def countdown(n):
#     while n >= 0:
#         print(n)
#         n -= 1
# countdown(10)

# Instructiunea return - functie care returneaza o valoare
def suma(a, b):
    suma = a + b
    return suma
rezultat = suma(1, 2)
print(rezultat)

# Return cand opreste functia

def functie():
    print("Inainte de return")
    return
    print("Dupa return")
functie()

# Fara return explicit - None
# def salut():
#     print("Salut")
# x = salut()
# print(x)
#
# # Return poate afisa valori multiple
# def test():
#     return 2, 3
# x, y = test()
# print(x, y)

# Modalitate                     # ce returneaza
# 1. return valoare              # 1. intoarce "valoare"
# 2. return                      # 2. intoarce None
# 3. nici- o instructiune        # intoarce None
# 4. return x, y, z              # intoarce tuplu (x, y, z)

# Util ca sa separi logica functiei de restul codului

# desenam un patrat/dreptunghi
# def patrat():
#     for i in range(4):
#         turtle.forward(100)
#         turtle.right(90)
# turtle.speed(1)
# patrat()
# turtle.done()

# Exercitiu - calculator salariu
# def calculeaza_salariu_net(salariu_brut):
#     impozit = salariu_brut * 0.10
#     cas = salariu_brut * 0.25
#     salariu_net = salariu_brut - impozit - cas
#     return salariu_net
#
# def afiseaza_fluturas(salariu_brut):
#     impozit = salariu_brut * 0.10
#     cas = salariu_brut * 0.25
#     salariu_net = calculeaza_salariu_net(salariu_brut)
#
#     print("Fluturas salariu")
#     print("Salariu brut:, salariu_brut ")
#     print("Impozit 10: ", impozit)
#     print("cas 25: ", cas)
#     print("Salariu net: ", salariu_net)
#
# brut = float(input("Introdu salariul brut: "))
# afiseaza_fluturas(brut)

# Exercitiu
# primeste temperatura in grade Celsius
# cpnverteste in Kelvin si Fahrenheit
# afiseaza rezultatele
# counter pentru cate conversii s-au facut - global scope
# variabila unitate pentru scope enclosin

numar_conversii = 0

def conversie_temperatura():
    # enclosing scope
    unitate = "celsius"

    celsius = float(input("Introdu temperatura in grade Celsius: "))

    def calculeaza():
        # local scope
        f = celsius * 9 / 5 + 32
        k = celsius + 273.15

        print(f"\nTemperatura introdusa: {celsius} {unitate}")
        print(f"Fahrenheit: {f}")
        print(f"Kelvin: {k}")

        global numar_conversii
        numar_conversii += 1
    calculeaza()
conversie_temperatura()
conversie_temperatura()

print(f"nr conversii efectuate: {numar_conversii}")

