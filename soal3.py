
def hitung_ongkir(berat_kg, kota, asuransi=False):

    tarif_dasar = {
        "Jakarta": 10000,
        "jakarta": 10000,

        "Bandung": 12000,
        "bandung": 12000,

        "Surabaya": 15000,
        "surabaya": 15000,

        "Yogyakarta": 13000,
        "yogyakarta": 13000
    }

    if kota not in tarif_dasar:
        return "Kota tidak tersedia dalam daftar."

    total = tarif_dasar[kota] + (2000 * berat_kg)

    if asuransi:
        total += 3000

    return total


# Input
print("=== Program Hitung Ongkir RapidSend ===")
kota = input("Masukkan nama kota (Jakarta/Bandung/Surabaya/Yogyakarta): ")
berat = float(input("Masukkan berat paket (kg): "))
asuransi_input = input("Apakah ingin menggunakan Asuransi? (y/n): ")

if asuransi_input.lower() == "y":
    asuransi = True
else:
    asuransi = False

# pemanggilan fungsi
hasil = hitung_ongkir(berat, kota, asuransi)
print(f"Total ongkir: {hasil}")
