import os
import csv
import json
import logging

# Logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# --- 1. Pastikan folder data ada ---
folder = "data"
if not os.path.exists(folder):
    os.mkdir(folder)
    logging.info("Folder 'data' dibuat.")
else:
    logging.info("Folder 'data' sudah ada.")

# --- 2. Tulis file CSV berisi data presensi ---
csv_file = f"{folder}/presensi.csv"

try:
    with open(csv_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["nim", "nama", "hadir_uts"])
        writer.writerows([
            ["230103132", "Egie Irawan", 0],
            ["230103147", "Pradipta Pass", 1],
            ["230103199", "Always Moving", 1]
        ])
    logging.info("Data presensi berhasil ditulis ke CSV.")
except Exception as e:
    logging.error(f"Gagal menulis CSV: {e}")

# --- 3. Baca CSV dan buat ringkasan ke JSON ---
try:
    total = hadir = 0
    with open(csv_file, "r") as f:
        for row in csv.DictReader(f):
            total += 1
            hadir += int(row["hadir_uts"])

# Hitung persentase"
    persentase = (hadir / total) * 100 if total > 0 else 0
    persentase_str = f"{round(persentase, 2)}%"  # 2 angka

    ringkasan = {
        "total_mahasiswa": total,
        "hadir": hadir,
        "persentase_hadir": persentase_str
    }

    with open(f"{folder}/ringkasan.json", "w") as jf:
        json.dump(ringkasan, jf, indent=4)

    logging.info("Ringkasan berhasil disimpan ke JSON.")
except Exception as e:
    logging.error(f"Gagal membaca/menulis file: {e}")

logging.info("Proses selesai.")
