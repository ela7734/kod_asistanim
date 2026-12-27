
print("ISLEM SECINIZ")
print("1- TOPLAMA")
print("2- CARPMA")
print("3- CIKARMA")
print("4- BOLME")

islem = input("Seciminiz: ")

sayi1 = float(input("Birinci sayiyi giriniz: "))
sayi2 = float(input("Ikinci sayiyi giriniz: "))

if islem == "1":
    print("Sonuc:", sayi1 + sayi2)
elif islem == "2":
    print("Sonuc:", sayi1 * sayi2)
elif islem == "3":
    print("Sonuc:", sayi1 - sayi2)
elif islem == "4":
    if sayi2 != 0:
        print("Sonuc:", sayi1 / sayi2)
    else:
        print("Sifira bolme yapilamaz.")
else:
    print("Hatali secim")
