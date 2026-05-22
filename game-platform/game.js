// ============================================================
// PIXEL RUNNER - Modern 2D Platform Oyunu
// ============================================================

// Canvas ve Context
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
canvas.width = Math.min(1280, window.innerWidth * 0.95);
canvas.height = Math.min(720, window.innerHeight * 0.95);

// Ses Yöneticisi
class SoundManager {
    constructor() {
        this.audioContext = new (window.AudioContext || window.webkitAudioContext)();
    }

    playJump() {
        const osc = this.audioContext.createOscillator();
        const gain = this.audioContext.createGain();
        osc.connect(gain);
        gain.connect(this.audioContext.destination);
        osc.frequency.setValueAtTime(400, this.audioContext.currentTime);
        osc.frequency.exponentialRampToValueAtTime(600, this.audioContext.currentTime + 0.1);
        gain.gain.setValueAtTime(0.3, this.audioContext.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.01, this.audioContext.currentTime + 0.1);
        osc.start(this.audioContext.currentTime);
        osc.stop(this.audioContext.currentTime + 0.1);
    }

    playCollectCoin() {
        const osc = this.audioContext.createOscillator();
        const gain = this.audioContext.createGain();
        osc.connect(gain);
        gain.connect(this.audioContext.destination);
        osc.frequency.setValueAtTime(800, this.audioContext.currentTime);
        gain.gain.setValueAtTime(0.2, this.audioContext.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.01, this.audioContext.currentTime + 0.15);
        osc.start(this.audioContext.currentTime);
        osc.stop(this.audioContext.currentTime + 0.15);
    }

    playEnemyDefeat() {
        const osc = this.audioContext.createOscillator();
        const gain = this.audioContext.createGain();
        osc.connect(gain);
        gain.connect(this.audioContext.destination);
        osc.frequency.setValueAtTime(300, this.audioContext.currentTime);
        osc.frequency.exponentialRampToValueAtTime(100, this.audioContext.currentTime + 0.2);
        gain.gain.setValueAtTime(0.2, this.audioContext.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.01, this.audioContext.currentTime + 0.2);
        osc.start(this.audioContext.currentTime);
        osc.stop(this.audioContext.currentTime + 0.2);
    }

    playDamage() {
        const osc = this.audioContext.createOscillator();
        const gain = this.audioContext.createGain();
        osc.connect(gain);
        gain.connect(this.audioContext.destination);
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(200, this.audioContext.currentTime);
        osc.frequency.exponentialRampToValueAtTime(100, this.audioContext.currentTime + 0.2);
        gain.gain.setValueAtTime(0.3, this.audioContext.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.01, this.audioContext.currentTime + 0.2);
        osc.start(this.audioContext.currentTime);
        osc.stop(this.audioContext.currentTime + 0.2);
    }
}

const soundManager = new SoundManager();

// Oyuncu Sınıfı
class Player {
    constructor(x, y) {
        this.x = x;
        this.y = y;
        this.width = 32;
        this.height = 40;
        this.velocityX = 0;
        this.velocityY = 0;
        this.isJumping = false;
        this.jumpCount = 0;
        this.maxJumps = 2; // Çift zıplama
        this.jumpForce = 12;
        this.moveSpeed = 6;
        this.friction = 0.85;
        this.gravity = 0.5;
        this.maxFallSpeed = 15;
        this.facing = 1; // 1 = sağ, -1 = sol
        this.invulnerableTime = 0;
        this.blinkInterval = 0;
    }

    handleInput(keys) {
        // Yatay hareket
        if (keys['a'] || keys['ArrowLeft']) {
            this.velocityX = -this.moveSpeed;
            this.facing = -1;
        } else if (keys['d'] || keys['ArrowRight']) {
            this.velocityX = this.moveSpeed;
            this.facing = 1;
        } else {
            this.velocityX *= this.friction;
        }

        // Zıplama
        if ((keys[' '] || keys['w'] || keys['W']) && !this.isJumping && this.jumpCount < this.maxJumps) {
            this.velocityY = -this.jumpForce;
            this.isJumping = true;
            this.jumpCount++;
            soundManager.playJump();
            keys[' '] = false; // Bir kez zıplamasını sağla
            keys['w'] = false;
            keys['W'] = false;
        }
    }

