# -*- coding: utf-8 -*-
import sqlite3
import pandas as pd

# 1. Veritabanina baglan
conn = sqlite3.connect('kurumsal_erp.db')

# 2. Verileri yukle (Excel'den okuyalim daha garanti olur)
df_urunler = pd.read_excel("urun_listesi.xlsx")
df_satislar = pd.read_excel("satis_kayitlari.xlsx")
df_stok = pd.read_excel("stok_durumu.xlsx")

# SQL tablolarina donustur
df_urunler.to_sql('urunler', conn, if_exists='replace', index=False)
df_satislar.to_sql('satislar', conn, if_exists='replace', index=False)
df_stok.to_sql('stok', conn, if_exists='replace', index=False)

print("Veriler SQL veritabanina (kurumsal_erp.db) basariyla tasindi!")

# 3. SQL Sorgusu: En cok satis yapan 3 urun
sorgu = """
SELECT u.urun_adi, SUM(s.miktar) as toplam_satis
FROM satislar s
JOIN urunler u ON s.urun_id = u.urun_id
GROUP BY u.urun_id
ORDER BY toplam_satis DESC
LIMIT 3
"""

en_cok_satanlar = pd.read_sql_query(sorgu, conn)
print("\n--- En Cok Satan Ilk 3 Urun (SQL Sonucu) ---")
print(en_cok_satanlar)

conn.close()