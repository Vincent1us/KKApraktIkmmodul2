import math

def hitung_lingkaran(jari_jari):
    luas = math.pi * (jari_jari * jari_jari)
    keliling = 2 * math.pi * jari_jari
    return luas, keliling

# Contoh penggunaan
r = float(input("Masukkan jari-jari lingkaran: "))
luas, keliling = hitung_lingkaran(r)

print(f"Luas lingkaran     = {luas}")
print(f"Keliling lingkaran = {keliling}")