    update(platforms, enemies, collectibles) {
        // Yerçekimi
        this.velocityY += this.gravity;
        if (this.velocityY > this.maxFallSpeed) {
            this.velocityY = this.maxFallSpeed;
        }

        // Pozisyon güncelle
        this.x += this.velocityX;
        this.y += this.velocityY;

        // Ekran sınırları
        if (this.x < 0) this.x = 0;
        if (this.x + this.width > canvas.width + 500) this.x = canvas.width - this.width;

        // Platform çarpışması
        this.isJumping = true;
        let onGround = false;

        platforms.forEach(platform => {
            if (this.checkPlatformCollision(platform)) {
                this.y = platform.y - this.height;
                this.velocityY = 0;
                this.isJumping = false;
                this.jumpCount = 0;
                onGround = true;

                // Hareketli platform ile hareketi takip et
                if (platform.moving) {
                    this.x += platform.velocityX;
                    this.velocityX += platform.velocityX * 0.5;
                }
            }
        });

        // Toplanabilir eşyalar
        collectibles.forEach((col, index) => {
            if (this.checkCollectibleCollision(col)) {
                collectibles.splice(index, 1);
                soundManager.playCollectCoin();
            }
        });

        // Düşman çarpışması
        if (this.invulnerableTime <= 0) {
            enemies.forEach(enemy => {
                if (this.checkEnemyCollision(enemy)) {
                    // Eğer oyuncu düşmanın üstünden iniyorsa
                    if (this.velocityY > 0 && this.y + this.height - this.velocityY < enemy.y + enemy.height / 2) {
                        this.velocityY = -10;
                        this.jumpCount = 0;
                        this.isJumping = true;
                        soundManager.playEnemyDefeat();
                        enemy.alive = false;
                    } else {
                        // Hasar al
                        this.takeDamage();
                    }
                }
            });
        }

        // Invulnerability
        if (this.invulnerableTime > 0) {
            this.invulnerableTime--;
        }
    }

    checkPlatformCollision(platform) {
        return this.x < platform.x + platform.width &&
               this.x + this.width > platform.x &&
               this.y + this.height <= platform.y + 10 &&
               this.y + this.height + this.velocityY >= platform.y;
    }

    checkEnemyCollision(enemy) {
        return this.x < enemy.x + enemy.width &&
               this.x + this.width > enemy.x &&
               this.y < enemy.y + enemy.height &&
               this.y + this.height > enemy.y;
    }

    checkCollectibleCollision(col) {
        return this.x < col.x + col.size &&
               this.x + this.width > col.x &&
               this.y < col.y + col.size &&
               this.y + this.height > col.y;
    }

    takeDamage() {
        soundManager.playDamage();
        this.invulnerableTime = 120; // 2 saniye invulnerable
    }

    draw(cameraX, cameraY) {
        const screenX = this.x - cameraX;
        const screenY = this.y - cameraY;

        // Parlama efekti (invulnerable sırasında)
        if (this.invulnerableTime > 0 && Math.floor(this.invulnerableTime / 10) % 2 === 0) {
            ctx.globalAlpha = 0.5;
        }

        // Gövde
        ctx.fillStyle = '#FF6B9D';
        ctx.fillRect(screenX, screenY, this.width, this.height);

        // Göz
        ctx.fillStyle = '#000';
        const eyeY = screenY + 10;
        ctx.fillRect(screenX + (this.facing === 1 ? 18 : 10), eyeY, 6, 6);

        // Gülümseme
        ctx.strokeStyle = '#000';
        ctx.lineWidth = 2;
        ctx.beginPath();
        if (this.facing === 1) {
            ctx.arc(screenX + 20, screenY + 18, 5, 0, Math.PI);
        } else {
            ctx.arc(screenX + 12, screenY + 18, 5, Math.PI, 0);
        }
        ctx.stroke();

        ctx.globalAlpha = 1.0;
    }

    reset(x, y) {
        this.x = x;
        this.y = y;
        this.velocityX = 0;
        this.velocityY = 0;
        this.isJumping = false;
        this.jumpCount = 0;
        this.invulnerableTime = 0;
    }
}

