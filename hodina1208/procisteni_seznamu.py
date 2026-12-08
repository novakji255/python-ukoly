# odstraneni neplatnych hodnot ze seznamu cisel (odstrani zapotne hodnoty)
def filtr_primy_pristup(s):
    nove_s = []
    i = 0
    while i < len(s):
        vybrany_prvek = s[i]         #pomoci indexu (i) prectu i-tou hodnotu ze seznamu
        if vybrany_prvek >= 0:
            nove_s.append(vybrany_prvek)
        i += 1
    return nove_s

s = [3,-1,2,9,-3,-5,4,0]
print(s)

pocitadlo = 1
pocet_prvku = len(s)
while pocitadlo <= pocet_prvku:
    prvek = s.pop(0)       #ctu hodnotu na indexu 0 a zaroven ji odstranuji ze seznamu
    if prvek >= 0:
        s.append(prvek)
    pocitadlo += 1

print(s)