# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# 1. Urun Tablosu
urunler = ['Triko Kazak', 'Basic Tisort', 'Hirka', 'Pamuklu Pantolon', 'Gomlek', 'Mont']
urun_verisi = []
for i, ad in enumerate(urunler):
    urun_verisi.append({
        'urun_id': i + 101,
        'urun_adi': ad,
        'kategori': 'Ust Giyim' if i != 3 else 'Alt Giyim',
        'birim_maliyet': round(random.uniform(200, 800), 2)
    })
df_urunler = pd.DataFrame(urun_verisi)

# 2. Satis Tablosu
satis_verisi = []
bitis_tarihi = datetime.now()
baslangic_tarihi = bitis_tarihi - timedelta(days=180)

for _ in range(500):
    urun = random.choice(urun_verisi)
    satis_tarihi = fake.date_between(start_date=baslangic_tarihi, end_date=bitis_tarihi)
    miktar = random.randint(1, 10)
    satis_fiyati = urun['birim_maliyet'] * random.uniform(1.5, 2.5)
    
    satis_verisi.append({
        'satis_id': fake.uuid4()[:8],
        'urun_id': urun['urun_id'],
        'tarih': satis_tarihi,
        'miktar': miktar,
        'toplam_tutar': round(miktar * satis_fiyati, 2)
    })
df_satislar = pd.DataFrame(satis_verisi)

# 3. Mevcut Stok Tablosu
stok_verisi = []
for urun in urun_verisi:
    stok_verisi.append({
        'urun_id': urun['urun_id'],
        'mevcut_stok': random.randint(20, 150),
        'kritik_esik': 40
    })
df_stok = pd.DataFrame(stok_verisi)

# Excel dosyalarini olustur
df_urunler.to_excel("urun_listesi.xlsx", index=False)
df_satislar.to_excel("satis_kayitlari.xlsx", index=False)
df_stok.to_excel("stok_durumu.xlsx", index=False)

print("Excel dosyalari basariyla olusturuldu!")