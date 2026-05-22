"""
Türkiye Süper Ligi Football Manager
Başlatmak için: python run.py
Tarayıcıda aç: http://localhost:5000
"""
from app import app, db

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    print("\n" + "="*50)
    print("  ⚽ TÜRKIYE SÜPER LİGİ YÖNETİCİSİ")
    print("="*50)
    print("  Tarayıcıda aç: http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=False, host='0.0.0.0', port=5000)
