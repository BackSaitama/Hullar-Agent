# 🛠️ Sorun Giderme / Troubleshooting

Kurarken bir hata mı aldın? Aşağıdan bul, çözümünü uygula. Çoğu tek adımda çözülür.

---

## ❌ "Windows bilgisayarınızı korudu" mavi ekranı (install.bat açarken)
**Sebep:** Windows SmartScreen tanımadığı .bat dosyalarını uyarır. Tehlike yok.
**Çözüm:** Mavi pencerede **"Ek bilgi" / "More info"** → **"Yine de çalıştır" / "Run anyway"** tıkla.

---

## ❌ "Python bulunamadı" / "'python' is not recognized"
**Sebep:** Python kurulu değil ya da PATH'e eklenmemiş.
**Çözüm:**
1. https://www.python.org/downloads/ adresinden Python 3.10+ indir.
2. Kurulumda **EN ALTTAKI "Add python.exe to PATH"** kutusunu **işaretle** (çok önemli!).
3. Kur, sonra `install.bat`'a tekrar çift tıkla.

---

## ❌ Paketler yüklenmiyor / "pip install failed" / "error: Microsoft Visual C++ ... required"
**Sebep:** İnternet koptu ya da bir paketin derlenmesi gerekti.
**Çözüm:**
1. İnternetini kontrol et.
2. `install.bat`'ı **tekrar çalıştır** (yarım kalanları tamamlar).
3. Hâlâ olmuyorsa: `venv\Scripts\python.exe -m pip install -r requirements.txt` komutunu elle çalıştır ve hangi paketin takıldığını gör.

---

## ❌ Bot "🔑 GOOGLE/OpenAI API anahtarı girilmemiş" diyor ama ücretsiz istiyorum
**Sebep:** AI olarak Ollama yerine bir ücretli servis seçilmiş.
**Çözüm:** `.env` dosyasını aç, şu satır olsun:
```
AI_BACKEND=ollama
```
Sonra Ollama kurulu olsun (https://ollama.com) ve `ollama pull aya-expanse:8b` çalıştır. Botu yeniden başlat (`start.bat`).

---

## ❌ Ollama çalışmıyor / "connection refused" / AI cevap vermiyor
**Sebep:** Ollama kurulu değil ya da açık değil.
**Çözüm:**
1. https://ollama.com adresinden Ollama'yı kur.
2. Bir kez model indir: `ollama pull aya-expanse:8b` (ve `ollama pull moondream` görüntü için).
3. `start.bat` Ollama'yı otomatik başlatır; yine de olmazsa bir CMD'de `ollama serve` yaz.

---

## ❌ Telegram botu açılıyor ama mesajlara cevap vermiyor
**Sebep:** Token yanlış ya da senin chat ID'in izinli listede değil.
**Çözüm:** `data/telegram.json` dosyasına bak:
```json
{ "bot_token": "SENIN_TOKENIN", "chat_id": 123456789, "allowed": [123456789] }
```
- `bot_token`: @BotFather'dan aldığın token.
- `chat_id`/`allowed`: senin Telegram ID'in. Bilmiyorsan `setup.py` çalıştır, otomatik bulur.

---

## ❌ "Tesseract not found" / ekran okuma çalışmıyor
**Sebep:** OCR aracı yok (sadece "ekranı oku" gibi komutlar için gerekir).
**Çözüm:** https://github.com/UB-Mannheim/tesseract/wiki adresinden Tesseract-OCR'ı kur. Botun geri kalanı onsuz da çalışır.

---

## ❌ Sesli mesaj / ses kaydı çalışmıyor
**Sebep:** ffmpeg kurulu değil.
**Çözüm:** ffmpeg indir (https://ffmpeg.org) ve PATH'e ekle. Sadece sesli özellikler için gerekir.

---

## ❌ "venv bulunamadı" hatası
**Çözüm:** `install.bat`'a çift tıkla — sanal ortamı otomatik kurar. (`start.bat` de artık gerekirse bunu kendi yapar.)

---

## Hâlâ çözemedin mi?
GitHub'da **Issue aç**: https://github.com/BackSaitama/Hullar-Agent/issues
Şunları yaz: hangi adımda takıldın, ekrandaki hata metni, işletim sistemin. Yardımcı oluruz.
