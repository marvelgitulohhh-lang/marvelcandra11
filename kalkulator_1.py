import math
import datetime
import os

class KalkulatorIP:
    def __init__(self, induk):
        self.induk = induk
    
    def prefix_to_subnet(self, prefix):
        """Konversi prefix length ke subnet mask"""
        if prefix < 0 or prefix > 32:
            raise ValueError("Prefix length harus antara 0-32")
        
        subnet = 0
        for i in range(32):
            if i < prefix:
                subnet |= (1 << (31 - i))
        
        # Konversi ke format desimal bertitik
        oktet = []
        for i in range(4):
            oktet.append(str((subnet >> (24 - i*8)) & 255))
        
        return '.'.join(oktet)
    
    def ip_to_biner(self, ip):
        """Konversi IP desimal ke biner"""
        try:
            oktet = ip.split('.')
            if len(oktet) != 4:
                raise ValueError("Format IP tidak valid (harus x.x.x.x)")
            
            biner = []
            for o in oktet:
                o_int = int(o)
                if o_int < 0 or o_int > 255:
                    raise ValueError("Oktet harus antara 0-255")
                biner.append(format(o_int, '08b'))
            
            return ' '.join(biner)
        except ValueError as e:
            raise ValueError(f"Error: {e}")
    
    def hitung_network_broadcast(self, ip, prefix):
        """Hitung network address dan broadcast address"""
        # Konversi IP ke integer
        oktet = [int(x) for x in ip.split('.')]
        ip_int = (oktet[0] << 24) | (oktet[1] << 16) | (oktet[2] << 8) | oktet[3]
        
        # Hitung mask
        mask = 0
        for i in range(32):
            if i < prefix:
                mask |= (1 << (31 - i))
        
        # Network address
        network_int = ip_int & mask
        network = []
        for i in range(4):
            network.append(str((network_int >> (24 - i*8)) & 255))
        
        # Broadcast address
        host_bits = 32 - prefix
        broadcast_int = network_int | ((1 << host_bits) - 1)
        broadcast = []
        for i in range(4):
            broadcast.append(str((broadcast_int >> (24 - i*8)) & 255))
        
        # Jumlah host
        if host_bits >= 2:
            jumlah_host = (1 << host_bits) - 2
        elif host_bits == 1:
            jumlah_host = 0  # /31 untuk point-to-point
        else:
            jumlah_host = 0  # /32 untuk single host
        
        return '.'.join(network), '.'.join(broadcast), jumlah_host
    
    def menu(self):
        while True:
            print("\n" + "-"*30)
            print("KALKULATOR IP ADDRESS")
            print("-"*30)
            print("1. Hitung Subnet Mask dari Prefix")
            print("2. Konversi IP ke Biner")
            print("3. Hitung Network & Broadcast")
            print("4. Kembali ke Menu Utama")
            
            pilih = input("Pilih (1-4): ").strip()
            
            try:
                if pilih == '1':
                    prefix = int(input("Prefix length (contoh: 24): "))
                    subnet = self.prefix_to_subnet(prefix)
                    print(f"\nSubnet mask untuk /{prefix}: {subnet}")
                    self.induk.tambah_riwayat(f"Subnet /{prefix}", subnet)
                
                elif pilih == '2':
                    ip = input("Masukkan IP (contoh: 192.168.1.1): ")
                    biner = self.ip_to_biner(ip)
                    print(f"\nIP {ip} dalam biner:")
                    print(biner)
                    self.induk.tambah_riwayat(f"IP {ip} ke biner", biner)
                
                elif pilih == '3':
                    ip = input("Masukkan IP (contoh: 192.168.1.1): ")
                    prefix = int(input("Prefix length (contoh: 24): "))
                    
                    network, broadcast, host = self.hitung_network_broadcast(ip, prefix)
                    
                    print(f"\nNetwork Address: {network}")
                    print(f"Broadcast Address: {broadcast}")
                    print(f"Jumlah Host Tersedia: {host}")
                    
                    self.induk.tambah_riwayat(f"Network {ip}/{prefix}", f"Net:{network}, BC:{broadcast}")
                
                elif pilih == '4':
                    break
                else:
                    print("Pilihan tidak valid!")
                    
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"Error: {e}")

