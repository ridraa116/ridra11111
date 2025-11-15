class Mobil:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        print(f"Mobil {self.merk} tahun {self.tahun}")

# Membuat object dari class Mobil
mobil1 = Mobil("Toyota", "2020")
mobil1.info()


class Mahasiswa:
    # class variable
    universitas = "Universitas Contoh"

    def __init__(self, nama, nim):
        # instance variable
        self.nama = nama
        self.nim = nim

# Membuat objek
mhs1 = Mahasiswa("Budi", "12345")

print(mhs1.nama)    

print(mhs1.nim)     # instance variable
print(mhs1.universitas)  # class variable