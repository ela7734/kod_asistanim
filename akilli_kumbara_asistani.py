tl_miktari = float(input("Kumbaraya eklenen TL miktarını giriniz : "))
doviz_kuru = float(input("Güncel döviz kurunu giriniz : "))
doviz_miktari = tl_miktari / doviz_kuru
print(f"Kumbaraya {tl_miktari} TL eklendi.")
print(f"toplam döviz kuru karşılığı : {doviz_miktari:.2f}")
