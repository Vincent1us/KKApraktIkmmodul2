Belanjaan = {
    "Beras": 12000,
    "Minyak": 17000,
    "Telur": 24000,
    "Gula": 15000,
    "Kopi": 20000
}

print("Daftar belanja =")
for item in Belanjaan:
    print("- " + item)

total = sum(Belanjaan.values())
print("Total belanja = " + str(total))