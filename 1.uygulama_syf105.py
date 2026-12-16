
sepet_tutari = float(input("Lütfen mevcut sepet tutarınızı giriniz: "))
kullanici_yasi = int(input("Lütfen yaşınızı giriniz: "))

kupon_kod_aktif_mi = True

indirim_onaylandi_mi = kupon_kod_aktif_mi and (kullanici_yasi >= 18 or sepet_tutari > 500)

print("\n--- Mantıksal Analiz Sonucu ---")
print(f"Kupon durumu: {kupon_kod_aktif_mi}")
print(f"Bileşik şart sağlandı mı?: {indirim_onaylandi_mi}")
print("-----------------------------------------------")

if indirim_onaylandi_mi:
    indirim_miktari = sepet_tutari * 0.10
    odenecek_tutar = sepet_tutari - indirim_miktari

    print("Tebrikler! İndirim şartlarını sağladınız.")
    print(f"Uygulanan indirim: {indirim_miktari:.2f} TL")
    print(f"Net ödenecek tutar: {odenecek_tutar:.2f} TL")

else:
    print("Maalesef kampanya şartları sağlanamadı.")
    print(f"Net ödenecek tutar: {sepet_tutari:.2f} TL")
