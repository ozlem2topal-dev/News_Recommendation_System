import streamlit as st
import pickle
import pandas as pd

st.title("📰 News Recommendation System")
st.write("Bir haber başlığı girin, benzer haberler önerelim.")

# MODELİ YÜKLE
@st.cache_resource
def load_model():
    with open('news_model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model

try:
    model = load_model()
    df = model['df']
    cos_sim = model['cos_sim']
    st.success("✅ Model başarıyla yüklendi!")
except Exception as e:
    st.error(f"❌ Model yüklenemedi: {e}")
    st.stop()

# ÖNERİ FONKSİYONU
def recommend_news(title, top_n=5):
    try:
        # Başlığı bul
        idx = df[df['Title'] == title].index[0]
        
        # Benzerlikleri hesapla
        sim_scores = list(enumerate(cos_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = sim_scores[1:top_n+1]  # kendisi hariç
        
        # Önerilenleri getir
        indices = [i[0] for i in sim_scores]
        return df.iloc[indices]
    except:
        return None

# KULLANICI GİRİŞİ
user_input = st.text_input("Haber başlığı:")

if user_input:
    with st.spinner("Öneriler aranıyor..."):
        results = recommend_news(user_input)
        
    if results is not None:
        st.subheader("🎯 Önerilen Haberler")
        st.dataframe(results, use_container_width=True)
    else:
        st.error("❌ Haber bulunamadı!")

# TÜM BAŞLIKLARI GÖSTER 
with st.expander("📋 Tüm haber başlıklarını göster"):
    st.dataframe(df)