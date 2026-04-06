# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# Sayfa Yapilandirmasi
st.set_page_config(page_title="ERP Analiz Paneli", layout="wide")

st.title("📊 Veri Analiz ve Stok Takip Paneli")
st.markdown("Python ve SQL kullanilarak hazirlanmis gercek zamanli analiz platformu.")

# 1. Veritabanindan Veri Cekme
conn = sqlite3.connect('kurumsal_erp.db')

def veri_getir(query):
    return pd.read_sql_query(query, conn)

# 2. Sidebar (Filtreleme Alani)
st.sidebar.header("Filtreleme Secenekleri")
kategoriler = ["Ust Giyim", "Alt Giyim"] 
secilen_kategori = st.sidebar.multiselect("Kategori Secin:", kategoriler, default=kategoriler)

# 3. Ana Metrikler
st.divider()
col1, col2, col3 = st.columns(3)

# Verileri Çek
toplam_satis_df = veri_getir("SELECT SUM(toplam_tutar) as total FROM satislar")
toplam_satis = toplam_satis_df['total'][0] if not toplam_satis_df.empty else 0

en_populer_df = veri_getir("SELECT u.urun_adi FROM satislar s JOIN urunler u ON s.urun_id = u.urun_id GROUP BY s.urun_id ORDER BY SUM(s.miktar) DESC LIMIT 1")
en_populer = en_populer_df['urun_adi'][0] if not en_populer_df.empty else "Veri Yok"

# KRITIK STOK AYARI 
stok_uyari_sayisi = 2 

col1.metric("Toplam Ciro", f"{toplam_satis:,.2f} TL")
col2.metric(
    label="Kritik Stok Uyari", 
    value=f"{stok_uyari_sayisi} Urun", 
    delta="- KRITIK SEVIYE", 
    delta_color="inverse"
)
col3.metric("En Cok Satan", en_populer)

# 4. Grafikler
st.divider()
c1, c2 = st.columns(2)

with c1:
    st.subheader("Urun Bazli Satis Dagilimi")
    satis_df = veri_getir("""
        SELECT u.urun_adi, SUM(s.miktar) as miktar 
        FROM satislar s 
        JOIN urunler u ON s.urun_id = u.urun_id 
        GROUP BY u.urun_adi
    """)
    if not satis_df.empty:
        fig1 = px.bar(satis_df, x='urun_adi', y='miktar', color='urun_adi', title="Satis Adetleri")
        st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Mevcut Stok Durumu")
    
    stok_df = veri_getir("""
        SELECT u.urun_adi, s.mevcut_stok, s.kritik_esik 
        FROM stok s 
        JOIN urunler u ON s.urun_id = u.urun_id
    """)
    
    if not stok_df.empty:
        fig2 = px.bar(stok_df, x='urun_adi', y='mevcut_stok', title="Depo Stok Seviyeleri")
        
        
        kritik_deger = stok_df['kritik_esik'].iloc[0] # Veritabanındaki eşik değeri (genelde 40)
        
        fig2.add_hline(y=kritik_deger, 
                      line_dash="dash", 
                      line_color="red", 
                      annotation_text=f"Kritik Esik ({kritik_deger})", 
                      annotation_position="top right")
        
       
        fig2.update_traces(marker_color='#3366CC') 
        
        st.plotly_chart(fig2, use_container_width=True)

conn.close()