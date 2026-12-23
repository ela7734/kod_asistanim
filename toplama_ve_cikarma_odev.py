islem = input("Islem giriniz: ")

if islem == "+":
    sayi1 = float(input("Birinci sayiyi giriniz: "))
    sayi2 = float(input("Ikinci sayiyi giriniz: "))
    toplam = sayi1 + sayi2
    print(toplam)

elif islem == "c":
    sayi1 = float(input("Birinci sayiyi giriniz: "))
    sayi2 = float(input("Ikinci sayiyi giriniz: "))
    fark = sayi1 - sayi2
    print(fark)

else:
    print("Hatali giris")
