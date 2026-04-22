# *******************
# Exercitiul 1
# Creeaza 3 variabile:
# nume
# varsta
# oras
# Atribuie valori si afiseaza-le fiecare pe rand cu print().
from S3 import temperatura

# Rezolvare exercitiul 1:

nume = "Andreea"
varsta = 38
oras = "Brasov"

print("Andreea")
print(38)
print("Brasov")
# corectat
print(nume)
print(varsta)
print(oras)

# ********
# print(nume)
# ***********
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
prenume = "Andreea"
nume_familie = "Ambrozi"
print("Andreea" + "Ambrozi")

print("Andreea" " " "Ambrozi")
#print(prenume + " " + nume_familie + " ") a fost gresit
#print(prenume + " " nume_familie) gresit
#print("prenume" " " "nume_familie") gresit
#print(prenume, nume_familie)
# print(str(prenume) + str(nume_familie)) gresit
print(prenume + " " + nume_familie)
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
tara =  "Romania"
print("Timisoara" " " "Romania")
print("Locuiesc in", "Timisoara", "Romania")
print("Locuiesc in" " " "Timisoara", "Romania")
print("Locuiesc in Timisoara, Romania")
# cred ca ultima varianta este corecta
#am gresit ac am pus iar 2 puncte la variabila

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
print("La Lidl laptele costa 8.5 de lei, doar 2 litri")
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
print(f"Nume: {nume}\nvarsta: {varsta}\noras: {oras}\nocuptie: {ocupatie}")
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
# Varianta 1
zi = "luni"
temperatura = 23.5
print(f"Astazi este {zi} si sunt {temperatura} grade afara.")

# Varianta 2
zi = "luni"
temperatura = 23.5
# print("Astazi este" " " str(zi) "si sunt" str(temperatura)" " "grade afara") gresit
print("Astazi este "+str(zi)+" ""si sunt "+str(temperatura)+" ""grade afara.")

# *******************
# Exercitiul 12
# Creeaza variabile pentru 3 colegi:
# coleg1
# coleg2
# coleg3
# Afiseaza propozitia:
# In grupa mea sunt: X, Y si Z

# Rezolvare exercitiul 12:
coleg1 = "Andreea"
coleg2 = "Marius"
coleg3 = "Carmen"
print(f"In grupa mea sunt {coleg1},{coleg2} si {coleg3}")
print("In grupa mea sunt Andreea, Marius si Carmen.")
print("In grupa mea sunt "+str(coleg1),str(coleg2)+" ""si "+str(coleg3)+".")
# Nici-o greseala aici...:)) im proud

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
marca = "Audi"
model = "A4"
an = 2007
print("Masina mea este un "+str(marca)+" "+str(model)+" ""din anul "+str(an)+" "+".")
print("Masina mea este un "+str(marca)+" "+str(model)+" ""din anul "+" "+str(an)+".")
# La primul ex am scris cod in plus, drept urmare "." este cu spatiu dupa anul 2007 si am refacut.

# corectat
print("Masina mea este un " + marca + " " + model + " din anul" + str(an))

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
# are_tema = True
# este_prezent = True
# a_invatat_python = False
# Are_tema: True
# Este_prezet: True
# A_invatat_python: False
# corectat
are_tema = False
print("Are tema:", are_tema)
# *******************
# Exercitiul 15
# Creeaza urmatoarele variabile:
# nume = "Florin"
# job = None
# salariu = 5000
# Afiseaza-le pe toate si observa cum se afiseaza valoarea None.

# Rezolvare exercitiul 15:
nume = "Florin"
job = None
salariu = 5000
print("Florin are "+str(job)+" ""de "+str(salariu))
# Nu am inteles exact ce se cere la acest exercitiu, pentru ca despre None s-a vorbit chiar la finalul live-ului si foarte putin.

# corectat
nume = "Florin"
job = None
salariu = 5000
print("Nume:", nume)
print("Job:", job)
print("Salariu:", salariu)

# *******************
# Exercitiul 16
# Creeaza variabilele:
# materie1 = "Python"
# materie2 = "SQL"
# materie3 = "Testing"
# Afiseaza un “orar” pe mai multe linii folosind \n.