// Düşman Sınıfı
class Enemy {
    constructor(x, y, width = 28, height = 28, patrolRange = 150) {
        this.x = x;
        this.y = y;
        this.width = width;
        this.height = height;
        this.patrolRange = patrolRange;
        this.patrolStart = x;
        this.patrolEnd = x + patrolRange;
        this.direction = 1;
        this.speed = 2;
        this.alive = true;
    }

    update() {
        if (!this.alive) return;

        // Devriye
        this.x += this.speed * this.direction;

        if (this.x <= this.patrolStart || this.x >= this.patrolEnd) {
            this.direction *= -1;
        }
    }

    draw(cameraX, cameraY) {
        if (!this.alive) return;

        const screenX = this.x - cameraX;
        const screenY = this.y - cameraY;

        // Vücut
        ctx.fillStyle = '#8B0000';
        ctx.fillRect(screenX, screenY, this.width, this.height);

        // Göz
        ctx.fillStyle = '#FFD700';
        ctx.beginPath();
        ctx.arc(screenX + (this.direction === 1 ? 18 : 10), screenY + 8, 4, 0, Math.PI * 2);
        ctx.fill();

        // Dişler
        ctx.strokeStyle = '#FFF';
        ctx.lineWidth = 1;
        for (let i = 0; i < 3; i++) {
            ctx.beginPath();
            const toothX = screenX + 8 + i * 5;
            ctx.moveTo(toothX, screenY + this.height);
            ctx.lineTo(toothX + 2, screenY + this.height + 3);
            ctx.stroke();
        }
    }
}

// Platform Sınıfı
class Platform {
    constructor(x, y, width = 64, height = 16, moving = false, moveType = 'horizontal', distance = 100) {
        this.x = x;
        this.y = y;
        this.width = width;
        this.height = height;
        this.moving = moving;
        this.moveType = moveType; // 'horizontal' veya 'vertical'
        this.distance = distance;
        this.startX = x;
        this.startY = y;
        this.direction = 1;
        this.speed = 2;
        this.velocityX = 0;
        this.traveled = 0;
    }

    update() {
        if (!this.moving) return;

        if (this.moveType === 'horizontal') {
            this.velocityX = this.speed * this.direction;
            this.x += this.velocityX;
            this.traveled += Math.abs(this.velocityX);

            if (this.traveled >= this.distance) {
                this.direction *= -1;
                this.traveled = 0;
            }
        } else if (this.moveType === 'vertical') {
            this.y += this.speed * this.direction;
            this.traveled += this.speed;

            if (this.traveled >= this.distance) {
                this.direction *= -1;
                this.traveled = 0;
            }
            this.velocityX = 0;
        }
    }

    draw(cameraX, cameraY) {
        const screenX = this.x - cameraX;
        const screenY = this.y - cameraY;

        // Ana blok
        ctx.fillStyle = '#4CAF50';
        ctx.fillRect(screenX, screenY, this.width, this.height);

        // Border
        ctx.strokeStyle = '#2E7D32';
        ctx.lineWidth = 2;
        ctx.strokeRect(screenX, screenY, this.width, this.height);

        // Blok efekti
        ctx.fillStyle = 'rgba(255, 255, 255, 0.3)';
        ctx.fillRect(screenX + 2, screenY + 2, this.width - 4, 4);

        // Hareketli platform göstergesi
        if (this.moving) {
            ctx.fillStyle = '#FFD700';
            ctx.fillRect(screenX + 5, screenY + this.height + 2, this.width - 10, 2);
        }
    }
}

// Toplanabilir Eşya Sınıfı
class Collectible {
    constructor(x, y, type = 'coin') {
        this.x = x;
        this.y = y;
        this.type = type; // 'coin'
        this.size = 12;
        this.rotation = 0;
        this.bobOffset = 0;
        this.bobSpeed = 0.1;
    }

    update() {
        this.rotation += 0.05;
        this.bobOffset = Math.sin(this.rotation) * 3;
    }

