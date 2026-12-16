not1 = float(input("Birinci notunuzu giriniz : "))
not2 = float(input("İkinci notunuzu giriniz : "))
ortalama = (not1 + not2) / 2
if ortalama < 50:
    print(f"Ortalamanız : {ortalama} KALDINIZ !")
elif ortalama >= 50:
    print(f"Ortalamanız : {ortalama} GEÇTİNİZ !")
