# Nama File: eliminasi_gauss.py

def main():
    print("=== Program 1: Eliminasi Gauss ===")
    try:
        n = int(input("Masukkan jumlah variabel (n): "))
        print(f"Masukkan elemen matriks augmented {n}x{n+1} baris per baris:")
        
        # Inisialisasi matriks
        a = []
        for i in range(n):
            # Membaca input baris demi baris
            print(f"Baris ke-{i+1} (pisahkan angka dengan spasi, cth: 2 3 5):")
            row = list(map(float, input().split()))
            if len(row) != n + 1:
                print("Error: Jumlah angka dalam baris tidak sesuai.")
                return
            a.append(row)

        # 1. Eliminasi Maju (Forward Elimination)
        for i in range(n):
            if a[i][i] == 0.0:
                print("Error: Pivot nol terdeteksi.")
                return
            
            for j in range(i+1, n):
                ratio = a[j][i] / a[i][i]
                for k in range(n+1):
                    a[j][k] = a[j][k] - ratio * a[i][k]

        # 2. Substitusi Mundur (Back Substitution)
        x = [0] * n
        x[n-1] = a[n-1][n] / a[n-1][n-1]

        for i in range(n-2, -1, -1):
            sum_val = 0
            for j in range(i+1, n):
                sum_val += a[i][j] * x[j]
            x[i] = (a[i][n] - sum_val) / a[i][i]

        # Output Solusi
        print("\n--- Hasil Solusi ---")
        for i in range(n):
            print(f"Variabel X{i+1} = {x[i]:.4f}")

    except ValueError:
        print("Error: Pastikan input berupa angka.")

if __name__ == "__main__":
    main()