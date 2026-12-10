abeceda = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]
morseovka = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
    "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
]

s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ] 
bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]

def odstran_diakritiku(text):
    vysledek = ""
    i = 0
    while i < len(text):
        znak = text[i]
        znak_velky = znak.upper()
        nalezeno = False
        j = 0
        while j < len(s_diakritikou):
            if s_diakritikou[j] == znak_velky:
                vysledek += bez_diakritiky[j]
                nalezeno = True
                break
            j += 1
        if not nalezeno:
            vysledek += znak
        i += 1
    return vysledek

def preloz_znak(hledany_znak):
    znak_velky = hledany_znak.upper()
    i = 0
    while i < len(abeceda):
        if abeceda[i] == znak_velky:
            return morseovka[i]
        i += 1
    return ""

def zakoduj_vetu(veta):
    cisty_text = odstran_diakritiku(veta)
    vysledek = ""
    i = 0
    while i < len(cisty_text):
        znak = cisty_text[i]
        if znak == " ":
            vysledek += "/"
        else:
            kod = preloz_znak(znak)
            if kod != "":
                vysledek += kod + "/"
        i += 1
    return vysledek

if __name__ == "__main__":
    vstup = input("zadej vetu: ")
    vystup = zakoduj_vetu(vstup)
    print(vystup)