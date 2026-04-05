# Program Sistem Diagnosa Penyakit (Rule-Based)

print("=== Sistem Diagnosa Penyakit ===")
print("Jawab pertanyaan berikut dengan ya / tidak")
print()

# Input gejala
demam = input("Apakah Anda mengalami demam ringan atau tinggi? (ringan/tinggi/tidak): ")
pilek = input("Apakah Anda mengalami pilek? (ya/tidak): ")
batuk = input("Apakah Anda mengalami batuk? (ya/tidak): ")
sesak_napas = input("Apakah Anda mengalami sesak napas? (ya/tidak): ")
sakit_kepala = input("Apakah Anda mengalami sakit kepala? (ya/tidak): ")
nyeri_otot = input("Apakah Anda mengalami nyeri otot? (ya/tidak): ")

print()
print("Memproses diagnosa...")
print()

# Aturan (Rule-Based)

# R1
if demam == "ringan" and pilek == "ya" and batuk == "ya":
    diagnosa = "Flu"

# R2
elif demam == "tinggi" and batuk == "ya" and sesak_napas == "ya":
    diagnosa = "COVID"

# R3
elif demam == "tinggi" and sakit_kepala == "ya" and nyeri_otot == "ya":
    diagnosa = "COVID"

# R4
elif demam == "tinggi" and pilek == "tidak" and batuk == "tidak" and sesak_napas == "tidak":
    diagnosa = "Demam biasa"

# R5
else:
    diagnosa = "Perlu pemeriksaan lebih lanjut"

# Output hasil
print("Hasil diagnosa:", diagnosa)
