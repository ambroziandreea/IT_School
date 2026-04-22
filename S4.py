# * args - ia toate valorile date fara nume si le pune intr-un tuplu

x = "25"
y = int(x)
# print(x + 5)
print("10" + "5")
print(10 + 5)

x = "19.99"
print(type(x))
decimal = float(x)
print(type(decimal))

# Operatori aritmetici
# simboluri folosite pentru calcule matematice

# + -> adunare
# - -> scadere
# * -> inmultire
# / -> impartire
# ** -> ridicare la putere
# // -> impartire intreaga
# % > restul impartirii

# Adunare
a = 10
b = 5
suma = a + b
print(suma)

# Scadere
diferenta = a -b
print(diferenta)

# Inmultire
produs = a + b
print(produs)

# Impartire
cat = a / b
print(int(cat))

# :.2f  -> se foloseste ca sa afisam un numar zecimal cu exact 2 cifre dupa virgula
# f vine de la float
# .2 inseamna 2 zecimale

rezultat = 10/3
print(rezultat)
print(f"{rezultat:.4f}")
# Important:   :.2f nu schimba valoarea, doar modul de afisare

# Impartirea intreaga

print(10 // 3)
# pentru ca 10 impartit la 3 este 3.33333... iar // pastreaza doar partea intreaga, adica 3




# Exercitii:

# 1. Citeste de la tastatura numele utilizatorului si afiseza un mesaj : "Bun venit la curs, X"
nume = input("Bun veit la curs, ")
print(nume)

# sau
nume = input("nume: ")
print("Bun venit la curs, " + nume)

#2. Citeste de la tastatura 2 numere intregi si afiseaza suma lor

numar_1 = int(input("numar_1: "))
numar_2 = int(input("numar_2: "))
suma = numar_1 + numar_2
print(f"Suma numerelor este {suma}")

#3. Citeste de la tastatura 2 numere intregi si afiseaza suma, scaderea, inmultirea si impartirea.
suma = numar_1 + numar_2
print(f"Suma numerelor este {suma}")

diferenta = numar_1 * numar_2


