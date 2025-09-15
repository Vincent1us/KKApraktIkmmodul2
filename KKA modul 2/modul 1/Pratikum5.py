usia = int(input("Masukkan usia Anda: "))

if 0 <= usia <= 13:
    print("Anda masuk pada kategori Anak")
elif 14 <= usia <= 24:
    print("Anda masuk pada kategori Remaja")
elif 25 <= usia <= 49:
    print("Anda masuk pada kategori Dewasa")
elif usia >= 50:
    print("Anda masuk pada kategori Lansia")
else:
    print("Usia tidak valid")