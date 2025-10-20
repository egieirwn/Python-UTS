setoran1 = int(input("Masukkan jumlah setoran pertama: "))
setoran2 = int(input("Masukkan jumlah setoran kedua: "))
setoran3 = int(input("Masukkan jumlah setoran ketiga: "))

if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Jumlah setoran harus lebih dari 0!!")
else:
    total = setoran1 + setoran2 + setoran3
    print(f"Total setoran Anda adalah: {total}")
    if total < 300000:
        print("Kategori: Rendah")
    elif total < 600000:
        print("Kategori: Sedang")
    else : print("Kategori: Tinggi") 