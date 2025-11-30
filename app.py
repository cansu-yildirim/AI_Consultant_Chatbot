from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from api.routes import api
import logging
import os
from models.config import Config

# Log ayarları
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

# Blueprinti kaydeder
app.register_blueprint(api, url_prefix='/api')

# Yapay zeka ve model bileşenlerini önceden yükler
def initialize_models():
    from models.config import Config
    from data.firebase_client import FirebaseClient
    from models.chatbot import SmartConsultantBot
    
    try:
        # Firebasee bağlanır
        firebase_client = FirebaseClient()
        # Botu başlatır
        bot = SmartConsultantBot(firebase_client=firebase_client)
        
        # FFmpeg yapılandırması
        Config.setup_ffmpeg()
        
        logger.info("Tüm modeller ve servisler başarıyla başlatıldı.")
    except Exception as e:
        logger.error(f"Model başlatma hatası: {str(e)}")

# Uygulama başladıktan hemen sonra bir kere çalışacak
@app.route('/')
def home():
    logger.info("Ana sayfa isteği alındı.")
    return render_template('index.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/terms')
def terms():
    return render_template('terms.html')

@app.errorhandler(404)
def page_not_found(e):
    return render_template('index.html'), 404

@app.errorhandler(500)
def server_error(e):
    logger.error(f"Sunucu hatası: {str(e)}")
    return jsonify({"error": "Sunucu hatası oluştu. Lütfen daha sonra tekrar deneyin."}), 500

if __name__ == "__main__":
    # Uygulama başlamadan önce modelleri yükle
    with app.app_context():
        initialize_models()
        
    # Ortam değişkenlerini kontrol et
    port = int(os.environ.get("PORT", 5008))
    debug = os.environ.get("DEBUG", "True").lower() == "true"
    
    logger.info(f"Sunucu {port} portunda başlatılıyor...")
    app.run(host='0.0.0.0', port=port, debug=debug)