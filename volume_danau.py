# Nama File: volume_danau.py

def main():
    print("=== Program 3: Estimasi Volume Danau ===")
    print("Metode: Pendekatan Geometri (Kerucut Terpancung / Slice)")
    
    try:
        luas_atas = float(input("Luas permukaan paling atas (m^2): "))
        kedalaman_max = float(input("Kedalaman maksimum (m): "))
        interval = float(input("Interval antar lapisan (m): "))

        volume_total = 0
        current_depth = 0

        print("\nMelakukan perhitungan per lapisan...")
        
        # Loop perhitungan volume per slice
        while current_depth < kedalaman_max:
            next_depth = current_depth + interval
            
            # Pastikan tidak melebihi kedalaman maksimum
            if next_depth > kedalaman_max:
                next_depth = kedalaman_max
            
            # Tinggi lapisan ini (h)
            h_layer = next_depth - current_depth
            
            if h_layer <= 0: break # Mencegah loop tak berujung jika interval 0
            
            # Estimasi luas menyusut seiring kedalaman (Model Kerucut)
            # Area = Luas_Atas * ((Sisa_Kedalaman) / Max_Depth)^2
            area_current = luas_atas * ((kedalaman_max - current_depth) / kedalaman_max)**2
            area_next = luas_atas * ((kedalaman_max - next_depth) / kedalaman_max)**2
            
            # Rumus Volume Trapesium: Rata-rata luas * tinggi
            volume_slice = ((area_current + area_next) / 2) * h_layer
            volume_total += volume_slice
            
            current_depth = next_depth

        print("\n--- Hasil Akhir ---")
        print(f"Estimasi Volume Danau: {volume_total:.2f} meter kubik")

    except ValueError:
        print("Error: Input harus berupa angka.")

if __name__ == "__main__":
    main()