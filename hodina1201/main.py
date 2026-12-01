#priklad na seznam - tydenni teploty

teploty = [2, 5.3, 7.5, 10.2, 10.2, 8.2, -5.3]
teploty.append(-10)
teploty.sort()
teploty.reverse()
print(teploty)

print(teploty[0])      # 0 je prvni index (vypise prvni prvek seznamu)
print(teploty[3])

#algoritmus prumerne tydeni teploty 
soucet = 0
i = 0
while i < len(teploty):
    print(i)
    soucet += teploty[i]
    i += 1                 #promenna, ktera radi vyber prvku ze seznamu (obsahuje poradove cislo prvku seznamu)
print(soucet / len(teploty))

print(f"Teplota posledni den: {teploty[len(teploty)-1]}")
print(f"Teplota posledni den: {teploty[-1]}")

i =len(teploty)
while i > 0:
    i -= 1
    print(teploty[i])

i = -1
while i >= -len(teploty):
    print(teploty[i])
    i -= 1