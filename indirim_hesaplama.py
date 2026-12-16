fiyat = float(input("Toplam fiyatı giriniz: "))

if fiyat > 10000:
    indirim = fiyat * 0.20
elif fiyat >= 5000:
    indirim = fiyat * 0.10
else:
    indirim = 0

son_fiyat = fiyat - indirim

print("İndirim miktarı:", indirim, "TL")
print("Ödenecek fiyat:", son_fiyat, "TL")
