# Nama File: tinggi_gedung.py
import math

def main():
    print("=== Program 2: Pengukuran Tinggi Gedung ===")
    try:
        # Input Parameter
        h_pengamat = float(input("Masukkan tinggi badan pengamat (m): "))
        jarak = float(input("Masukkan jarak pengamat ke gedung (m): "))
        sudut_deg = float(input("Masukkan sudut elevasi (derajat): "))

        # Konversi ke radian
        sudut_rad = math.radians(sudut_deg)
        
        # Perhitungan Rumus
        tinggi_tambahan = jarak * math.tan(sudut_rad)
        tinggi_gedung = h_pengamat + tinggi_tambahan

        # Output
        print("\n--- Hasil Pengukuran ---")
        print(f"Jarak Horizontal : {jarak} m")
        print(f"Sudut Elevasi    : {sudut_deg} derajat")
        print(f"Tinggi Total Gedung: {tinggi_gedung:.2f} meter")
        
    except ValueError:
        print("Error: Input harus berupa angka.")

if __name__ == "__main__":
    main()