sistem_parolasi = "Fatih1453"
dogrulama_kodu = 5532
girilen_parola = input("Sistem parolasını giriniz : ")
if girilen_parola == sistem_parolasi:
    print("1. Aşama Başarılı : Parola doğrulandı.")
else:
    print("Erişim Engellendi : Hatalı Sistem Parolası!")
girilen_kod = int(input("Telefonunuza gelen 4 haneli kodu giriniz : "))
if girilen_kod == dogrulama_kodu:
    print("2. Aşama başarılı: Kimlik doğrulandı. Giriş Yapıldı")
else:
    print("Doğrulama kodu hatalı: 2. aşama kod hatası! erişim engellendi")
