import streamlit as st
import numpy as np
# import matplotlib.pyplot as plt

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Modul Kimia Interaktif: Titrasi Asam-Basa",
    page_icon="🧪",
    layout="wide"
)

# ==========================================
# JUDUL & DESKRIPSI MODUL
# ==========================================
st.title("🧪 Modul Ajar Interaktif: Titrasi Asam-Basa")
st.markdown(
    "Selamat datang di modul pembelajaran kimia digital. Pelajari konsep netralisasi, "
    "eksplorasi kurva titrasi secara langsung, dan uji pemahamanmu melalui kuis interaktif."
)
st.divider()

# ==========================================
# NAVIGASI TAB MATERI, SIMULASI, & KUIS
# ==========================================
tab_teori, tab_simulasi, tab_kuis = st.tabs([
    "📖 1. Konsep Dasar",
    "🔬 2. Simulasi Kurva Titrasi",
    "📝 3. Kuis Evaluasi"
])

# ------------------------------------------
# TAB 1: KONSEP DASAR & RUMUS KIMIA (LATEX)
# ------------------------------------------
with tab_teori:
    st.header("Prinsip Dasar Titrasi Asam Kuat oleh Basa Kuat")
    st.write(
        "Titrasi asam-basa adalah metode analisis kuantitatif untuk menentukan konsentrasi "
        "suatu larutan asam atau basa menggunakan larutan standar yang telah diketahui konsentrasinya."
    )

    st.subheader("Persamaan Reaksi Netralisasi")
    st.write("Contoh reaksi antara Asam Klorida (HCl) dan Natrium Hidroksida (NaOH):")
    st.latex(r"\text{HCl}(aq) + \text{NaOH}(aq) \longrightarrow \text{NaCl}(aq) + \text{H}_2\text{O}(l)")

    st.subheader("Rumus Perhitungan pH")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("**1. Sebelum Titik Ekivalen**\n\nAsam berlebih menentukan pH larutan:")
        st.latex(r"[\text{H}^+] = \frac{n_{\text{asam sisa}}}{V_{\text{total}}}")
        st.latex(r"\text{pH} = -\log[\text{H}^+]")

    with col2:
        st.success("**2. Pada Titik Ekivalen**\n\nMol asam tepat habis bereaksi dengan mol basa:")
        st.latex(r"M_a \times V_a \times a = M_b \times V_b \times b")
        st.latex(r"\text{pH} = 7.00 \quad (\text{pada } 25^\circ\text{C})")

    with col3:
        st.warning("**3. Setelah Titik Ekivalen**\n\nBasa berlebih menentukan pH larutan:")
        st.latex(r"[\text{OH}^-] = \frac{n_{\text{basa sisa}}}{V_{\text{total}}}")
        st.latex(r"\text{pH} = 14 - (-\log[\text{OH}^-])")

