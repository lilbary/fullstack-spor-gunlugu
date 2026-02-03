import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

# 1. Uygulamayı Başlatıyoruz
app = FastAPI()
def ana_sayfa():
    return {"mesaj": "Spor API'sine Hoşgeldin! Test etmek için /docs adresine git."}

# 2. Veri Modeli: Kullanıcıdan ne isteyeceğiz?
# (Spor yaparken hangi bilgileri gireceksin?)
class Antrenman(BaseModel):
    hareket: str   # Örneğin: "Bench Press"
    agirlik: int   # Örneğin: 50 (kg)
    tekrar: int    # Örneğin: 10 (tekrar)

# 3. Veritabanı Kurulumu (Burası defterini hazırlar)
def tabloyu_olustur():
    baglanti = sqlite3.connect("spor.db")
    imlec = baglanti.cursor()
    # Eğer tablo yoksa oluşturuyoruz
    imlec.execute("""
        CREATE TABLE IF NOT EXISTS antrenmanlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hareket TEXT,
            agirlik INTEGER,
            tekrar INTEGER
        )
    """)
    baglanti.commit()
    baglanti.close()

# Uygulama başlarken tabloyu oluşturur
tabloyu_olustur()

# --- ARTIK ROTALARI (URL'leri) YAZIYORUZ ---

# ROTA 1: Yeni Hareket Ekleme (POST)
@app.post("/ekle")
def hareket_ekle(veri: Antrenman):
    baglanti = sqlite3.connect("spor.db")
    imlec = baglanti.cursor()
    
    # Gelen veriyi veritabanına yazıyoruz
    imlec.execute(
        "INSERT INTO antrenmanlar (hareket, agirlik, tekrar) VALUES (?, ?, ?)",
        (veri.hareket, veri.agirlik, veri.tekrar)
    )
    
    baglanti.commit()
    baglanti.close()
    return {"mesaj": "Süper! Hareket başarıyla kaydedildi."}

# ROTA 2: Geçmişi Listeleme (GET)
@app.get("/listele")
def gecmisi_getir():
    baglanti = sqlite3.connect("spor.db")
    baglanti.row_factory = sqlite3.Row # Veriyi düzgün okumak için ayar
    imlec = baglanti.cursor()
    
    # Tüm kayıtları çekiyoruz
    imlec.execute("SELECT * FROM antrenmanlar")
    kayitlar = imlec.fetchall()
    
    baglanti.close()
    return kayitlar