import streamlit as st
import time
from PIL import Image

# --- SAYFA AYARLARI ---
st.set_page_config(
    page_title="BetAI - Derbi Kahini",
    page_icon="⚽",
    layout="wide"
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
    
    /* Yeni eklenen alıntı stili */
    .quote-box {
        border-left: 5px solid #ffcc00;
        background-color: rgba(255, 204, 0, 0.1);
        padding: 15px;
        margin: 20px 0;
        font-style: italic;
    }
    .quote-author {
        display: block;
        text-align: right;
        font-weight: bold;
        color: #ffcc00;
        font-size: 0.9em;
    }
    </style>
    """, unsafe_allow_html=True)

# --- ARAYÜZ (Kandırmaca Kısmı) ---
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

# --- BUTON VE SÜRPRİZ ANI ---
if st.button("MAÇ SKORUNU TAHMİN ET 🎲"):
    
    # SAHTE YÜKLEME
    progress_text = "Veriler analiz ediliyor..."
    my_bar = st.progress(0, text=progress_text)

    adımlar = [
        "İcardi'nin son antrenman verileri çekiliyor...",
        "Fred'in koşu mesafeleri hesaplanıyor...",
        "Okan Buruk ve İsmail Kartal taktik analizi...",
        "Yapay zeka skoru belirliyor...",
        "KRİTİK BİLGİYE ULAŞILDI!"
    ]

    for percent_complete in range(100):
        time.sleep(0.04)
        my_bar.progress(percent_complete + 1)
        if percent_complete % 20 == 0 and (percent_complete // 20) < len(adımlar):
            my_bar.text(adımlar[percent_complete // 20])

    time.sleep(0.5)
    my_bar.empty()

    # --- BÜYÜK SÜRPRİZ BAŞLIYOR ---
    st.balloons()
    
    # Ana Başlık
    st.markdown("""
    <div style="text-align: center;">
        <h1 style='color: #ffcc00 !important; font-size: 70px; text-shadow: 2px 2px 4px #000;'>🎉 GÜÜÜÜRKAAAN! 🎉</h1>
        <h2 style='color: white;'>MAÇI BOŞVER, KRALIN DOĞUM GÜNÜ BUGÜN!</h2>
    </div>
    """, unsafe_allow_html=True)

    st.success("✅ TAHMİN SONUCU: Yeni yaşın şampiyonluk tadında geçecek!")

    # --- UZATILMIŞ VE ÖZELLEŞTİRİLMİŞ MESAJ KISMI ---
    st.markdown("""
    ### 🎙️ Maç Sonu Analizi (Doğum Günü Özel)

    Kardeşim, futbol 90 dakika ama bizim dostluğumuz uzatmalara bile gitmez, sonsuzdur. 
    Bugün senin günün ve stüdyoda senin için özel yorumlar var:

    <div class="quote-box">
        "Hayat bazen istediğini vermez, saha ağırlaşır, şartlar zorlaşır. Ama önemli olan o mücadeleyi bırakmamaktır. Gürkan kardeşim de hayat sahasında mücadelesiyle, duruşuyla 'ben buradayım' diyenlerden. Yeni yaşı, yeni bir sezon başlangıcı gibi hayırlı olsun. Gerçekler acıdır ama bu doğum günü gerçeği çok tatlı."
        <span class="quote-author">- Aykut Hoca (Yapay Zeka Versiyonu)</span>
    </div>

    <div class="quote-box">
        "Bakın, bu bir karakter meselesidir! Sahaya çıkarsın, işini yaparsın, terinin son damlasına kadar savaşırsın. Gürkan'a bakınca işte o saf, temiz ve mücadeleci karakteri görüyorum. Bu yaşta böyle bir duruş, inanılmaz! Harika bir sene seni bekliyor!"
        <span class="quote-author">- Erbatur Abi (Coşkulu Versiyonu)</span>
    </div>

    Yeni yaşında transfer tekliflerin bol olsun (iş/kariyer), sakatlık (hastalık) senden uzak dursun, asistlerin (iyiliklerin) ve gollerin (başarıların) hiç bitmesin!
    """, unsafe_allow_html=True)

    st.divider()

    # --- FOTOĞRAFLAR (Hala .jpeg olarak ayarlı) ---
    st.write("### 📸 Şampiyonluk Albümünden Kareler:")
    resim_col1, resim_col2, resim_col3 = st.columns(3)

    try:
        with resim_col1:
            img1 = Image.open("foto1.jpeg") 
            st.image(img1, use_container_width=True)
            st.caption("Dostluk Derbisi")

        with resim_col2:
            img2 = Image.open("foto2.jpeg")
            st.image(img2, use_container_width=True)
            st.caption("Efsane Anlar")

        with resim_col3:
            img3 = Image.open("foto3.jpeg")
            st.image(img3, use_container_width=True)
            st.caption("Nice Senelere")
            
    except FileNotFoundError:
        st.error("HATA: Fotoğraflar (.jpeg) bulunamadı!")

    # --- Final İmzası ---
    st.markdown("""
    <div style="text-align: center; margin-top: 30px; font-size: 1.2em;">
        Tekrardan doğum günün kutlu olsun kardeşim. İyi ki varsın! 🎂<br>
        <b style="color: #ffcc00;">- Berat -</b>
    </div>
    """, unsafe_allow_html=True)