# ------------------------------------------
# TAB 2: SIMULASI INTERAKTIF KURVA TITRASI
# ------------------------------------------
with tab_simulasi:
    st.header("Laboratorium Virtual: Kurva Titrasi HCl dengan NaOH")
    st.write("Ubah parameter di bawah ini untuk mengamati perubahan titik ekivalen dan bentuk kurva pH.")

    # Panel Kontrol Parameter
    col_kontrol, col_grafik = st.columns([1, 2])

    with col_kontrol:
        st.subheader("⚙️ Parameter Percobaan")
        m_asam = st.slider(
            "Konsentrasi Asam HCl (M)",
            min_value=0.05, max_value=0.50, value=0.10, step=0.05
        )
        v_asam = st.slider(
            "Volume Awal HCl (mL)",
            min_value=10.0, max_value=50.0, value=25.0, step=5.0
        )
        m_basa = st.slider(
            "Konsentrasi Titran NaOH (M)",
            min_value=0.05, max_value=0.50, value=0.10, step=0.05
        )
        v_basa_uji = st.slider(
            "Volume NaOH Ditambahkan (mL)",
            min_value=0.0, max_value=60.0, value=15.0, step=0.5
        )

        # Fungsi menghitung pH pada volume basa tertentu
        def hitung_ph(v_b):
            mol_h = m_asam * v_asam
            mol_oh = m_basa * v_b
            v_tot = v_asam + v_b

            if np.isclose(mol_h, mol_oh, atol=1e-6):
                return 7.0
            elif mol_h > mol_oh:
                kons_h = (mol_h - mol_oh) / v_tot
                return -np.log10(kons_h)
            else:
                kons_oh = (mol_oh - mol_h) / v_tot
                poh = -np.log10(kons_oh)
                return 14.0 - poh

        # Hitung metrik saat ini
        ph_saat_ini = hitung_ph(v_basa_uji)
        v_ekivalen = (m_asam * v_asam) / m_basa

        st.divider()
        st.metric(label="pH Larutan Saat Ini", value=f"{ph_saat_ini:.2f}")
        st.metric(label="Volume Titik Ekivalen", value=f"{v_ekivalen:.2f} mL")

        # Indikator warna fenolftalein (PP)
        if ph_saat_ini < 8.2:
            st.info("💧 Warna Indikator PP: **Tidak Berwarna (Bening)**")
        else:
            st.error("🌸 Warna Indikator PP: **Merah Muda (Pink)**")

    # with col_grafik:
    #     try:
    #         # Generate data kurva dari 0 sampai 60 mL
    #         vol_basa_arr = np.linspace(0, 60, 500)
    #         ph_arr = [hitung_ph(v) for v in vol_basa_arr]

    #         fig, ax = plt.subplots(figsize=(8, 5))
    #         ax.plot(vol_basa_arr, ph_arr, color="#0D9488", linewidth=2.5, label="Kurva Titrasi")

    #         # Garis bantu titik ekivalen
    #         ax.axvline(x=v_ekivalen, color="#94A3B8", linestyle="--", label=f"Titik Ekivalen ({v_ekivalen:.1f} mL)")
    #         ax.axhline(y=7.0, color="#CBD5E1", linestyle=":")

    #         # Titik posisi volume uji pengguna saat ini
    #         ax.scatter([v_basa_uji], [ph_saat_ini], color="#FF4B4B", s=100, zorder=5, label="Posisi Saat Ini")

    #         ax.set_title("Grafik Perubahan pH terhadap Volume Penambahan NaOH", fontsize=12, fontweight="bold")
    #         ax.set_xlabel("Volume NaOH Ditambahkan (mL)", fontsize=10)
    #         ax.set_ylabel("pH Larutan", fontsize=10)
    #         ax.set_ylim(0, 14)
    #         ax.set_xlim(0, 60)
    #         ax.grid(True, alpha=0.3)
    #         ax.legend(loc="lower right")

    #         st.pyplot(fig)
    #     except Exception as e:
    #         st.error(f"Terjadi kesalahan saat menggambar grafik: {e}")

# ------------------------------------------
# TAB 3: KUIS INTERAKTIF & PEMBAHASAN
# ------------------------------------------
with tab_kuis:
    st.header("Uji Pemahaman Konsep")

    st.subheader("Soal 1")
    jawaban_1 = st.radio(
        "Sebanyak 20 mL larutan HCl 0,1 M dititrasi dengan larutan NaOH 0,1 M. "
        "Berapakah volume NaOH yang diperlukan untuk mencapai titik ekivalen?",
        options=[
            "10 mL",
            "20 mL",
            "30 mL",
            "40 mL"
        ],
        index=None
    )

    if jawaban_1:
        if jawaban_1 == "20 mL":
            st.success("✅ **Benar!** Karena konsentrasi dan valensi HCl serta NaOH sama (0,1 M), maka volume yang dibutuhkan sama yaitu 20 mL.")
        else:
            st.error("❌ **Kurang tepat.** Gunakan rumus pengenceran/netralisasi: $M_a \\times V_a = M_b \\times V_b$.")

    st.divider()

    st.subheader("Soal 2")
    jawaban_2 = st.number_input(
        "Berapakah nilai pH tepat pada titik ekivalen untuk titrasi asam kuat dengan basa kuat pada suhu 25°C?",
        min_value=0.0, max_value=14.0, value=0.0, step=0.5
    )

    if st.button("Periksa Jawaban Soal 2"):
        if np.isclose(jawaban_2, 7.0):
            st.success("✅ **Tepat sekali!** Garam yang terbentuk (NaCl) bersifat netral sehingga pH = 7,0.")
        else:
            st.warning("⚠️ Belum tepat. Ingat kembali sifat garam hasil reaksi asam kuat dan basa kuat.")

    with st.expander("💡 Lihat Pembahasan Lengkap"):
        st.write(
            "1. **Soal 1:** $0,1\\text{ M} \\times 20\\text{ mL} = 0,1\\text{ M} \\times V_b \\Rightarrow V_b = 20\\text{ mL}$.\n"
            "2. **Soal 2:** Asam kuat + Basa kuat menghasilkan garam netral dan air, sehingga $[\\text{H}^+] = [\\text{OH}^-] = 10^{-7}\\text{ M}$ (pH = 7)."
        )
