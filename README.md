# 🏋️‍♀️ Full Stack Personal Workout Tracker

Bu proje, **Python (FastAPI)** ve **React Native (Expo)** teknolojileri kullanılarak geliştirilmiş, uçtan uca (End-to-End) çalışan bir spor takip uygulamasıdır. Kullanıcıların antrenman verilerini mobil arayüzden girip, yerel bir sunucudaki **SQLite** veritabanında saklamasını sağlar.

## 🚀 Proje Hakkında

Bu uygulama, modern bir mobil ön yüz ile güçlü bir backend mimarisini birleştirir. Veri iletişimi **RESTful API** prensiplerine göre tasarlanmıştır.

**Öne Çıkan Teknik Özellik:** Veritabanı işlemleri için hazır ORM kütüphaneleri yerine, SQL sorgu mantığını ve veritabanı yönetimini derinlemesine kavramak amacıyla **Saf SQL (Raw SQL)** sorguları kullanılmıştır.

## 🛠️ Kullanılan Teknolojiler

### Backend (Sunucu Tarafı)
* **Dil:** Python 3.x
* **Framework:** FastAPI (Yüksek performanslı API geliştirimi için)
* **Sunucu:** Uvicorn (ASGI Server)
* **Veritabanı:** SQLite3 (Yerel veritabanı)
* **Veri Doğrulama:** Pydantic

### Frontend (Mobil Tarafı)
* **Framework:** React Native
* **Platform:** Expo
* **Dil:** TypeScript / JavaScript
* **HTTP İstekleri:** Fetch API

---

## ⚙️ Kurulum ve Çalıştırma

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz.

### 1. Backend Kurulumu (API)

```bash
# Proje dizinine gidin
cd spor_api

# Sanal ortamı oluşturun (Opsiyonel ama önerilir)
python -m venv venv
# Windows için aktivasyon: .\venv\Scripts\activate
# Mac/Linux için aktivasyon: source venv/bin/activate

# Gerekli paketleri yükleyin
pip install fastapi uvicorn

# Sunucuyu başlatın (Ağdaki diğer cihazların erişimi için 0.0.0.0 host kullanılır)
python -m uvicorn main:app --reload --host 0.0.0.0