    draw(cameraX, cameraY) {
        const screenX = this.x - cameraX;
        const screenY = this.y - cameraY + this.bobOffset;

        ctx.save();
        ctx.translate(screenX + this.size / 2, screenY + this.size / 2);
        ctx.rotate(this.rotation);

        // Coin çizimi
        ctx.fillStyle = '#FFD700';
        ctx.fillRect(-this.size / 2, -this.size / 2, this.size, this.size);

        ctx.strokeStyle = '#FFA500';
        ctx.lineWidth = 2;
        ctx.strokeRect(-this.size / 2, -this.size / 2, this.size, this.size);

        ctx.restore();
    }
}

// Seviye Tasarımı
const LEVELS = [
    {
        // Bölüm 1: Başlangıç
        platforms: [
            new Platform(0, 650, 100, 16), // başlangıç
            new Platform(150, 600, 100, 16),
            new Platform(300, 550, 100, 16),
            new Platform(450, 500, 150, 16, true, 'horizontal', 100),
            new Platform(700, 520, 100, 16),
            new Platform(850, 470, 100, 16),
            new Platform(1000, 420, 100, 16),
            new Platform(1150, 370, 100, 16, true, 'vertical', 80),
            new Platform(1300, 450, 150, 16),
            new Platform(1500, 350, 100, 16),
            new Platform(1650, 400, 200, 16, true, 'horizontal', 120),
            new Platform(1950, 300, 100, 16),
            new Platform(2100, 350, 100, 16),
            new Platform(2200, 200, 300, 16), // Hedef platformu
        ],
        enemies: [
            new Enemy(700, 480, 28, 28, 150),
            new Enemy(1000, 380, 28, 28, 100),
            new Enemy(1500, 310, 28, 28, 120),
        ],
        collectibles: [
            new Collectible(250, 540),
            new Collectible(400, 460),
            new Collectible(750, 480),
            new Collectible(900, 420),
            new Collectible(1050, 370),
            new Collectible(1250, 320),
            new Collectible(1550, 310),
            new Collectible(1700, 360),
            new Collectible(2000, 270),
        ],
        goal: { x: 2320, y: 150, width: 60, height: 60 }
    }
];

// Kamera Sınıfı
class Camera {
    constructor() {
        this.x = 0;
        this.y = 0;
    }

    follow(player) {
        const targetX = player.x - canvas.width / 3;
        const targetY = player.y - canvas.height / 2;

        this.x += (targetX - this.x) * 0.1;
        this.y += (targetY - this.y) * 0.1;

        if (this.x < 0) this.x = 0;
        if (this.y < 0) this.y = 0;
    }
}

// Ana Oyun Sınıfı
class Game {
    constructor() {
        this.state = 'menu'; // menu, playing, paused, gameOver, levelComplete
        this.currentLevel = 0;
        this.player = null;
        this.platforms = [];
        this.enemies = [];
        this.collectibles = [];
        this.camera = new Camera();
        this.health = 3;
        this.score = 0;
        this.coinsCollected = 0;
        this.keys = {};
        this.goalReached = false;

        this.setupEventListeners();
    }

    setupEventListeners() {
        document.addEventListener('keydown', (e) => {
            this.keys[e.key] = true;

            if (e.key === 'p' || e.key === 'P') {
                if (this.state === 'playing') {
                    this.state = 'paused';
                    this.showPauseMenu();
                } else if (this.state === 'paused') {
                    this.state = 'playing';
                    this.hidePauseMenu();
                }
            }
        });

        document.addEventListener('keyup', (e) => {
            this.keys[e.key] = false;
        });

        document.getElementById('startBtn').addEventListener('click', () => {
            this.startGame();
        });

        document.getElementById('resumeBtn').addEventListener('click', () => {
            this.state = 'playing';
            this.hidePauseMenu();
        });

        document.getElementById('restartBtn').addEventListener('click', () => {
            this.resetLevel();
        });

        document.getElementById('menuBtn').addEventListener('click', () => {
            this.goToMenu();
        });

        document.getElementById('retryBtn').addEventListener('click', () => {
            this.resetLevel();
        });

        document.getElementById('backToMenuBtn').addEventListener('click', () => {
            this.goToMenu();
        });

        document.getElementById('nextLevelBtn').addEventListener('click', () => {
            this.nextLevel();
        });

        document.getElementById('levelMenuBtn').addEventListener('click', () => {
            this.goToMenu();
        });

        // Mobil dokunmatik kontrolleri
        document.addEventListener('touchstart', (e) => {
            const touch = e.touches[0];
            const centerX = canvas.width / 2;

            if (touch.clientX < centerX) {
                this.keys['a'] = true;
            } else if (touch.clientX > centerX) {
                this.keys['d'] = true;
            }
        });

        document.addEventListener('touchend', () => {
            this.keys['a'] = false;
            this.keys['d'] = false;
        });
    }

