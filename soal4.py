def jadwal_hari():
    jadwal = [
        {"hari": "Senin", "mapel": "Pemrograman Python, MTK, IPA"},
        {"hari": "Selasa", "mapel": "Jaringan Komputer, Bahasa Indonesia"},
        {"hari": "Rabu", "mapel": "PBO, PKN"},
        {"hari": "Kamis", "mapel": "Algoritma, Seni Budaya"},
        {"hari": "Jumat", "mapel": "Bahasa Inggris, Ekonomi"},
        {"hari": "Sabtu", "mapel": "Olahraga, Prakarya"},
    ]

    # input
    hari_input = input("Masukkan nama hari: ").capitalize()

    found = False
    for item in jadwal:
        if item["hari"] == hari_input:
            print(f"Sekarang adalah hari {item['hari']}")
            print(f"Jadwal pelajaran: {item['mapel']}")
            found = True
            break

    if not found:
        print("Hari tidak ditemukan dalam jadwal.")

jadwal_hari()
