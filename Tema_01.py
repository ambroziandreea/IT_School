# *******************
# Exercitiul 1
# Creeaza 3 variabile:
# nume
# varsta
# oras
# Atribuie valori si afiseaza-le fiecare pe rand cu print().

# Rezolvare exercitiul 1:

nume = "Andreea"
varsta = 38
oras = "Brasov"

print("Andreea")
print(38)
print("Brasov")
# *******************
# Exercitiul 2
# Creeaza variabilele:

# prenume = "Ana"
# an_nastere = 2002
# inaltime = 1.68

print("Ana")
print(2002)
print(1.68)

# Afiseaza valorile intr-un mod clar, ca in exemplu:
# Prenume:Ana
# An nastere: 2002
# Inaltime: 1.68

# Rezolvare exercitiul 2:
prenume = "Ana"
an_nastere = 2022
inaltime = 1.68

print("Numele meu este", prenume)
print("Sunt nascuta in", an_nastere)
print("Am o inaltime de", inaltime)

# *******************
# Exercitiul 3
# Creeaza doua variabile de tip string:
# prenume
# nume_familie
# Afiseaza numele complet folosind concatenare cu +.
# Exemplu rezultat:
# Andrei Popescu

# Rezolvare exercitiul 3:
prenume: "Andreea"
nume_familie: "Ambrozi"
print("Andreea" + "Ambrozi")

print("Andreea" " " "Ambrozi")
#print(prenume + " " + nume_familie + " ") a fost gresit
#print(prenume + " " nume_familie) gresit
#print("prenume" " " "nume_familie") gresit
#print(prenume, nume_familie)
# print(str(prenume) + str(nume_familie)) gresit
# print(prenume + " " + nume_familie)
# cred ca primul exemplu este varianta corecta, dupa alte incercari

prenume= "Andreea"
nume_familie= "Ambrozi"
print(prenume + " " + nume_familie)

# Mi-am dat seama unde am gresit: la creearea variabilelor am pus : (doua puncte) in loc de = (egal)

# *******************
# Exercitiul 4
# Creeaza variabilele:
# oras = "Timisoara"
# tara = "Romania"
# Afiseaza propozitia:
# Locuiesc in Timisoara, Romania
# Rezolva folosind print() cu virgula intre elemente.

# Rezolvare exercitiul 4:
oras = "Timisoara"
tara: "Romania"
print("Timisoara" " " "Romania")
print("Locuiesc in", "Timisoara", "Romania")
print("Locuiesc in" " " "Timisoara", "Romania")
print("Locuiesc in Timisoara, Romania")
# cred ca ultima varianta este corecta

# *******************
# Exercitiul 5
# Creeaza variabilele:
# nume = "Maria"
# varsta = 22
# Afiseaza propozitia:
# Maria are 22 ani
# Rezolva prin concatenare cu +, deci trebuie sa folosesti si str().

# Rezolvare exercitiul 5:
nume = "Maria"
varsta = 22
print("Maria are" + str(22), "ani")
print("Maria are", str(22), "ani")

# *******************
# Exercitiul 6
# Refa exercitiul 5, dar de data aceasta folosind f-string.

# Rezolvare exercitiul 6:
nume = "Maria"
varsta = 22
print(f"{nume}, {varsta}")
print(f"Maria are {varsta}")

# *******************
# Exercitiul 7
# Refa exercitiul 5, dar de data aceasta folosind .format().

# Rezolvare exercitiul 7:


# *******************
# Exercitiul 8
# Creeaza 4 variabile:
# produs = "lapte"
# pret = 8.5
# cantitate = 2
# magazin = "Lidl"
# Afiseaza o propozitie la alegere care sa contina toate aceste informatii.
# Exemplu:
# Am cumparat 2 bucati de lapte din Lidl la pretul de 8.5 lei

# Rezolvare exercitiul 8:
produs = "lapte"
pret = 8.5
cantitate = 2
magazin = "Lidl"
print("La Lidl laptele costa 8.5 doar 2 litri")
print("La Ludl laptele costa 8.5 de lei, doar 2 litri")
print(f"Cumpar {produs} de {cantitate} litri de la {magazin} la doar {pret} lei.")

