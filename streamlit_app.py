import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
) def hitung_pengenceran():
    print("=" * 40)
    print("   KALKULATOR PENGENCERAN LARUTAN   ")
    print("          (V1 x C1 = V2 x C2)        ")
    print("=" * 40)
    print("Masukkan nilai yang diketahui. \nKosongkan (langsung tekan Enter) pada nilai yang ingin dicari/dihitung.\n")

    # Mengambil input dari user
    v1_input = input("Masukkan Volume Pekat/Awal (V1)    : ")
    c1_input = input("Masukkan Konsentrasi Pekat (C1)     : ")
    v2_input = input("Masukkan Volume Akhir/Target (V2)  : ")
    c2_input = input("Masukkan Konsentrasi Target (C2/Cw) : ")

    # Mencari tahu variabel mana yang kosong
    inputs = {'V1': v1_input, 'C1': c1_input, 'V2': v2_input, 'C2': c2_input}
    kosong = [k for k, v in inputs.items() if v.strip() == ""]

    # Validasi: Harus ada tepat satu variabel yang kosong
    if len(kosong) != 1:
        print("\n[Error] Kamu harus mengosongkan TEPAT SATU variabel untuk dihitung!")
        return

    # Konversi input string ke float untuk yang tidak kosong
    try:
        v1 = float(v1_input) if v1_input.strip() != "" else None
        c1 = float(c1_input) if c1_input.strip() != "" else None
        v2 = float(v2_input) if v2_input.strip() != "" else None
        c2 = float(c2_input) if c2_input.strip() != "" else None
    except ValueError:
        print("\n[Error] Masukkan harus berupa angka yang valid!")
        return

    print("\n" + "-" * 40)
    print("HASIL PERHITUNGAN:")
    print("-" * 40)

    # Rumus: V1 * C1 = V2 * C2
    if v1 is None:
        v1 = (v2 * c2) / c1
        print(f"Volume Pekat yang dibutuhkan (V1) = {v1:.4f}")
        print(f"Artinya: Ambil {v1:.4f} dari larutan pekat (C1), lalu tambahkan pelarut hingga volume total menjadi {v2:.4f}.")

    elif c1 is None:
        c1 = (v2 * c2) / v1
        print(f"Konsentrasi Awal (C1) = {c1:.4f}")

    elif v2 is None:
        v2 = (v1 * c1) / c2
        v_pelarut = v2 - v1
        print(f"Volume Akhir setelah diencerkan (V2) = {v2:.4f}")
        if v_pelarut > 0:
            print(f"Artinya: Tambahkan {v_pelarut:.4f} volume pelarut ke dalam {v1} volume pekat.")
        else:
            print("[Peringatan] Volume akhir lebih kecil dari volume awal. Konsentrasi target terlalu pekat!")

    elif c2 is None:
        c2 = (v1 * c1) / v2
        print(f"Konsentrasi Akhir (C2/Cw) = {c2:.4f}")
    
    print("=" * 40)

# Menjalankan fungsi
if __name__ == "__main__":
    hitung_pengenceran()
