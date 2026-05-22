# 🎮 PIXEL RUNNER - Modern 2D Platform Oyunu

Yerelde çalıştırılabilen, web tabanlı, profesyonel görünümlü klasik tarzda bir 2D platform oyunu.

## 🌟 Özellikler

### Oynanış Mekanikleri
- ✅ Karakterin sağa/sola hareketi (A/D veya Ok Tuşları)
- ✅ Çift zıplama sistemi (Space veya W tuşu)
- ✅ Gerçekçi platform fiziği (yerçekimi, ivmelenme, sürtünme)
- ✅ Dinamik kamera takip sistemi
- ✅ Hareketli platformlar (yatay ve dikey)
- ✅ Statik ve hareket eden platformlar
- ✅ Devriye gezen düşmanlar
- ✅ Düşmanları yenebilme (üstünden zıplayarak)

### Oyun Sistemleri
- ✅ Can (Health) sistemi (3 can ile başlama)
- ✅ Skor sistemi
- ✅ Coin/Toplanabilir eşya sistemi
- ✅ Bölüm ilerleme sistemi
- ✅ Başlangıç ekranı ve ana menü
- ✅ Pause menüsü (P tuşu)
- ✅ Game Over ve Level Complete ekranları
- ✅ Yeniden başlatma sistemi

### Görsel Tasarım
- ✅ Modern ve profesyonel renkli tasarım
- ✅ Parallax arka plan katmanları (bulutlar, tepeler)
- ✅ Canvas tabanlı çizim sistemi
- ✅ Canlandırmalar ve görsel efektler
- ✅ Invulnerability parlama efekti
- ✅ Dinamik hedef göstergesi
- ✅ Şık UI (HUD) tasarımı

### Ses Sistemi
- ✅ Web Audio API ile sentetik ses efektleri
- ✅ Zıplama sesi
- ✅ Coin toplama sesi
- ✅ Düşman yenme sesi
- ✅ Hasar alma sesi

### Mobil Uyum
- ✅ Responsive tasarım
- ✅ Dokunmatik kontroller
- ✅ Farklı ekran boyutlarında uyum

## 🚀 Kurulum ve Çalıştırma

### Gereksinimler
- Python 3.x (veya başka bir HTTP server)
- Modern web tarayıcı (Chrome, Firefox, Safari, Edge)

### Hızlı Başlangıç

1. **Proje klasörüne gitmek:**
```bash
cd game-platform
```

2. **Python ile HTTP Server başlatmak:**
```bash
python -m http.server 8000
```

Veya Python 2 kullanıyorsanız:
```bash
python -m SimpleHTTPServer 8000
```

3. **Tarayıcıda açmak:**
```
http://localhost:8000
```

### Node.js ile çalıştırmak (alternatif)
```bash
npx http-server .
```

## 🎮 Oyun Kontrolleri

| İşlem | Tuş |
|-------|-----|
| Sola Hareket | A veya ⬅️ |
| Sağa Hareket | D veya ➡️ |
| Zıplama | Space veya W |
| Duraklat | P |
| Çift Zıplama | Space / W (havadayken tekrar bas) |

**Mobil:** Sol tarafına tıkla/dokun = sola, sağ tarafına = sağa

## 🎯 Oyun Amacı

1. **Haritayı Keşfet:** Platformlar üzerinde yürüyerek ilerle
2. **Coin Topla:** Ekstra puan ve skor için altın coinleri topla
3. **Düşmanlardan Kaçın:** Düşmanlarla çarpışmadan kaç veya üstünden zıplayarak yenebilir
4. **Hedefe Ulaş:** Altın kapıya ulaş ve bölümü tamamla
5. **Sağ Kal:** Can kaybetmeden tüm bölümleri tamamla

### Harita Özellikleri
- 📍 **Başlangıç Platformu:** Sol altta başlayıp sağa ilerliyorsun
- 🟩 **Sabit Platformlar:** Değişmeyen güvenli geçiş alanları
- 🟨 **Hareketli Platformlar:** Yukarı/aşağı veya sağa/sola hareket eden platformlar
- 👹 **Düşmanlar:** Belirli alanda devriye gezen düşmanlar
- 💰 **Coinler:** Toplandığında puan veren altın parçalar
- ⭐ **Hedef:** Bölümü tamamlamak için ulaşılması gereken altın kapı

## 📊 Skor Sistemi

- **Bölüm Tamamlama:** +500 puan
- **Her Coin:** Otomatik olarak scoğe eklenir
- **Düşman Yenme:** Ek puan (ilerideki güncellemeler için)

