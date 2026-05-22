# Assets (Kaynaklar) Klasörü

Bu klasör oyun için görseller, sesler ve diğer medya dosyaları içermek içindir.

## Mevcut Durum

Şu anda oyun tüm görsel öğeleri **canvas üzerinde dinamik olarak çiziyor**. Bu nedenle harici asset dosyasına gerek yoktur.

## Canvas Çizimi

Oyundaki tüm görseller `game.js` dosyasında tanımlanmış şekil ve çizim fonksiyonları kullanılarak oluşturulur:

### Çizilen Öğeler

- **Oyuncu:** Basit dörtgen + göz + gülümseme
- **Düşmanlar:** Dörtgen + gözler + dişler
- **Platformlar:** Dörtgen + border + highlight
- **Coinler:** Rotasyonlu dörtgenler + animasyon
- **Arka Plan:** Bulutlar + tepeler + gradient
- **Hedef:** Dörtgen + yıldız simgesi + ışıltı

## Ses Efektleri

Tüm sesler **Web Audio API** ile dinamik olarak sentez edilir:

- Zıplama sesi: Sürgülü frekans osilatörü
- Coin sesi: Yüksek frekans ton
- Hasar sesi: Azalan frekans tonu
- Düşman sesi: Düşen frekans pattern'i

## Genişletme Seçenekleri

### Sprite Sheet Ekleme

Gelecekte, bu klasöre PNG sprite sheet'leri ekleyerek oyunun görselini geliştirebilirsiniz:

```
assets/
├── sprites/
│   ├── player.png (64x64 - birden fazla frame)
│   ├── enemies.png (32x32 - farklı düşman türleri)
│   ├── platforms.png (çeşitli platform görselleri)
│   └── collectibles.png (coin ve diğer eşyalar)
├── sounds/ (MP3 veya WAV dosyaları)
└── backgrounds/ (parallax katmanları)
```

### Sprite Kullanma Örneği

```javascript
// Resim yükleme
const playerSprite = new Image();
playerSprite.src = 'assets/sprites/player.png';

// Canvas'te çizme
ctx.drawImage(playerSprite, sourceX, sourceY, width, height,
              screenX, screenY, width, height);
```

## Renk Değerleri

Oyunda kullanılan ana renkler:

```
#FF6B9D - Oyuncu (Pembe)
#8B0000 - Düşman (Koyu Kırmızı)
#4CAF50 - Platform (Yeşil)
#FFD700 - Coin/Vurgu (Altın)
#87CEEB - Gökyüzü (Açık Mavi)
#2E7D32 - Platform Border (Koyu Yeşil)
#FFA500 - Ikincil Renk (Turuncu)
```

## Font

CSS'de kullanılan font:
```
'Segoe UI', Tahoma, Geneva, Verdana, sans-serif
```

## Boyutlar (Pixel)

- Canvas: 1280x720 (16:9 oranı)
- Oyuncu: 32x40
- Düşman: 28x28
- Coin: 12x12
- Platform: 64-300x16 (çeşitli)
- Hedef kapısı: 60x60 veya daha fazla

## Dosya Yapısı Örneği

```
game-platform/
├── index.html
├── style.css
├── game.js
├── README.md
└── assets/
    ├── README.md (bu dosya)
    ├── sprites/
    │   ├── player/
    │   │   ├── idle.png
    │   │   ├── jump.png
    │   │   └── fall.png
    │   ├── enemies/
    │   │   ├── goblin.png
    │   │   └── blob.png
    │   └── platforms/
    │       ├── grass.png
    │       ├── stone.png
    │       └── gold.png
    ├── sounds/
    │   ├── jump.mp3
    │   ├── coin.mp3
    │   ├── damage.mp3
    │   └── defeat.mp3
    └── backgrounds/
        ├── layer1.png
        ├── layer2.png
        └── layer3.png
```

## Öneriler

1. **Şimdilik:** Canvas çizimi yeterince estetik ve performanslı
2. **İleride:** Sprite sheet'ler daha karmaşık animasyonlar ve detaylı grafikler için eklenebilir
3. **Optimizasyon:** Sprite sheet'ler PNG olmalı ve gzip sıkıştırılmalı

---

**Not:** Bu oyun şu anda tamamen fonksiyonel ve profesyonel görüntüye sahiptir. Asset'ler opsiyonel bir geliştirmedir.
