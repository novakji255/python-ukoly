#seznam teplot
teploty = [2, 5,3, 7.5, 10.2, 10.2, 8.2, -5.3]

def max(seznam):
    max = seznam[0] #nejprve si myslim, ze nejvetsi je prvni prvek
    i = 1
    while i < len(seznam):
        if seznam[i] > max:
            max = seznam[i]
        i += 1
    return max

def min(seznam):
    min = seznam[0] #nejprve si myslim, ze nejmensi je prvni prvek
    i = 1
    while i < len(seznam):
        if seznam[i] < min:
            min = seznam[i]
        i += 1
    return min

print(f"Nejvetsi teplota: {max(teploty)}")
print(f"Nejmensi teplota: {min(teploty)}")