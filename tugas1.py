def greet(nama):
    return f"halo, {nama}!"

nama = input("Masukkan nama Anda: ")
umur = int(input("Masukkan umur Anda: "))

print(f"Nama:", nama )
print(f"Umur:", umur )
print(greet(nama))
print(f"umurmu {umur} tahun")


x = int(input("Masukkan angka x: "))
print(f"Angka yang dimasukkan adalah: {x}")
if x > 0:
    print("angka positif")
elif x < 0:
    print("angka negatif")
else:
    print("angka nol")

buah = ["apel", "jeruk", "pisang"]
buah.append("mangga")

for item in buah:
    print(item)

stok = {"apel": 10, "jeruk": 5}

stok["pisang"] = 7
for key, value in stok.items():
    print(f"{key}: {value}")



text = "Python"
print(text)
print("Panjang string:", len(text))
print("Huruf pertama:", text[0])
print("Huruf terakhir:", text[-1])
print("String diulang 3 kali:", text * 3)

try:
    nilai_int = int(input("Masukkan nilai Anda: "))
    print("Nilai yang dimasukkan:", nilai_int)
    if nilai_int >= 90:
        print("Grade: A")
    elif nilai_int >= 75:
        print("Grade: B")
    else:
        print("Grade: C")
except ValueError:
    print("Nilai yang dimasukkan tidak valid.")

