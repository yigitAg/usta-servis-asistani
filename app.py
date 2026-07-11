import streamlit as st
import google.generativeai as genai
from PIL import Image


# 1. Gemini API Ayarı (Ücretsiz anahtarını buraya yazıyorsun)
GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=GOOGLE_API_KEY)

# Sayfa ayarlarını mobil uyumlu yapalım
st.set_page_config(page_title="Usta Asistanı", page_icon="📺", layout="centered")

# Başlık ve Duygusal Not :)
st.title("📺 Usta Servis Asistanı")
st.caption("Canım babamın doğum günü kutlu olsun! İşlerinde kolaylıklar dilerim.")

st.markdown("---")

# 2. Telefon Kamerasını Açma veya Galeriden Seçme Alanı
# st.camera_input telefonda doğrudan kamerayı tetikler!
yedek_secenek = st.radio("Fotoğraf Kaynağı Seçin:", ["Kamerayı Aç", "Galeriden Yükle"])

Yuklenen_resim = None
if yedek_secenek == "Kamerayı Aç":
    yuklenen_resim = st.camera_input("TV Arkasındaki Barkodu/Etiketi Çek")
else:
    yuklenen_resim = st.file_uploader("Galeriden Etiket Fotoğrafı Seç", type=["jpg", "jpeg", "png"])

# 3. Analiz Butonu ve Yapay Zeka Süreci
if yuklenen_resim is not None:
    resim = Image.open(yuklenen_resim)
    
    if st.button("🤖 Modeli ve Ekran Maliyetini Bul", use_container_width=True):
        with st.spinner("Usta piyasa taranıyor, saniyeler içinde hazır..."):
            try:
                # Gemini 2.5 Flash modelini çağırıyoruz (Görsel analizde çok hızlıdır)
                model = genai.GenerativeModel('gemini-2.5-flash')
                
                prompt = (
                    "Sen bir televizyon tamir asistanısın. Sana gönderilen bu televizyon arkası etiketindeki MARKA, MODEL ve varsa PANEL KODUNU tespit et. "
                    "Ardından bu televizyonun ekran (panel) değişimi maliyetinin şu anki piyasada (Türkiye 2026 yılı) yaklaşık kaç TL ile kaç TL arasında olacağını tahmin et. "
                    "Kısa, net ve bir ustanın anlayacağı dilde, maddeler halinde özetle."
                    "Vereceğin fiyat aralığı fazla olmasın, mümkünse bir fiyatın civarında olmasını sağla."
                )
                
                # Resmi ve yazılı talimatı modele gönderiyoruz
                cevap = model.generate_content([prompt, resim])
                
                # Sonucu şık bir kutu içinde gösteriyoruz
                st.success("✅ Analiz Tamamlandı!")
                st.markdown(cevap.text)
                
            except Exception as e:
                st.error(f"Bir hata oluştu usta: {e}")