# Rezolvare exercitiul 16:
materie1 = "Python"
materie2 = "SQL"
materie3 = "Testing"
# print("\nPythonn\SQLn\Testing")
# gresit
print("\nPython \nSQL \nTesting")

# *******************
# Exercitiul 17
# Creeaza variabilele:
# prenume = "Ioana"
# varsta = 19
# inaltime = 1.72
# este_elev = True
# Afiseaza toate informatiile intr-o singura propozitie, folosind f-string.

# Rezolvare exercitiul 17:
prenume = "Ioana"
varsta = 19
inaltime = 1.72
este_elev = True
print(f"Sunt {prenume} si am {varsta} ani, cu o inaltime de {inaltime} si sunt elev: {este_elev}")
# Nu inteleg cum sa introduc este_elev, am reascultat live-ul si nu s-a explicat inca, sub ce forma ar trebui introdus in acest caz boolean.

# *******************
# Exercitiul 18
# Creeaza doua variabile string:
# cuvant1 = "Hello"
# cuvant2 = "Python"
# Afiseaza:
# cele doua cuvinte separate prin spatiu
# cele doua cuvinte pe linii diferite

# Rezolvare exercitiul 18:
cuvant1 = "Hello"
cuvant2 = "Python"
print("Hello Python")
print("str{cuvant1}+" "str{cuvant2}")
print(f"str{cuvant1}+ " "str{cuvant2}")
# Primele 3 gresite. Prima nu a respectat oricum cerinta 1, deci oconsder gresita.
print(cuvant1 +" "+cuvant2)
print("\nHello \nPython")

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
nume_film = "Peaky Blinders"
an_aparitie = 2013
nota = 8.7
print("Filmul",nume_film, "a aparut in anul", an_aparitie, "si are nota", nota)
print(f"Filmul {nume_film} a aparut in anul {an_aparitie} si are nota {nota}")
print("Filmul",nume_film +" a aparut in anul "+ str(an_aparitie) + " si are nota " + str(nota))
# Ultimul ex, mi-a luat cel mai mult timp, dar am reusit, pentru ca dupa fiecare comanda dadeam play sa vad daca merge pas cu pas/comanda cu comanda
print("Filmul",nume_film +" a aparut in anul",int(an_aparitie),"si are nota",int(nota))

# corectat
nume_film = "Peaky Blinders"
an_aparitie = 2013
nota = 8.7
print("Filmul {} a aparut in {} si are nota {}".format(nume_film, an_aparitie, nota))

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
nume = "Andreea"
varsta = 38
an_nastere = 1987
oras = "Brasov"
ocupatie= "Educator trading"
hobby = "gradinarit"
# Exercitiul 1
print("Numele meu este",nume," am varsta de",int(varsta),",nascuta in anul",int(an_nastere), ",iar ocupatia mea este de ",ocupatie,".","In timpul liber ma ocup de ",hobby,".")

# Exercitiul 2
nume = "Andreea"
varsta = 38
an_nastere = 1987
oras = "Brasov"
inaltime = 1.63
ocupatie= "Educator trading"
print("Numele meu este",nume," am varsta de",int(varsta),",nascuta in anul",int(an_nastere), ",iar ocupatia mea este de ",ocupatie,".","am o inaltime de ",float(inaltime))

# Exercitiul 3
nume = "Andreea"
varsta = 38
an_nastere = 1987
oras = "Brasov"
inaltime = 1.63
ocupatie= "Educator in trading"

print("\nNumele meu este",nume,"\nAm varsta de",varsta,"Nascuta in anul",an_nastere,"\nM-am mutat recent in",oras,"\nAm o inaltime de",inaltime,"\nSi sunt de profesie",ocupatie)

# Exercitiul 4
nume = "Andreea"
varsta = 38
an_nastere = 1987
oras = "Brasov"
inaltime = 1.63
ocupatie= "Educator in trading"
print(f"Numele meu este {nume}, si am varsta de {varsta}, nascuta in anul {an_nastere}, in orasul {oras} si am o inaltime de {inaltime} metri, iar ocupatia mea este de {ocupatie}.")

# Exercitiul 5

nume_andreea = True
nascuta_in_brasov = True
inaltime_pitica = False
# la 1.63 ot m-as considera pitica :)))
ocuaptie_instalator = False
este_noapte = False