sayi1 = int(input("1. sayıyı giriniz: "))
sayi2 = int(input("2. sayıyı giriniz: "))

islem = int(input("İşlem seçiniz (1-Toplama 2-Çıkarma 3-Çarpma 4-Bölme): "))

if islem == 1:
    sonuc = sayi1 + sayi2
elif islem == 2:
    sonuc = sayi1 - sayi2
elif islem == 3:
    sonuc = sayi1 * sayi2
elif islem == 4:
    sonuc = sayi1 / sayi2
else:
    sonuc = "Hatalı işlem!"

print("Sonuç:", sonuc)
