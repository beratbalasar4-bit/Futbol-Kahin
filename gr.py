import streamlit as st
import time
from PIL import Image

# --- SAYFA AYARLARI ---
st.set_page_config(
    page_title="BetAI - Derbi Kahini",
    page_icon="⚽",
    layout="wide"  # Fotoğraflar sığsın diye geniş ekran yaptık
)

# --- CSS (Yeşil/Siyah İddaa Teması) ---
st.markdown("""
    <style>
    .stApp { background-color: #1e1e1e; color: white; }
    h1 { color: #00ff88 !important; }
    .stSelectbox label { color: #00ff88; font-weight: bold; }
    .stButton>button {
        background-color: #00ff88; color: black; font-weight: bold;
        border-radius: 5px; height: 50px; width: 100%; font-size: 20px;
    }
    .stButton>button:hover { background-color: #00cc6a; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- ARAYÜZ (Gürkan'ı Kandıran Kısım) ---
st.title("⚽ BetAI: Süper Lig Kahini v3.0")
st.markdown("Yapay Zeka destekli, %98 başarı oranlı derbi tahmin sistemi.")
st.divider()

col1, col2 = st.columns(2)
with col1:
    st.info("Ev Sahibi")
    st.write("🦁 GALATASARAY")
with col2:
    st.error("Deplasman")
    st.write("🐤 FENERBAHÇE")

mac_secimi = st.selectbox(
    "Analiz Edilecek Maçı Seçin:",
    ["Galatasaray - Fenerbahçe (Derbi Özel)", "Beşiktaş - Trabzonspor", "El Clasico"]
)

st.write("⚠️ *Sistem, son 10 yılın derbi istatistiklerini tarıyor...*")
st.divider()

# --- BUTON VE SÜRPRİZ ---
if st.button("MAÇ SKORUNU TAHMİN ET 🎲"):
    
    # SAHTE YÜKLEME EKRANI
    progress_text = "Veriler analiz ediliyor..."
    my_bar = st.progress(0, text=progress_text)

    adımlar = [
        "İcardi'nin son antrenman verileri çekiliyor...",
        "Fred'in koşu mesafeleri hesaplanıyor...",
        "Muslera ve Livakovic refleks analizi...",
        "Yapay zeka skoru belirliyor...",
        "SONUÇ HAZIRLANIYOR!"
    ]

    for percent_complete in range(100):
        time.sleep(0.04)
        my_bar.progress(percent_complete + 1)
        if percent_complete % 20 == 0 and (percent_complete // 20) < len(adımlar):
            my_bar.text(adımlar[percent_complete // 20])

    time.sleep(0.5)
    my_bar.empty() # Çubuğu temizle

    # --- SÜRPRİZ ANI ---
    st.balloons() # Konfetiler
    
    st.markdown("""
    <div style="text-align: center;">
        <h1 style='color: #ffcc00 !important; font-size: 60px;'>🎉 GÜÜÜÜRKAAAN! 🎉</h1>
        <h2 style='color: white;'>MAÇI BOŞVER, İYİ Kİ DOĞDUN KRAL!</h2>
    </div>
    """, unsafe_allow_html=True)

    # 3 FOTOĞRAFI YAN YANA GÖSTERME
    st.success("✅ TAHMİN SONUCU: Yeni yaşın bu fotoğraflardaki kadar efsane geçecek!")
    
    resim_col1, resim_col2, resim_col3 = st.columns(3)

    try:
        with resim_col1:
            img1 = Image.open("foto1.jpg")
            st.image(img1, use_container_width=True)
            st.caption("Dostluk Level: 100")

        with resim_col2:
            img2 = Image.open("foto2.jpg")
            st.image(img2, use_container_width=True)
            st.caption("Efsane Anılar")

        with resim_col3:
            img3 = Image.open("foto3.jpg")
            st.image(img3, use_container_width=True)
            st.caption("Nice Senelere")
            
    except FileNotFoundError:
        st.error("Fotoğraflar bulunamadı! İsimlerini foto1.jpg, foto2.jpg, foto3.jpg yaptığından emin ol.")

    st.write("""
    ---
    ### Doğum Günün Kutlu Olsun Kardeşim! 🎂
    Futbol bahane, maksat yüzünü güldürmekti.
    Nice mutlu, sağlıklı ve birlikte nice anılara...
    
    **- Berat**
    """)
