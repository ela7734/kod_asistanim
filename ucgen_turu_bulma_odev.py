
kenar1 = float(input("1. kenari giriniz: "))
kenar2 = float(input("2. kenari giriniz: "))
kenar3 = float(input("3. kenari giriniz: "))

if kenar1 <= 0 or kenar2 <= 0 or kenar3 <= 0:
    print("Yanlis deger girildi.")

elif kenar1 == kenar2 == kenar3:
    print("Eskenar ucgen")

elif kenar1 == kenar2 or kenar1 == kenar3 or kenar2 == kenar3:
    print("Ikizkenar ucgen")

else:
    print("Cesitkenar ucgen")
