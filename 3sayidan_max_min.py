sayi1 = int(input("1. sayıyı giriniz: "))
sayi2 = int(input("2. sayıyı giriniz: "))
sayi3 = int(input("3. sayıyı giriniz: "))

if sayi1 >= sayi2 and sayi1 >= sayi3:
    en_buyuk = sayi1
elif sayi2 >= sayi1 and sayi2 >= sayi3:
    en_buyuk = sayi2
else:
    en_buyuk = sayi3

if sayi1 <= sayi2 and sayi1 <= sayi3:
    en_kucuk = sayi1
elif sayi2 <= sayi1 and sayi2 <= sayi3:
    en_kucuk = sayi2
else:
    en_kucuk = sayi3

print("En büyük sayı:", en_buyuk)
print("En küçük sayı:", en_kucuk)