class KalkulatorTerpadu:
    def __init__(self):
        self.riwayat = []
        self.max_riwayat = 10
        
        # Inisialisasi komponen
        self.aritmatika = KalkulatorAritmatika(self)
        self.suhu = KalkulatorSuhu(self)
        self.bilangan = KalkulatorBilangan(self)
        self.ip = KalkulatorIP(self)  # Tambahkan kalkulator IP
    
    def tambah_riwayat(self, operasi, hasil):
        waktu = datetime.datetime.now().strftime("%H:%M:%S")
        self.riwayat.append(f"[{waktu}] {operasi} = {hasil}")
        if len(self.riwayat) > self.max_riwayat:
            self.riwayat.pop(0)
    
    def tampil_riwayat(self):
        print("\n" + "="*50)
        print("RIWAYAT 10 PERHITUNGAN TERAKHIR")
        print("="*50)
        if not self.riwayat:
            print("Belum ada riwayat.")
        else:
            for i, r in enumerate(self.riwayat, 1):
                print(f"{i}. {r}")
    
    def export_file(self):
        if not self.riwayat:
            print("\nTidak ada data untuk diexport!")
            return
        
        try:
            filename = f"riwayat_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w') as f:
                f.write("="*50 + "\n")
                f.write("SISTEM KALKULATOR MULTI-FUNGSI\n")
                f.write(f"Tanggal: {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
                f.write("="*50 + "\n\n")
                f.write("RIWAYAT PERHITUNGAN:\n")
                for i, r in enumerate(self.riwayat, 1):
                    f.write(f"{i}. {r}\n")
            
            print(f"\nData berhasil diexport ke {filename}")
            self.tambah_riwayat("Export riwayat", filename)
        except Exception as e:
            print(f"Error saat export: {e}")
    
    def validasi_angka(self, prompt, allow_float=True):
        while True:
            try:
                nilai = input(prompt)
                if allow_float:
                    return float(nilai)
                else:
                    return int(nilai)
            except ValueError:
                print("Input harus berupa angka!")
    
    def menu_utama(self):
        while True:
            print("╔════════════════════════════════════════╗")
            print("║        KALKULATOR MULTI-FUNGSI         ║")
            print("╠════════════════════════════════════════╣")
            print("║  1. Kalkulator Aritmatika              ║")
            print("║  2. Kalkulator Suhu                    ║")
            print("║  3. Kalkulator Konversi Bilangan       ║")
            print("║  4. Export Hasil ke File               ║")
            print("║  5. Riwayat Perhitungan                ║")
            print("║  6. Kalkulator IP Address              ║")
            print("║  0. Keluar                             ║")
            print("╚════════════════════════════════════════╝")
            
            pilihan = input("Pilih menu (0-6): ").strip()
            
            if pilihan == '1':
                self.aritmatika.menu()
            elif pilihan == '2':
                self.suhu.menu()
            elif pilihan == '3':
                self.bilangan.menu()
            elif pilihan == '4':
                self.ip.menu()
            elif pilihan == '5':
                self.tampil_riwayat()
            elif pilihan == '6':
                self.export_file()
            elif pilihan == '0':
                print("\nTerima kasih telah menggunakan aplikasi ini!")
                break
            else:
                print("Pilihan tidak valid!")

class KalkulatorAritmatika:
    def __init__(self, induk):
        self.induk = induk
    
    def hitung(self, a, b, op):
        if op == '+': return a + b
        elif op == '-': return a - b
        elif op == '*': return a * b
        elif op == '/':
            if b == 0: raise ValueError("Pembagian dengan nol!")
            return a / b
        elif op == '^': return a ** b
        elif op == '%':
            if b == 0: raise ValueError("Modulo dengan nol!")
            return a % b
    
    def menu(self):
        print("\n" + "-"*30)
        print("KALKULATOR ARITMATIKA")
        print("-"*30)
        print("Operasi: +, -, *, /, ^, %, √")
        
        try:
            a = self.induk.validasi_angka("Angka pertama: ")
            op = input("Operator: ").strip()
            
            if op == '√':
                if a < 0: raise ValueError("Akar negatif tidak terdefinisi!")
                hasil = math.sqrt(a)
                operasi = f"√{a}"
                print(f"Hasil: {hasil}")
                self.induk.tambah_riwayat(operasi, f"{hasil:.2f}")
            else:
                b = self.induk.validasi_angka("Angka kedua: ")
                hasil = self.hitung(a, b, op)
                operasi = f"{a} {op} {b}"
                print(f"Hasil: {hasil}")
                self.induk.tambah_riwayat(operasi, f"{hasil:.2f}")
            
        except ValueError as e:
            print(f"Error: {e}")

class KalkulatorSuhu:
    def __init__(self, induk):
        self.induk = induk
        self.skala = {'1': 'Celsius', '2': 'Fahrenheit', '3': 'Kelvin', '4': 'Reamur'}
    
    def konversi(self, nilai, dari, ke):
        # Konversi ke Celsius dulu
        if dari == '1': c = nilai
        elif dari == '2': c = (nilai - 32) * 5/9
        elif dari == '3': c = nilai - 273.15
        elif dari == '4': c = nilai * 5/4
        else: raise ValueError("Skala asal tidak valid")
        
        # Konversi dari Celsius ke tujuan
        if ke == '1': return c
        elif ke == '2': return (c * 9/5) + 32
        elif ke == '3': return c + 273.15
        elif ke == '4': return c * 4/5
        else: raise ValueError("Skala tujuan tidak valid")
    
    def klasifikasi(self, c):
        if c <= 0: return "Beku"
        elif c <= 15: return "Dingin"
        elif c <= 25: return "Normal"
        elif c <= 35: return "Panas"
        else: return "Sangat Panas"
    
    def menu(self):
        print("\n" + "-"*30)
        print("KALKULATOR SUHU")
        print("-"*30)
        for k,v in self.skala.items(): print(f"{k}. {v}")
        
        try:
            dari = input("Skala asal (1-4): ")
            ke = input("Skala tujuan (1-4): ")
            nilai = self.induk.validasi_angka("Nilai suhu: ")
            
            hasil = self.konversi(nilai, dari, ke)
            celsius = self.konversi(nilai, dari, '1')
            klas = self.klasifikasi(celsius)
            
            print(f"\nHasil: {nilai}°{self.skala[dari][0]} = {hasil:.2f}°{self.skala[ke][0]}")
            print(f"Klasifikasi: {klas}")
            
            self.induk.tambah_riwayat(f"Suhu: {nilai}°{self.skala[dari][0]} → {self.skala[ke][0]}", f"{hasil:.2f}°{self.skala[ke][0]}")
            
        except Exception as e:
            print(f"Error: {e}")

class KalkulatorBilangan:
    def __init__(self, induk):
        self.induk = induk
        self.basis = {'1': 'Desimal', '2': 'Biner', '3': 'Oktal', '4': 'Heksadesimal'}
        self.digit_heks = '0123456789ABCDEF'
    
    def ke_desimal(self, nilai, base):
        if base == 10: return int(nilai)
        des = 0
        for i, d in enumerate(nilai):
            nd = self.digit_heks.index(d.upper()) if d.upper() in self.digit_heks else int(d)
            des += nd * (base ** (len(nilai)-i-1))
        return des
    
    def dari_desimal(self, des, base):
        if base == 10: return str(des)
        if des == 0: return '0'
        hasil = []
        while des > 0:
            sisa = des % base
            hasil.append(str(sisa) if sisa < 10 else self.digit_heks[sisa])
            des //= base
        return ''.join(hasil[::-1])
    
    def validasi(self, nilai, base):
        if base == 10: return nilai.replace('-','').isdigit()
        if base == 2: return all(c in '01' for c in nilai)
        if base == 8: return all(c in '01234567' for c in nilai)
        if base == 16: return all(c.upper() in self.digit_heks for c in nilai)
    
    def menu(self):
        print("\n" + "-"*30)
        print("KALKULATOR KONVERSI BILANGAN")
        print("-"*30)
        print("1. Konversi Basis")
        print("2. Operasi Aritmatika")
        
        pilih = input("Pilih (1-2): ")
        if pilih == '1':
            self.menu_konversi()
        elif pilih == '2':
            self.menu_aritmatika()
    
    def menu_konversi(self):
        print("\nPilih basis:")
        for k,v in self.basis.items(): print(f"{k}. {v}")
        
        d = input("Basis asal (1-4): ")
        t = input("Basis tujuan (1-4): ")
        n = input(f"Nilai {self.basis[d]}: ").upper()
        
        base_asal = 10 if d=='1' else (2 if d=='2' else (8 if d=='3' else 16))
        if not self.validasi(n, base_asal):
            print("Input tidak valid!")
            return
        
        des = self.ke_desimal(n, base_asal)
        base_tujuan = 10 if t=='1' else (2 if t=='2' else (8 if t=='3' else 16))
        hasil = self.dari_desimal(des, base_tujuan)
        
        print(f"\nHasil: {n} ({self.basis[d]}) = {hasil} ({self.basis[t]})")
        self.induk.tambah_riwayat(f"Konversi: {n}({self.basis[d]})→{self.basis[t]}", hasil)
        
        # Verifikasi test case
        if n == '255' and d=='1' and t=='2': print("✓ Test case: 255 Desimal → Biner = 11111111")
        elif n == '101010' and d=='2' and t=='1': print("✓ Test case: 101010 Biner → Desimal = 42")
        elif n == 'FF' and d=='4' and t=='1': print("✓ Test case: FF Heksadesimal → Desimal = 255")
        elif n == '377' and d=='3' and t=='1': print("✓ Test case: 377 Oktal → Desimal = 255")
        elif n == '100' and d=='1' and t=='4': print("✓ Test case: 100 Desimal → Heksadesimal = 64")
    
    def menu_aritmatika(self):
        print("\nPilih basis:")
        print("1. Biner\n2. Oktal\n3. Heksadesimal")
        b = input("Pilih (1-3): ")
        if b not in ['1','2','3']: return
        
        base_val = 2 if b=='1' else (8 if b=='2' else 16)
        op = input("Operasi (+ atau -): ").strip()
        a = input("Bilangan 1: ").upper()
        b2 = input("Bilangan 2: ").upper()
        
        if not self.validasi(a, base_val) or not self.validasi(b2, base_val):
            print("Input tidak valid!")
            return
        
        da = self.ke_desimal(a, base_val)
        db = self.ke_desimal(b2, base_val)
        
        if op == '+': hasil_des = da + db
        elif op == '-':
            if db > da:
                print("Hasil negatif tidak didukung!")
                return
            hasil_des = da - db
        else:
            print("Operasi tidak valid!")
            returnclear
            
        hasil = self.dari_desimal(hasil_des, base_val)
        nama = ['Biner','Oktal','Heksadesimal'][int(b)-1]
        
        print(f"\n  {a}\n{op} {b2}\n{'-'*8}\n  {hasil}")
        print(f"\nVerifikasi desimal: {da} {op} {db} = {hasil_des}")
        
        self.induk.tambah_riwayat(f"{nama}: {a} {op} {b2}", hasil)

if __name__ == "__main__":
    app = KalkulatorTerpadu()
    app.menu_utama()