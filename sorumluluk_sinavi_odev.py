notu = int(input("Notunuzu giriniz: "))

if notu < 50:
    sorumluluk = int(input("Sorumluluk sinavi notunuzu giriniz: "))

    if sorumluluk < 50:
        print("Basarisiz oldunuz.")
    else:
        print("Basarili oldunuz.")
else:
    print("Gectiniz.")
