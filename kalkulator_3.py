class KalkulatorBilangan:
    def __init__(self):
        self.basis = {
            '1': {'nama': 'Desimal', 'base': 10},
            '2': {'nama': 'Biner', 'base': 2},
            '3': {'nama': 'Oktal', 'base': 8},
            '4': {'nama': 'Heksadesimal', 'base': 16}
        }
        
        self.digit_heks = '0123456789ABCDEF'
    
    # Validasi input sesuai basis
    def validasi_input(self, nilai, basis):
        if basis == 10:  # Desimal
            return nilai.replace('-', '').isdigit()
        elif basis == 2:  # Biner
            return all(c in '01' for c in nilai)
        elif basis == 8:  # Oktal
            return all(c in '01234567' for c in nilai)
        elif basis == 16:  # Heksadesimal
            return all(c.upper() in self.digit_heks for c in nilai)
        return False
    
    # Konversi ke Desimal (dengan langkah)
    def ke_desimal(self, nilai, basis_asal, tampil_langkah=False):
        if basis_asal == 10:
            return int(nilai)
        
        desimal = 0
        panjang = len(nilai)
        
        if tampil_langkah:
            print(f"\nLangkah konversi {nilai} (basis {basis_asal}) ke Desimal:")
        
        for i, digit in enumerate(nilai):
            # Konversi digit heksadesimal ke numerik
            if digit.upper() in self.digit_heks:
                nilai_digit = self.digit_heks.index(digit.upper())
            else:
                nilai_digit = int(digit)
            
            pangkat = panjang - i - 1
            kontribusi = nilai_digit * (basis_asal ** pangkat)
            desimal += kontribusi
            
            if tampil_langkah:
                if basis_asal == 16 and nilai_digit > 9:
                    digit_tampil = digit.upper()
                else:
                    digit_tampil = digit
                print(f"{digit_tampil} × {basis_asal}^{pangkat} = {nilai_digit} × {basis_asal**pangkat} = {kontribusi}")
        
        if tampil_langkah:
            print(f"Total = {desimal}")
        
        return desimal
    
    # Konversi Desimal ke basis lain (dengan langkah)
    def dari_desimal(self, desimal, basis_tujuan, tampil_langkah=False):
        if basis_tujuan == 10:
            return str(desimal)
        
        if tampil_langkah:
            print(f"\nLangkah konversi {desimal} (Desimal) ke basis {basis_tujuan}:")
        
        hasil = []
        angka = desimal
        langkah = []
        
        while angka > 0:
            sisa = angka % basis_tujuan
            angka_baru = angka // basis_tujuan
            
            if tampil_langkah:
                print(f"{angka} / {basis_tujuan} = {angka_baru} sisa {sisa} ↑")
            
            if basis_tujuan == 16 and sisa >= 10:
                hasil.append(self.digit_heks[sisa])
            else:
                hasil.append(str(sisa))
            
            angka = angka_baru
        
        if not hasil:  # Jika angka 0
            hasil = ['0']
        
        hasil.reverse()
        return ''.join(hasil)
    
    # Konversi antar basis dengan langkah
    def konversi_dengan_langkah(self, nilai, dari, ke):
        print(f"\n{'='*50}")
        print(f"KONVERSI: {nilai} ({self.basis[dari]['nama']}) → {self.basis[ke]['nama']}")
        print(f"{'='*50}")
        
        # Langkah 1: Konversi ke desimal
        desimal = self.ke_desimal(nilai, self.basis[dari]['base'], tampil_langkah=True)
        print(f"\nHasil antara (Desimal): {desimal}")
        
        # Langkah 2: Konversi dari desimal ke basis tujuan
        hasil = self.dari_desimal(desimal, self.basis[ke]['base'], tampil_langkah=True)
        
        print(f"\n{'='*50}")
        print(f"HASIL AKHIR: {hasil}")
        
        # Verifikasi
        verifikasi = self.ke_desimal(hasil, self.basis[ke]['base'])
        if verifikasi == desimal:
            print(f"Verifikasi: ✓ (konversi benar)")
        else:
            print(f"Verifikasi: ✗ (konversi salah)")
        
        return hasil
    
    # Operasi aritmatika non-desimal
    def tambah_basis(self, a, b, basis, tampil_langkah=True):
        # Validasi
        if not self.validasi_input(a, basis) or not self.validasi_input(b, basis):
            raise ValueError(f"Input tidak valid untuk basis {basis}")
        
        # Konversi ke desimal untuk perhitungan
        desimal_a = self.ke_desimal(a, basis)
        desimal_b = self.ke_desimal(b, basis)
        hasil_desimal = desimal_a + desimal_b
        
        # Konversi kembali ke basis asal
        hasil = self.dari_desimal(hasil_desimal, basis)
        
        if tampil_langkah:
            self.tampilkan_operasi_basis(a, b, hasil, '+', basis)
        
        return hasil
    
    def kurang_basis(self, a, b, basis, tampil_langkah=True):
        # Validasi
        if not self.validasi_input(a, basis) or not self.validasi_input(b, basis):
            raise ValueError(f"Input tidak valid untuk basis {basis}")
        
        # Konversi ke desimal untuk perhitungan
        desimal_a = self.ke_desimal(a, basis)
        desimal_b = self.ke_desimal(b, basis)
        
        if desimal_b > desimal_a:
            raise ValueError(f"Hasil pengurangan negatif tidak didukung dalam mode ini")
        
        hasil_desimal = desimal_a - desimal_b
        
        # Konversi kembali ke basis asal
        hasil = self.dari_desimal(hasil_desimal, basis)
        
        if tampil_langkah:
            self.tampilkan_operasi_basis(a, b, hasil, '-', basis)
        
        return hasil
    
    def tampilkan_operasi_basis(self, a, b, hasil, operator, basis):
        print(f"\n{'='*50}")
        if basis == 2:
            print(f"OPERASI BINER: {a} {operator} {b}")
        elif basis == 8:
            print(f"OPERASI OKTAL: {a} {operator} {b}")
        elif basis == 16:
            print(f"OPERASI HEKSADESIMAL: {a} {operator} {b}")
        print(f"{'='*50}")
        
        # Tampilkan perhitungan manual
        max_len = max(len(a), len(b), len(hasil))
        a_padded = a.rjust(max_len)
        b_padded = b.rjust(max_len)
        hasil_padded = hasil.rjust(max_len)
        
        print(f"  {a_padded}")
        print(f"{operator} {b_padded}")
        print("-" * (max_len + 2))
        print(f"  {hasil_padded}")
        
        # Tampilkan verifikasi dalam desimal
        desimal_a = self.ke_desimal(a, basis)
        desimal_b = self.ke_desimal(b, basis)
        desimal_hasil = self.ke_desimal(hasil, basis)
        
        print(f"\nVerifikasi (dalam desimal):")
        print(f"{desimal_a} {operator} {desimal_b} = {desimal_hasil}")
        
        if operator == '+':
            if desimal_hasil == desimal_a + desimal_b:
                print("Verifikasi: ✓")
        else:
            if desimal_hasil == desimal_a - desimal_b:
                print("Verifikasi: ✓")
    
    # Menu konversi basis
    def menu_konversi(self):
        print("\n" + "="*50)
        print("=== KONVERSI BASIS BILANGAN ===")
        
        # Tampilkan pilihan basis
        for key, value in self.basis.items():
            print(f"{key}. {value['nama']}")
        
        # Input basis asal
        while True:
            dari = input("\nPilih basis asal (1-4): ")
            if dari in self.basis:
                break
            print("Pilihan tidak valid!")
        
        # Input basis tujuan
        while True:
            ke = input("Pilih basis tujuan (1-4): ")
            if ke in self.basis:
                break
            print("Pilihan tidak valid!")
        
        # Input nilai
        nilai = input(f"Masukkan nilai {self.basis[dari]['nama']}: ").upper()
        
        # Validasi input
        if not self.validasi_input(nilai, self.basis[dari]['base']):
            print(f"Error: Input tidak valid untuk {self.basis[dari]['nama']}!")
            return
        
        try:
            self.konversi_dengan_langkah(nilai, dari, ke)
        except Exception as e:
            print(f"Error: {e}")
    
    # Menu operasi aritmatika
    def menu_aritmatika(self):
        print("\n" + "="*50)
        print("=== OPERASI ARITMATIKA NON-DESIMAL ===")
        print("1. Biner (Base 2)")
        print("2. Oktal (Base 8)")
        print("3. Heksadesimal (Base 16)")
        print("4. Kembali")
        
        pilih_basis = input("Pilih basis (1-4): ")
        
        if pilih_basis == '4':
            return
        
        basis_map = {'1': 2, '2': 8, '3': 16}
        if pilih_basis not in basis_map:
            print("Pilihan tidak valid!")
            return
        
        basis = basis_map[pilih_basis]
        
        print(f"\n=== OPERASI {self.basis[str(int(pilih_basis)+1)]['nama'].upper()} ===")
        print("1. Penjumlahan")
        print("2. Pengurangan")
        
        operasi = input("Pilih operasi (1-2): ")
        
        # Input nilai
        nilai1 = input(f"Masukkan bilangan pertama: ").upper()
        nilai2 = input(f"Masukkan bilangan kedua: ").upper()
        
        # Validasi
        if not self.validasi_input(nilai1, basis) or not self.validasi_input(nilai2, basis):
            print(f"Error: Input tidak valid untuk basis {basis}!")
            return
        
        try:
            if operasi == '1':
                hasil = self.tambah_basis(nilai1, nilai2, basis)
            elif operasi == '2':
                hasil = self.kurang_basis(nilai1, nilai2, basis)
            else:
                print("Operasi tidak valid!")
                return
            
            print(f"\nHasil: {hasil}")
            
        except ValueError as e:
            print(f"Error: {e}")
    
    # Menu utama
    def jalankan(self):
        while True:
            print("\n" + "="*50)
            print("=== KALKULATOR BILANGAN ===")
            print("1. Konversi Basis")
            print("2. Operasi Aritmatika Biner/Oktal/Heks")
            print("3. Keluar")
            
            pilihan = input("Pilih menu (1-3): ")
            
            if pilihan == '1':
                self.menu_konversi()
            elif pilihan == '2':
                self.menu_aritmatika()
            elif pilihan == '3':
                print("Terima kasih telah menggunakan kalkulator bilangan!")
                break
            else:
                print("Pilihan tidak valid!")

# Program utama
if __name__ == "__main__":
    kalkulator = KalkulatorBilangan()
    kalkulator.jalankan()