# *******************
# Exercitiul 9
# Creeaza un mini-cartonas de prezentare cu:
# nume
# varsta
# oras
# ocupatie
# Afiseaza totul pe mai multe linii folosind \n.

# Rezolvare exercitiul 9:
nume = "Andreea"
varsta = 38
oras = "Brasov"
ocupatie = "Trader"
print("\nSunt\nAndreea\nIn varsta de 38 de ani\ndin orasul Brasov\nsi sunt trader")

# *******************
# Exercitiul 10
# Scrie un text pe mai multe randuri folosind triple quotes """ """.

# Rezolvare exercitiul 10:
text = """Sunt la exercitiul 10
din seria temelor
propuse de Florin"""

"""
Sunt la exercitiul 10
din seria temelor
propuse de Florin
"""
print("text")
print(text)
# Nu mi-a iesit din prima, deoarece am pus "" la textul din paranteza



# *******************
# Exercitiul 11
# Creeaza variabilele:
# zi = "luni"
# temperatura = 23.5
# Afiseaza propozitia:
# Astazi este luni si sunt 23.5 grade afara
# Fa exercitiul in 2 variante:
# cu f-string
# cu .format()

# Rezolvare exercitiul 11:


# *******************
# Exercitiul 12
# Creeaza variabile pentru 3 colegi:
# coleg1
# coleg2
# coleg3
# Afiseaza propozitia:
# In grupa mea sunt: X, Y si Z

# Rezolvare exercitiul 12:


# *******************
# Exercitiul 13
# Creeaza variabilele:
# marca = "Audi"
# model = "A4"
# an = 2007
# Afiseaza:
# Masina mea este un Audi A4 din anul 2007
# Foloseste concatenare cu +.

# Rezolvare exercitiul 13:


# *******************
# Exercitiul 14
# Creeaza 3 variabile booleene:
# are_tema
# este_prezent
# a_invatat_python
# Atribuie valori True sau False si afiseaza-le.
# Exemplu:
# Are tema: True

# Rezolvare exercitiul 14:


# *******************
# Exercitiul 15
# Creeaza urmatoarele variabile:
# nume = "Florin"
# job = None
# salariu = 5000
# Afiseaza-le pe toate si observa cum se afiseaza valoarea None.

# Rezolvare exercitiul 15:


# *******************
# Exercitiul 16
# Creeaza variabilele:
# materie1 = "Python"
# materie2 = "SQL"
# materie3 = "Testing"
# Afiseaza un “orar” pe mai multe linii folosind \n.

# Rezolvare exercitiul 16:


# *******************
# Exercitiul 17
# Creeaza variabilele:
# prenume = "Ioana"
# varsta = 19
# inaltime = 1.72
# este_elev = True
# Afiseaza toate informatiile intr-o singura propozitie, folosind f-string.

# Rezolvare exercitiul 17:


# *******************
# Exercitiul 18
# Creeaza doua variabile string:
# cuvant1 = "Hello"
# cuvant2 = "Python"
# Afiseaza:
# cele doua cuvinte separate prin spatiu
# cele doua cuvinte pe linii diferite

# Rezolvare exercitiul 18:


# *******************
# Exercitiul 19
# Creeaza variabilele:
# nume_film
# an_aparitie
# nota
# Afiseaza o propozitie de forma:
# Filmul X a aparut in anul Y si are nota Z
# Rezolva in 3 moduri:
# cu virgula in print()
# cu f-string
# cu .format()

# Rezolvare exercitiul 19:


# *******************
# Exercitiul 20
# Fa o descriere completa despre tine sau despre o persoana inventata, folosind:
# minimum 6 variabile
# cel putin un int
# cel putin un float
# cel putin un bool
# text afisat pe mai multe linii
# cel putin o propozitie cu f-string

# Rezolvare exercitiul 20:

