# AI Consultant Bot - Danışmanlık Asistanı

![AI Consultant Bot](https://github.com/yahyaKocaman/ai_consultant_chatbot/blob/main/consultancy_chatbot.png)

AI Consultant Bot, yapay zeka destekli bir danışmanlık asistanı sistemidir. Kullanıcıların danışman aramasına, bilgi edinmesine ve profil oluşturmasına olanak sağlar. Sesli komut özelliği ve doğal dil işleme yetenekleri sayesinde kullanıcı dostu bir deneyim sunar.

## ✨ Özellikler

- 🎙️ **Sesli Komut Tanıma**: Whisper modeli ile Türkçe konuşma tanıma
- 🤖 **Akıllı Danışman Eşleştirme**: Konu, uzmanlık alanı veya isme göre danışman önerme
- 📋 **Profil Yönetimi**: Danışman ve normal kullanıcı profili oluşturma
- 💡 **Alan Uzmanlık Bilgisi**: RAG (Retrieval Augmented Generation) ile bilgi tabanından veri çekme
- 🔍 **Kategori Bazlı Arama**: Çeşitli alanlarda danışman bulma
- 🏢 **Şirket Profilleri**: Şirketlerin ve çalışanlarının profil yönetimi

## 📋 Gereksinimler

- Python 3.8+
- FFmpeg
- Firebase hesabı
- Dialogflow hesabı
- 8GB+ RAM
- Nvidia GPU (isteğe bağlı, model performansını artırır)
- Internet bağlantısı (modellerin indirilmesi için)

## 🚀 Kurulum

### 1. Repo'yu klonlayın veya indirin
```bash
git clone https://github.com/kullaniciadi/ai_consultant_bot.git
cd ai_consultant_bot
```

### 2. Sanal ortam oluşturun
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Gerekli kütüphaneleri yükleyin
```bash
pip install -r requirements.txt
```

### 4. FFmpeg Kurulumu

#### Windows

FFmpeg eksikse:
```bash
# FFmpeg indirin ve kurun
curl -L https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip -o tools/ffmpeg.zip
powershell -Command "Expand-Archive -Path tools/ffmpeg.zip -DestinationPath tools"

# Tam klasör adını bulun ve dosyaları taşıyın
powershell -Command "Move-Item -Path 'tools/ffmpeg-*-essentials_build/bin/ffmpeg.exe' -Destination 'tools/'"
powershell -Command "Move-Item -Path 'tools/ffmpeg-*-essentials_build/bin/ffprobe.exe' -Destination 'tools/'"
```

#### Linux/Mac
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install ffmpeg

# macOS
brew install ffmpeg
```

### 5. Çevre Değişkenlerini Yapılandırın

Proje kök dizininde `.env` dosyası oluşturun:

```dotenv
GOOGLE_APPLICATION_CREDENTIALS=firebase-adminsdk.json
DIALOGFLOW_CREDENTIALS=dialogflow-credentials.json
DIALOGFLOW_PROJECT_ID=your-project-id
```

### 6. Firebase ve Dialogflow Kurulumu

1. [Firebase Console](https://console.firebase.google.com/) üzerinden yeni bir proje oluşturun
2. Firestore veritabanını etkinleştirin
3. Proje ayarlarında "Hizmet hesapları" bölümünden JSON kimlik dosyasını indirin ve `firebase-adminsdk.json` olarak kök dizine kaydedin
4. [Dialogflow Console](https://dialogflow.cloud.google.com/)'dan bir ajan oluşturun
5. Ajanın Google Cloud projesinden kimlik bilgilerini indirin ve `dialogflow-credentials.json` olarak kök dizine kaydedin

### 7. Modelleri İndirin

```bash
# Whisper modelini indir
python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='openai/whisper-small', local_dir='./models/whisper-small')"

# Phi-3 Mini modelini indir
python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='microsoft/phi-3-mini-4k-instruct', local_dir='./models/phi3_mini')"

# Embedding modelini indir
python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2', local_dir='./models/embedding-model')"
```

### 8. Bilgi Tabanı Oluşturma

Danışmanlık bilgileri için PDF dosyaları hazırlayın:

```bash
mkdir -p knowledge_base
# PDF dosyalarınızı knowledge_base klasörüne kopyalayın:
# - consultants_knowledge.pdf
# - general_knowledge.pdf
# - profession_guides.pdf
```

## 🏃‍♂️ Uygulamayı Çalıştırma

```bash
python app.py
```

Uygulama http://localhost:5008 adresinde çalışacaktır.

## 📁 Proje Yapısı

```
AI_CONSULTANT_BOT/
├── api/                      # API route'ları
│   ├── __init__.py
│   └── routes.py             # API endpoint'leri
├── data/                     # Veri işleme
│   ├── __init__.py
│   └── firebase_client.py    # Firebase bağlantısı
├── models/                   # Model sınıfları
│   ├── __init__.py
│   ├── chatbot.py            # Ana chatbot sınıfı
│   ├── config.py             # Yapılandırma
│   ├── consultant_finder.py  # Danışman bulma
│   ├── profile_manager.py    # Profil yönetimi
│   ├── rag_handler.py        # RAG sistemi
│   └── text_processor.py     # Metin işleme
├── knowledge_base/           # Bilgi tabanı PDF'leri
├── templates/                # HTML şablonları
│   └── index.html            # Ana sayfa
├── tools/                    # FFmpeg ve diğer araçlar
│   ├── ffmpeg.exe
│   └── ffprobe.exe
├── app.py                    # Flask uygulaması
├── requirements.txt          # Bağımlılıklar
├── .env                      # Çevre değişkenleri
├── firebase-adminsdk.json    # Firebase kimlik bilgileri
├── dialogflow-credentials.json # Dialogflow kimlik bilgileri
└── README.md                 # Bu dosya
```

## ⚙️ Yapılandırma

`models/config.py` dosyasında model ayarlarını değiştirebilirsiniz:

```python
# LLM modeli ayarları
LLM_MODEL_PATH = "./models/phi3_mini"  # Model yolu

