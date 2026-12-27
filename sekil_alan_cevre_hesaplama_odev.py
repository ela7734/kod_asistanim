
print("SEKIL SECINIZ")
print("1. KARE")
print("2. DAIRE")

sekil = input("Seciminiz: ")

if sekil == "1":
    print("KARE SECILDI")
elif sekil == "2":
    print("DAIRE SECILDI")
else:
    print("Hatali secim")

print("ISLEM SECINIZ")
print("A. ALAN")
print("B. CEVRE")

islem = input("Seciminiz: ")

if sekil == "1":
    kenar = float(input("Kenar uzunlugunu giriniz: "))

    if islem == "A":
        print("Karenin alani:", kenar * kenar)
    elif islem == "B":
        print("Karenin cevresi:", kenar * 4)

elif sekil == "2":
    yaricap = float(input("Yaricapi giriniz: "))

    if islem == "A":
        print("Dairenin alani:", 3.14 * yaricap * yaricap)
    elif islem == "B":
        print("Dairenin cevresi:", 2 * 3.14 * yaricap)
