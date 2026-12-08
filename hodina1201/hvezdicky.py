#program vykresluje geometricke tvary slozene ze znaku hezdicka
 
#funkce pro vykresleni ctverce
def ctverec(strana):
    radek = 0
    while radek < strana:
        print(strana * "*")
        radek += 1
 
 
print("kreslim geometricke tvary slozene ze znaku hezdicka")
 
pokracovat = True
while pokracovat:
    ctverec(5)
    odpoved = input("Chcete vykreslit dalsi geometricky tvar? (a/n) ").lower()
    if odpoved != "a":
        pokracovat = False
 
#funkce pro vykresleni obdelniku
def obdelnik(sirka, vyska):
    radek = 0
    while radek < vyska:
        print(sirka * "*")
        radek += 1
 
print("kreslim geometricke tvary slozene ze znaku hezdicka")
 
pokracovat = True
while pokracovat:
    obdelnik(3, 4)
    odpoved = input("Chcete vykreslit dalsi geometricky tvar? (a/n) ").lower()
    if odpoved != "a":
        pokracovat = False
 
 #funkce: nevyplneny obdelnik (a = sirka, b = vyska)
 
def nevyplneny_obdelnik(a, b):
    if a <= 0 or b <= 0:
        print("Delky stran musi byt kladne cislo.")
        return
 
    radek = 0
    while radek < b:
        if radek == 0 or radek == b - 1 or a == 1:
            print(a * "*")
        else:
            print("*" + (a - 2) * " " + "*")
        radek += 1
typ = input("jaky obrazec chces vykreslit?")
if typ == "c":
    ctverec(5)
elif typ == "o":
    obdelnik(3, 4)
elif typ == "on":
    nevyplneny_obdelnik(5, 4)
else:
    print("musis urcit jeden ze znamych tvaru! (c, o, on)")
 
    # C. Nevyplneny ctverec
def nevyplneny_ctverec(strana):
    radek = 0
    while radek < strana:
        if radek == 0 or radek == strana - 1 or strana == 1:
            print("*" * strana)
        else:
            print("*" + " " * (strana - 2) + "*")
        radek += 1
 
 
# E. Levy pravouhly trojuhelnik
def levy_trojuhelnik(velikost):
    radek = 1
    while radek <= velikost:
        print("*" * radek)
        radek += 1
 
 
# F. Pravy pravouhly trojuhelnik
def pravy_trojuhelnik(velikost):
    radek = 1
    while radek <= velikost:
        mezery = velikost - radek
        print(" " * mezery + "*" * radek)
        radek += 1
 
 
# G. Rovnoramenny trojuhelnik (licha zakladna: 1, 3, 5... | suda zakladna: 2, 4, 6...)
def rovnoramenny_trojuhelnik(zakladna):
    if zakladna % 2 == 1:
        hvezdicky = 1
    else:
        hvezdicky = 2
 
    while hvezdicky <= zakladna:
        mezery = (zakladna - hvezdicky) // 2
        print(" " * mezery + "*" * hvezdicky)
        hvezdicky += 2
 
 
# Doplneni hlavni smycky s "ano" a novymi tvary (cn, tpl, tpp, tr)
print("VITEJ V PROGRAMU PRO KRESLENI GEOMETRICKÝCH TVARU")
 
pokracovat = "ano"
while pokracovat == "ano":
    typ = input("Jaky obrazec chces vykreslit? (c, o, cn, on, tpl, tpp, tr) ").lower()
 
    if typ == "c":
        strana = int(input("Jak velka ma byt jeho strana? "))
        ctverec(strana)
    elif typ == "o":
        a = int(input("Zadej sirku: "))
        b = int(input("Zadej vysku: "))
        obdelnik(a, b)
    elif typ == "cn":
        strana = int(input("Jak velka ma byt jeho strana? "))
        nevyplneny_ctverec(strana)
    elif typ == "on":
        a = int(input("Zadej sirku: "))
        b = int(input("Zadej vysku: "))
        nevyplneny_obdelnik(a, b)
    elif typ == "tpl":
        velikost = int(input("Jak vysoky ma byt? "))
        levy_trojuhelnik(velikost)
    elif typ == "tpp":
        velikost = int(input("Jak vysoky ma byt? "))
        pravy_trojuhelnik(velikost)
    elif typ == "tr":
        zakladna = int(input("Jak dlouha ma byt zakladna? "))
        rovnoramenny_trojuhelnik(zakladna)
    else:
        print("Neznamy tvar.")
 
    pokracovat = input("Chces vykreslit dalsi obrazec? (ano/ne) ").lower()
 
    print("DEKUJI ZA POUZITI PROGRAMU")