# Whisper model boyutu 
WHISPER_MODEL_SIZE = "small"  # "tiny", "base", "small", "medium" veya "large"

# Embedding modeli
EMBEDDING_MODEL = "./models/embedding-model"
```

## 🔄 Dialogflow Yapılandırma

Aşağıdaki intent'leri Dialogflow'a eklemelisiniz:
- `Default Welcome Intent`: Karşılama mesajları
- `FindConsultant`: Danışman arama 
- `AskExpertise`: Bilgi sorma
- `AskAvailableConsultants`: Müsait danışmanları listeleme
- `ListUnavailableConsultants`: Müsait olmayan danışmanları listeleme
- `ShowCompanyProfiles`: Şirket profillerini görüntüleme
- `CreateProfile`: Profil oluşturma
- `BookConsultant`: Danışmanla randevu ayarlama

## 🔎 Firestore Veritabanı Yapısı

Firestore'da aşağıdaki koleksiyonları oluşturun:

1. `individual_profiles`: Bireysel danışman profilleri için
   - Alanlar: name, role, experience, status, rating, email, competence_docs, graduation_docs

2. `company_profiles`: Şirket profilleri için
   - Alanlar: company_name, status, employees, email, phone, company_code

3. `ordinary_user`: Normal kullanıcı profilleri için
   - Alanlar: name, email, phone, user_type, status

4. `company_codes`: Şirket kodları için
   - Alanlar: code, company_name, email

## 🧪 Kullanım Örnekleri

### Sesli Komut ile Danışman Arama
1. Web arayüzünde mikrofon düğmesine tıklayın
2. "Yazılım danışmanı arıyorum" deyin
3. Sistem yazılım alanındaki danışmanları listeleyecektir

### Yazılı Mesajla Danışman Arama
- "Finansal danışman arıyorum"
- "Hukuk danışmanları kimler?"
- "Fatma isimli danışmanı bul"

### Bilgi Sorgusu
- "Yazılım geliştirme hakkında bilgi ver"
- "Finans danışmanlığı nedir?"

### Profil Oluşturma
- "Profil oluşturmak istiyorum"
- "Danışman hesabı açmak istiyorum"
- "Normal kullanıcı hesabı oluştur"

### Danışman Listeleme
- "Müsait danışmanları göster"
- "Müsait olmayan danışmanları listele"
- "Şirket profillerini göster"

## 🔧 Sorun Giderme

### Ses Tanıma Sorunları
- Mikrofon izinlerinin verildiğinden emin olun
- FFmpeg'in doğru kurulduğunu kontrol edin (`ffmpeg -version` komutu çalışmalı)
- Daha sessiz bir ortamda deneyin
- Whisper modelini küçültmeyi deneyin (small → base → tiny)

### Model Yükleme Hataları
- GPU belleği yetersizse `config.py` içinde `load_in_4bit: True` kullanın
- Daha küçük model boyutlarını deneyin (Phi-3 Mini yerine daha küçük bir model)
- RAM miktarını artırın

### Firebase Bağlantı Sorunları
- Kimlik dosyalarının doğru konumda olduğunu kontrol edin
- Çevre değişkenlerinin doğru ayarlandığından emin olun
- Firestore kurallarını kontrol edin

### Frontend Sorunları
- Tarayıcı konsolunda hata mesajlarını kontrol edin
- Farklı bir tarayıcı kullanmayı deneyin (Chrome tavsiye edilir)
- Tarayıcı önbelleğini temizleyin

## 🌐 Dış Dünyaya Açma (Opsiyonel)

Ngrok kullanarak uygulamanızı internete açabilirsiniz:

```bash
ngrok http 5008
```

Ngrok çalıştıktan sonra size verilen URL'yi not edin ve `templates/index.html` dosyasında `serverUrl` değişkenini güncelleyin.

## 👥 Katkıda Bulunma

Katkıda bulunmak istiyorsanız:
1. Bu repo'yu fork edin
2. Özellik dalı oluşturun (`git checkout -b yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik: xyz'`)
4. Dal'a push edin (`git push origin yeni-ozellik`)
5. Pull Request açın

## 📊 İleriki Geliştirmeler

- Sesli yanıt özelliği (text-to-speech)
- Mobil uygulama entegrasyonu
- Gerçek zamanlı danışman durum takibi
- Randevu sistemi entegrasyonu
- Çoklu dil desteği
- Gelişmiş analitik paneli

---


© 2025 AI Consultant Bot. Tüm hakları saklıdır.
