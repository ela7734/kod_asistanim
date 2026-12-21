print("Akıllı Güvenlik Kapısı")
rol_bilgisi = input("Rolünüzü giriniz : ")
rol_bilgisi = rol_bilgisi.lower()
if rol_bilgisi == "yönetici":
    print("Erişim izni verildi. Hoşgeldiniz Sayın Yönetici.")
elif rol_bilgisi == "personel":
    guvenlik_derecesi = int(input("Güvenlik Derecenizi Giriniz : "))
    if guvenlik_derecesi >= 3:
        print("Erişim izni verildi. Laboratuvar alanına geçebilirsiniz.")
    else: 
        print("Erişim engellendi. Yetersiz güvenlik derecesi.")
else:
    print("Hatalı rol tanımlaması! Güvenlik protokolü devreye girdi.")
