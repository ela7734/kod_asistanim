adet = int(input("Urun adedini giriniz: "))
fiyat = float(input("Birim fiyatini giriniz: "))

toplam = adet * fiyat

print(f"Toplam fiyat: {toplam} TL")

if toplam > 1000:
    cevap = input("Emin misiniz (e/h): ")

    if cevap == "e":
        print("Satis islemi tamamlandi.")
    else:
        print("Satis iptal edilmistir.")

else:
    print("Satis islemi tamamlandi.")
