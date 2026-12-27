
ay = input("Bir ay giriniz: ")

if ay == "Aralik" or ay == "Ocak" or ay == "Subat":
    print("KIS")
elif ay == "Mart" or ay == "Nisan" or ay == "Mayis":
    print("ILKBAHAR")
elif ay == "Haziran" or ay == "Temmuz" or ay == "Agustos":
    print("YAZ")
elif ay == "Eylul" or ay == "Ekim" or ay == "Kasim":
    print("SONBAHAR")
else:
    print("Hatali ay girdiniz")