    startGame() {
        this.state = 'playing';
        this.currentLevel = 0;
        this.health = 3;
        this.score = 0;
        this.coinsCollected = 0;
        this.loadLevel(0);
        document.getElementById('startScreen').classList.add('hidden');
    }

    loadLevel(levelIndex) {
        const levelData = LEVELS[levelIndex];

        this.platforms = levelData.platforms;
        this.enemies = levelData.enemies;
        this.collectibles = [...levelData.collectibles];

        this.player = new Player(50, 600);
        this.goalReached = false;
        this.camera = new Camera();

        this.updateHUD();
    }

    resetLevel() {
        this.loadLevel(this.currentLevel);
        this.state = 'playing';
        document.getElementById('gameOverScreen').classList.add('hidden');
        document.getElementById('levelCompleteScreen').classList.add('hidden');
    }

    nextLevel() {
        this.currentLevel++;
        if (this.currentLevel >= LEVELS.length) {
            this.currentLevel = 0; // Loop back
        }
        this.loadLevel(this.currentLevel);
        this.state = 'playing';
        document.getElementById('levelCompleteScreen').classList.add('hidden');
    }

    goToMenu() {
        this.state = 'menu';
        document.getElementById('startScreen').classList.remove('hidden');
        document.getElementById('gameOverScreen').classList.add('hidden');
        document.getElementById('levelCompleteScreen').classList.add('hidden');
        document.getElementById('pauseMenu').classList.add('hidden');
        this.health = 3;
        this.score = 0;
        this.coinsCollected = 0;
        this.updateHUD();
    }

    showPauseMenu() {
        document.getElementById('pauseMenu').classList.remove('hidden');
    }

    hidePauseMenu() {
        document.getElementById('pauseMenu').classList.add('hidden');
    }

    updateHUD() {
        document.getElementById('healthValue').textContent = this.health;
        document.getElementById('scoreValue').textContent = this.score;
        document.getElementById('coinsValue').textContent = this.coinsCollected;
        document.getElementById('levelValue').textContent = this.currentLevel + 1;
    }

    update() {
        if (this.state !== 'playing') return;

        this.player.handleInput(this.keys);
        this.player.update(this.platforms, this.enemies, this.collectibles);

        this.platforms.forEach(p => p.update());
        this.enemies.forEach(e => e.update());
        this.collectibles.forEach(c => c.update());

        // Düşmanları temizle
        this.enemies = this.enemies.filter(e => e.alive);

        // Hedef kontrolü
        const goal = LEVELS[this.currentLevel].goal;
        if (this.player.x + this.player.width > goal.x &&
            this.player.x < goal.x + goal.width &&
            this.player.y + this.player.height > goal.y &&
            this.player.y < goal.y + goal.height) {
            this.levelComplete();
        }

        // Düşme kontrolü
        if (this.player.y > canvas.height + 100) {
            this.playerHit();
        }

        this.camera.follow(this.player);
        this.updateHUD();
    }

    playerHit() {
        this.health--;
        soundManager.playDamage();

        if (this.health <= 0) {
            this.gameOver();
        } else {
            this.player.reset(LEVELS[this.currentLevel].platforms[0].x + 20,
                            LEVELS[this.currentLevel].platforms[0].y - this.player.height);
        }
    }

    levelComplete() {
        this.state = 'levelComplete';
        this.score += 500;
        document.getElementById('levelScore').textContent = this.score;
        document.getElementById('levelCoins').textContent = this.coinsCollected;
        document.getElementById('levelCompleteScreen').classList.remove('hidden');
    }

