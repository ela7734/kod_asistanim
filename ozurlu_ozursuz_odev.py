ozurlu = int(input("Ozurlu devamsizlik gununu giriniz: "))
ozursuz = int(input("Ozursuz devamsizlik gununu giriniz: "))

toplam = ozurlu + ozursuz

if ozursuz >= 10 or toplam >= 30:
    print("Kaldi")
else:
    print("Gecti")
