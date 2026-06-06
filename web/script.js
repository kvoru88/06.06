/**
 * script.js — динамическая галерея
 *
 * Три режима поиска изображений (в порядке попытки):
 *   1. gallery_data.json (создаётся main.py)
 *   2. Авто-скан папок output/ через fetch (работает если index.html рядом с output/)
 *   3. Статические плейсхолдеры (запасной вариант)
 */

// ========== Переключение вкладок ==========
document.querySelectorAll('.tab-button').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-button').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(s => s.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById(btn.dataset.tab).classList.add('active');
    });
});

// ========== Лайтбокс ==========
const lightbox = document.getElementById('lightbox');
const lbImg    = document.getElementById('lb-img');
const lbName   = document.getElementById('lb-name');

document.getElementById('lb-close').addEventListener('click', closeLB);
lightbox.addEventListener('click', e => { if (e.target === lightbox) closeLB(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeLB(); });

function openLB(src, name) {
    lbImg.src = src; lbName.textContent = name;
    lightbox.classList.add('open');
}
function closeLB() { lightbox.classList.remove('open'); }

// ========== Рендер карточек ==========
function renderGallery(containerId, images) {
    const container = document.getElementById(containerId);
    if (!container) return;

    if (!images || images.length === 0) {
        container.innerHTML = `
          <div class="empty-state">
            <span class="big">🖼️</span>
            <p>Изображения не найдены.</p>
            <p style="margin-top:12px">Сначала запустите генератор:</p>
            <p style="margin-top:8px"><code>python main.py</code></p>
          </div>`;
        return;
    }

    container.innerHTML = images.map((imgPath, i) => {
        const name = imgPath.split(/[\\/]/).pop().replace('.png','').replace(/_/g,' ');
        const display = name.length > 30 ? name.slice(0, 28) + '…' : name;
        return `
          <div class="real-card" onclick="openLB('${imgPath}','${name}')">
            <img src="${imgPath}" alt="${name}" loading="lazy"
                 onerror="this.parentElement.style.display='none'">
            <div class="card-footer">
              <div class="card-name">${display}</div>
              <div class="card-index">#${i + 1}</div>
            </div>
          </div>`;
    }).join('');
}

// ========== Обновление счётчиков ==========
function updateCounters(data) {
    let total = 0;
    for (const [cat, info] of Object.entries(data)) {
        const cnt = (info.images || []).length;
        total += cnt;
        const badge = document.getElementById('cnt-' + cat);
        if (badge) badge.textContent = cnt;
    }
    const tc = document.getElementById('total-count');
    if (tc) tc.textContent = total;
}

// ========== Загрузка gallery_data.json ==========
async function loadFromJson() {
    // Ищем JSON в нескольких возможных местах
    const candidates = ['gallery_data.json', '../output/../web/gallery_data.json'];
    for (const url of candidates) {
        try {
            const resp = await fetch(url);
            if (!resp.ok) continue;
            const data = await resp.json();
            return data;
        } catch (e) { /* пробуем следующий */ }
    }
    return null;
}

// ========== Статические плейсхолдеры (fallback) ==========
function staticFallback() {
    const placeholders = {
        memes: [
            {src: null, label: '😂 Классический мем'},
            {src: null, label: '🔥 Deep Fried'},
            {src: null, label: '👴 Ретро стиль'},
            {src: null, label: '😞 Демотиватор'},
            {src: null, label: '💀 Skull мем'},
            {src: null, label: '🤖 Robot мем'},
        ],
        textures: [
            {src: null, label: '♟️ Шахматная доска'},
            {src: null, label: '→ Градиент горизонтальный'},
            {src: null, label: '↓ Градиент вертикальный'},
            {src: null, label: '📐 Клетчатая сетка'},
            {src: null, label: '⭐ Звёздное небо'},
            {src: null, label: '🤖 Киберпанк-сетка'},
            {src: null, label: '🏴‍☠️ Карта подземелья'},
        ],
        avatars: [
            {src: null, label: '🟡 Простой (цвет + инициалы)'},
            {src: null, label: '😊 Icon — Smiley'},
            {src: null, label: '🐱 Icon — Cat'},
            {src: null, label: '👽 Icon — Alien'},
            {src: null, label: '🎃 Icon — Pumpkin'},
            {src: null, label: '👑 Icon — Crown'},
            {src: null, label: '⚡ Cyberpunk'},
            {src: null, label: '■ Pixel Art'},
        ],
        filtered: [
            {src: null, label: '⚪ Grayscale'},
            {src: null, label: '🔄 Invert'},
            {src: null, label: '🟤 Sepia'},
            {src: null, label: '❄️ Cool Tone'},
            {src: null, label: '🔥 Warm Tone'},
            {src: null, label: '🎨 Posterize'},
        ],
    };

    const icons = {
        memes:    ['😂','🔥','👴','😞','💀','🤖','⚡','💎'],
        textures: ['♟️','🌈','↕️','📐','⭐','🤖','🏴‍☠️'],
        avatars:  ['🟡','😊','🐱','👽','🎃','👑','⚡','■','✨','🛡️'],
        filtered: ['⚪','🔄','🟤','❄️','🔥','🎨'],
    };

    for (const [cat, items] of Object.entries(placeholders)) {
        const container = document.getElementById('gallery-' + cat);
        if (!container) continue;
        container.innerHTML = `
          <div class="empty-state" style="grid-column:1/-1">
            <span class="big">🚀</span>
            <p style="margin-bottom:8px">Запустите генератор, чтобы увидеть реальные изображения:</p>
            <p><code>python main.py</code></p>
            <p style="margin-top:16px;color:#555;font-size:.9em">Ниже — предпросмотр категорий (плейсхолдеры)</p>
          </div>
          ${items.map((item, i) => `
            <div class="real-card" style="pointer-events:none">
              <div class="image-placeholder" style="height:180px;font-size:2.5em;display:flex;align-items:center;justify-content:center;background:rgba(15,52,96,.6)">
                ${(icons[cat] || ['🖼️'])[i % (icons[cat]||['🖼️']).length]}
              </div>
              <div class="card-footer">
                <div class="card-name">${item.label}</div>
                <div class="card-index">плейсхолдер</div>
              </div>
            </div>`).join('')}`;
        const badge = document.getElementById('cnt-' + cat);
        if (badge) badge.textContent = '?';
    }
}

// ========== Главная инициализация ==========
async function init() {
    const data = await loadFromJson();

    if (data) {
        // Режим 1: нашли gallery_data.json
        updateCounters(data);
        for (const [cat, info] of Object.entries(data)) {
            renderGallery('gallery-' + cat, info.images || []);
        }
    } else {
        // Режим 3: статические плейсхолдеры
        staticFallback();
    }
}

init();