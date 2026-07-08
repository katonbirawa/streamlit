import streamlit as st

# ==========================================
# 1. DEFINISI FUNGSI RUMUS BANGUN DATAR
# ==========================================

# Fungsi Hitung Luas
def luas_segitiga(a, t):
    return (a * t) / 2

def luas_persegi_panjang(p, l):
    return p * l

def luas_jajar_genjang(a, t):
    return a * t

# Fungsi Hitung Keliling
def keliling_segitiga(a, b, c):
    return a + b + c

def keliling_persegi_panjang(p, l):
    return 2 * (p + l)

def keliling_jajar_genjang(a, b):
    return 2 * (a + b)


# ==========================================
# 2. STRUKTUR DATA (DICTIONARY) OPSI RUMUS
# ==========================================

hitungLuas = {
    "Luas Segitiga": {
        "Fungsi": luas_segitiga,
        "Inputan": ['Alas', 'Tinggi']
    },
    "Luas Persegi Panjang": {
        "Fungsi": luas_persegi_panjang,
        "Inputan": ['Panjang', 'Lebar']
    },
    "Luas Jajar Genjang": {
        "Fungsi": luas_jajar_genjang,
        "Inputan": ['Alas', 'Tinggi']
    }
}

hitungKeliling = {
    "Keliling Segitiga": {
        "Fungsi": keliling_segitiga,
        "Inputan": ['Sisi A', 'Sisi B', 'Sisi C']
    },
    "Keliling Persegi Panjang": {
        "Fungsi": keliling_persegi_panjang,
        "Inputan": ['Panjang', 'Lebar']
    },
    "Keliling Jajar Genjang": {
        "Fungsi": keliling_jajar_genjang,
        "Inputan": ['Sisi A', 'Sisi B']
    }
}


# ==========================================
# 3. FUNGSI UNTUK MEMILIH OPERASI
# ==========================================

def pilih_rumus(option):
    if option == 'Hitung Luas':
        return hitungLuas
    else:
        return hitungKeliling


# ==========================================
# 4. INTERFACE / TAMPILAN STREAMLIT
# ==========================================

# Judul Aplikasi
st.title("Aplikasi Hitung Bangun Datar")

# Select Box utama untuk memilih kategori
opt = st.selectbox(
    label="Pilih operasi perhitungan",
    options=['Hitung Luas', 'Hitung Keliling']
)

# Mengambil kamus rumus berdasarkan pilihan selectbox
all_rumus = pilih_rumus(opt)

# Radio Button untuk memilih bangun datar secara horizontal
pilih_hitung = st.radio(
    label="Pilih Hitung",
    options=list(all_rumus.keys()),
    horizontal=True
)

# Input nilai dinamis (fleksibel) sesuai kebutuhan bangun datar yang dipilih
inputs = [st.number_input(label, value=0.0) for label in all_rumus[pilih_hitung]["Inputan"]]

# Tombol untuk melakukan eksekusi perhitungan dan menampilkan hasil
if st.button('Hitung'):
    hasil = all_rumus[pilih_hitung]["Fungsi"](*inputs)
    st.markdown(f'<h2 style="color:green; text-align:center;">Hasil: {hasil}</h2>', unsafe_allow_html=True)
    