    gameOver() {
        this.state = 'gameOver';
        document.getElementById('finalScore').textContent = this.score;
        document.getElementById('finalCoins').textContent = this.coinsCollected;
        document.getElementById('gameOverScreen').classList.remove('hidden');
    }

    draw() {
        // Parallax arka plan
        ctx.fillStyle = '#87CEEB';
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // Arka plan bulutları
        ctx.fillStyle = 'rgba(255, 255, 255, 0.6)';
        for (let i = 0; i < 3; i++) {
            const cloudX = (i * 300 - this.camera.x * 0.3) % (canvas.width + 100);
            ctx.beginPath();
            ctx.arc(cloudX, 80 + i * 60, 40, 0, Math.PI * 2);
            ctx.arc(cloudX + 30, 70 + i * 60, 50, 0, Math.PI * 2);
            ctx.arc(cloudX + 60, 80 + i * 60, 40, 0, Math.PI * 2);
            ctx.fill();
        }

        // Ön plan tepeler
        ctx.fillStyle = '#34a853';
        for (let i = 0; i < 4; i++) {
            const baseX = (i * 400 - this.camera.x * 0.5) % (canvas.width + 100);
            ctx.beginPath();
            ctx.moveTo(baseX, canvas.height);
            ctx.lineTo(baseX + 100, canvas.height - 150);
            ctx.lineTo(baseX + 200, canvas.height);
            ctx.fill();
        }

        // Oyun öğelerini çiz
        if (this.state === 'playing' || this.state === 'paused') {
            this.platforms.forEach(p => p.draw(this.camera.x, this.camera.y));
            this.collectibles.forEach(c => c.draw(this.camera.x, this.camera.y));
            this.enemies.forEach(e => e.draw(this.camera.x, this.camera.y));
            this.player.draw(this.camera.x, this.camera.y);

            // Hedef çiz
            const goal = LEVELS[this.currentLevel].goal;
            const goalScreenX = goal.x - this.camera.x;
            const goalScreenY = goal.y - this.camera.y;

            // Hedef ışıltısı
            ctx.fillStyle = 'rgba(255, 215, 0, 0.3)';
            ctx.beginPath();
            ctx.arc(goalScreenX + goal.width / 2, goalScreenY + goal.height / 2,
                   goal.width * 0.7 + Math.sin(Date.now() * 0.01) * 10, 0, Math.PI * 2);
            ctx.fill();

            // Hedef kapısı
            ctx.fillStyle = '#FFD700';
            ctx.fillRect(goalScreenX, goalScreenY, goal.width, goal.height);
            ctx.strokeStyle = '#FFA500';
            ctx.lineWidth = 3;
            ctx.strokeRect(goalScreenX, goalScreenY, goal.width, goal.height);

            // Hedef simgesi (yıldız)
            ctx.fillStyle = '#FFA500';
            this.drawStar(goalScreenX + goal.width / 2, goalScreenY + goal.height / 2, 5, 12, 6);
        }
    }

    drawStar(cx, cy, spikes, outerRadius, innerRadius) {
        let rot = Math.PI / 2 * 3;
        let step = Math.PI / spikes;

        ctx.beginPath();
        ctx.moveTo(cx, cy - outerRadius);
        for (let i = 0; i < spikes; i++) {
            ctx.lineTo(cx + Math.cos(rot) * outerRadius, cy + Math.sin(rot) * outerRadius);
            rot += step;

            ctx.lineTo(cx + Math.cos(rot) * innerRadius, cy + Math.sin(rot) * innerRadius);
            rot += step;
        }
        ctx.lineTo(cx, cy - outerRadius);
        ctx.closePath();
        ctx.fill();
    }

    gameLoop() {
        this.update();
        this.draw();
        requestAnimationFrame(() => this.gameLoop());
    }
}

// Oyunu başlat
const game = new Game();
game.gameLoop();

// Pencere boyut değişimini işle
window.addEventListener('resize', () => {
    canvas.width = Math.min(1280, window.innerWidth * 0.95);
    canvas.height = Math.min(720, window.innerHeight * 0.95);
});
