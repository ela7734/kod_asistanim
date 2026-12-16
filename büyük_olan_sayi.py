sayi1 = int(input("Birinci sayıyı giriniz : "))
sayi2 = int(input("İkinci sayıyı giriniz : "))
if sayi1 < sayi2:
    print(f"En büyük olan sayı : {sayi2}")
elif sayi1 > sayi2:
    print(f"En büyük olan sayı : {sayi1}")
else:
    print(f"{sayi1}")
