import math
import re

# ==============================
# FUNGSI OPERASI DASAR
# ==============================

def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Error: Tidak bisa membagi dengan nol!")
    return a / b

def pangkat(a, b):
    return a ** b

def modulo(a, b):
    return a % b

def akar(a):
    if a < 0:
        raise ValueError("Error: Tidak bisa akar bilangan negatif!")
    return math.sqrt(a)

# ==============================
# OPERASI ILMIAH
# ==============================

def sin(x):
    return math.sin(math.radians(x))

def cos(x):
    return math.cos(math.radians(x))

def tan(x):
    return math.tan(math.radians(x))

def log10(x):
    if x <= 0:
        raise ValueError("Error: Log hanya untuk bilangan positif!")
    return math.log10(x)

def ln(x):
    if x <= 0:
        raise ValueError("Error: Ln hanya untuk bilangan positif!")
    return math.log(x)

# ==============================
# EVALUASI EKSPRESI BERANTAI
# ==============================

def evaluasi_ekspresi(expr):
    """
    Mengevaluasi ekspresi dengan precedence:
    ^ terlebih dahulu
    lalu * / %
    lalu + -
    """
    try:
        # Ganti simbol ^ menjadi **
        expr = expr.replace("^", "**")
        hasil = eval(expr)
        return hasil
    except ZeroDivisionError:
        return "Error: Pembagian dengan nol!"
    except:
        return "Error: Ekspresi tidak valid!"

# ==============================
# MENU OPERASI DASAR
# ==============================

def menu_dasar():
    print("\n=== OPERASI DASAR ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Pangkat")
    print("6. Modulo")
    print("7. Akar Kuadrat")

    pilihan = input("Pilih operasi: ")

    try:
        if pilihan == "7":
            a = float(input("Masukkan angka: "))
            print("Hasil:", akar(a))
        else:
            a = float(input("Masukkan angka pertama: "))
            b = float(input("Masukkan angka kedua: "))

            if pilihan == "1":
                print("Hasil:", tambah(a, b))
            elif pilihan == "2":
                print("Hasil:", kurang(a, b))
            elif pilihan == "3":
                print("Hasil:", kali(a, b))
            elif pilihan == "4":
                print("Hasil:", bagi(a, b))
            elif pilihan == "5":
                print("Hasil:", pangkat(a, b))
            elif pilihan == "6":
                print("Hasil:", modulo(a, b))
            else:
                print("Pilihan tidak valid!")
    except ValueError as e:
        print(e)

# ==============================
# MENU OPERASI ILMIAH
# ==============================

def menu_ilmiah():
    print("\n=== OPERASI ILMIAH ===")
    print("1. sin")
    print("2. cos")
    print("3. tan")
    print("4. log")
    print("5. ln")

    pilihan = input("Pilih operasi: ")

    try:
        x = float(input("Masukkan angka: "))

        if pilihan == "1":
            print("Hasil:", sin(x))
        elif pilihan == "2":
            print("Hasil:", cos(x))
        elif pilihan == "3":
            print("Hasil:", tan(x))
        elif pilihan == "4":
            print("Hasil:", log10(x))
        elif pilihan == "5":
            print("Hasil:", ln(x))
        else:
            print("Pilihan tidak valid!")
    except ValueError as e:
        print(e)

# ==============================
# MENU EKSPRESI BERANTAI
# ==============================

def menu_ekspresi():
    print("\n=== EKSPRESI BERANTAI ===")
    expr = input("Masukkan ekspresi: ")
    hasil = evaluasi_ekspresi(expr)
    print("Hasil:", hasil)

# ==============================
# MENU UTAMA
# ==============================

def main():
    while True:
        print("\n==============================")
        print("   KALKULATOR MULTI-FUNGSI")
        print("==============================")
        print("1. Operasi Dasar")
        print("2. Operasi Ilmiah")
        print("3. Ekspresi Berantai")
        print("4. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            menu_dasar()
        elif pilihan == "2":
            menu_ilmiah()
        elif pilihan == "3":
            menu_ekspresi()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan kalkulator!")
            break
        else:
            print("Pilihan tidak valid!")

# Jalankan program
main()