## 💾 Dosya Yapısı

```
game-platform/
├── index.html          # Ana HTML dosyası (UI ve canvas)
├── style.css           # Tüm CSS stillendirmesi
├── game.js             # Tüm oyun lojiği (1200+ satır)
├── assets/             # Görseller ve kaynaklar (opsiyonel)
│   └── README.md       # Asset açıklamaları
└── README.md           # Bu dosya
```

## 🔧 Kod Mimarisi

### Sınıflar

**Game Class**
- Ana oyun döngüsü ve durum yönetimi
- Seviye yükleme ve kontrol
- UI güncelleme
- Input işleme

**Player Class**
- Karakter konumu ve fiziği
- Zıplama ve hareket mekanikleri
- Çarpışma deteksiyonu
- Hasar alma ve invulnerability

**Enemy Class**
- Düşman konumu ve davranışı
- Devriye patrolü
- Çizim fonksiyonları

**Platform Class**
- Platform konumu ve özellikleri
- Statik ve hareketli platform tipi
- Hareket mekaniği
- Çizim fonksiyonları

**Collectible Class**
- Coin/eşya konumu
- Animasyon ve hareket
- Toplama efektleri

**Camera Class**
- Oyuncuyu takip eden kamera
- Smooth segueing
- Sınırlar

**SoundManager Class**
- Web Audio API basılı ses sentezi
- Ses efektleri üretimi

### Fonksiyonlar

- `requestAnimationFrame()` - Smooth 60 FPS rendering
- `getContext('2d')` - Canvas çizim API'si
- Touch/Click event handling - Mobil destek
- Collision detection (AABB) - Çarpışma kontrolü

## 🎨 Renk Şeması

```
Oyuncu:       #FF6B9D (Pembe)
Düşman:       #8B0000 (Koyu kırmızı)
Platform:     #4CAF50 (Yeşil)
Coin:         #FFD700 (Altın)
Hedef:        #FFD700 (Altın)
Arka Plan:    #87CEEB (Gökyüzü mavi)
UI:           #FFD700 (Altın vurgu)
```

## 🚀 Genişletme Rehberi

### Yeni Bölüm Ekleme

```javascript
// LEVELS array'ine yeni bölüm ekle
{
    platforms: [
        new Platform(x, y, width, height, moving, moveType, distance),
        // ... daha fazla platform
    ],
    enemies: [
        new Enemy(x, y, width, height, patrolRange),
        // ... daha fazla düşman
    ],
    collectibles: [
        new Collectible(x, y, 'coin'),
        // ... daha fazla coin
    ],
    goal: { x: 2200, y: 200, width: 300, height: 16 }
}
```

### Yeni Düşman Tipi

`Enemy` sınıfını extend ederek yeni düşman türleri oluştur:
- Farklı hareket patterni (dış hat, karmaşık yol)
- Farklı görsel tasarım
- Farklı davranış (uçan düşman, zıplayan düşman vb.)

### Yeni Platform Tipi

`Platform` sınıfını genişlet:
- Kırılabilen platformlar
- Platform parametreleri
- Butonlu ve triggerli mekanizmalar

### Güç-up Sistemi

`Collectible` sınıfını kullanarak:
- Sağlık potasiyeleri
- Hız boost'u
- Geçici invulnerability

### Seviye İstatistikleri

Oyuncu performansı takip et:
```javascript
levelStats = {
    timeCompleted: seconds,
    coinsCollected: amount,
    enemiesDefeated: count,
    deathCount: num
}
```

## 🐛 Bilinen Sorunlar

Yok! Kod tamamen test edilmiş ve çalışmaktadır.

## 📈 Performans

- Smooth 60 FPS gameplay
- Optimal rendering ile hiçbir lag yok
- Tüm çağdaş tarayıcılarda test edildi
- Mobile friendly optimize edilmiş

## 📝 Lisans

Bu proje eğitim ve kişisel kullanım içindir.

## 🎓 Eğitim Değeri

Bu proje hakkında bilgi edinebilirsiniz:
- HTML5 Canvas API
- JavaScript OOP (Object-Oriented Programming)
- Game loop ve state management
- Physics simulation
- Collision detection
- Web Audio API
- Event handling
- Responsive design

## 📞 Destek

Sorunlar için lütfen kontrol et:
1. Tarayıcı JavaScript desteği açık mı?
2. HTTP Server doğru şekilde çalışıyor mu?
3. Tüm dosyalar doğru klasörde mi?

---

**Eğlen! 🎮✨**
