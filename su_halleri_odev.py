sicaklik = float(input("Sicaklik degerini giriniz: "))

if sicaklik <= 0:
    print("Su kati haldedir.")

elif sicaklik < 100:
    print("Su sivi haldedir.")

else:
    print("Su gaz halindedir.")
