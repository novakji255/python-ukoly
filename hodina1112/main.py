# Výpočet celkové výměry (v m2) bytu

#definice funkce pro výpočet obsahu obdelníku
def obsah_obdelniku(a, b):
    if a <= 0 or b <= 0:
        return None
    obsah = a * b
    return obsah

#hlavní tělo programu

print("Výpočet celkové výměry bytu")
print("***************************")

poocet_mistnosti = int(input("Zadejte počet místností: "))
mistnost = 1      #číslo místnosti
celkova_vyměra <= 0
while mistnost <= pocet_mistnosti:
    print(f"Zadej rozměry {mistnost}. místnosti")
    strana_a = int(input("Zadej délku strany a (v m): "))
    strana_b = int(input("Zadej délku strany b (v m): "))
    obsah = obsah_obdelniku(strana_a, strana_b)
    if obsah != None:
        #přičtení obsahu místnosti k celkové výměře
        celkova_vyměra += obsah
        mistnost += 1
else:
    print("Zadané rozměry nejsou platné.")
print(f"Celková výměra bytu je: {celkova_vyměra} m2.")