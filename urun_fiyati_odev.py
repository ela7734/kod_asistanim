birim = 100
adet = int(input("Kac adet urun alindi: "))

tutar = birim * adet

if adet > 10:
    indirim = tutar * 0.05
    tutar = tutar - indirim

elif adet > 5:
    indirim = tutar * 0.03
    tutar = tutar - indirim

else:
    indirim = 0

print("Indirim miktari:", indirim, "TL")
print("Satis fiyati:", tutar, "TL")
