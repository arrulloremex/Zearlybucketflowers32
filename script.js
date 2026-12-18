// Daftar bunga & teks bucin lucu unik untuk setiap bunga yang diklik
const flowerMessages = [
    { icon: "🌸", text: "Eits, diklik! Kamu lebih manis dari buket ini tau 🌸" },
    { icon: "🌷", text: "Jangan lupa senyum hari ini ya, biar makin estetik ✨" },
    { icon: "🌹", text: "Bunga ini mekar, sama kayak rasa sayangku ke kamu eh 🤭" },
    { icon: "🌺", text: "Order buket sekarang, gratis doa biar langgeng terus 🫶" },
    { icon: "💐", text: "Kalau bingung milih buket, pilih yang sewarna sama senyum dia aja~" },
    { icon: "🌼", text: "Ting! Pesan rahasia: kamu pantas dirayakan setiap hari! 💛" }
];

function createFloatingFlower() {
    const layer = document.getElementById('floating-flowers-layer');
    if (!layer) return;

    const item = flowerMessages[Math.floor(Math.random() * flowerMessages.length)];
    const el = document.createElement('div');
    el.className = 'floating-flower';
    el.textContent = item.icon;
    
    // Posisi horizontal acak
    el.style.left = Math.random() * 92 + 'vw';
    // Durasi jatuh acak antara 8s - 15s
    const duration = Math.random() * 7 + 8;
    el.style.animationDuration = duration + 's';
    el.style.fontSize = (Math.random() * 0.6 + 1.3) + 'rem';

    // Reaksi saat diklik pelanggan
    el.addEventListener('click', (e) => {
        showFlowerReaction(e.clientX, e.clientY, item.text, item.icon);
        el.remove();
    });

    layer.appendChild(el);

    setTimeout(() => {
        if (el.parentNode) el.remove();
    }, duration * 1000);
}

function showFlowerReaction(x, y, message, icon) {
    // Bubble Teks
    const bubble = document.createElement('div');
    bubble.className = 'flower-bubble';
    bubble.textContent = message;
    bubble.style.left = x + 'px';
    bubble.style.top = y + 'px';
    document.body.appendChild(bubble);

    setTimeout(() => bubble.remove(), 2200);

    // Mini Burst Kelopak Bunga
    for (let i = 0; i < 6; i++) {
        const petal = document.createElement('div');
        petal.className = 'mini-petal-burst';
        petal.textContent = icon;
        petal.style.left = x + 'px';
        petal.style.top = y + 'px';
        const angle = (Math.PI * 2 * i) / 6;
        const dist = 40 + Math.random() * 35;
        petal.style.setProperty('--tx', Math.cos(angle) * dist + 'px');
        petal.style.setProperty('--ty', Math.sin(angle) * dist + 'px');
        document.body.appendChild(petal);
        setTimeout(() => petal.remove(), 900);
    }
}

// Munculkan bunga berterbangan secara berkala
setInterval(createFloatingFlower, 1600);
for (let i = 0; i < 5; i++) {
    setTimeout(createFloatingFlower, i * 400);
}

// Typing Effect untuk Halaman 1
function startTypingEffect() {
    const target = document.getElementById('typing-target');
    if (!target) return;

    const phrases = [
        "Haii manis, lagi cari buket buat yang tersayang ya? 🤭",
        "Hati-hati, buket di sini bisa bikin dia senyum-senyum sendiri~",
        "Yuk pilih bunga paling cantik, sebelum diambil orang lain 🌸"
    ];
    
    let phraseIdx = 0;
    let charIdx = 0;
    let isDeleting = false;

    function type() {
        const current = phrases[phraseIdx];
        if (isDeleting) {
            target.textContent = current.substring(0, charIdx - 1);
            charIdx--;
        } else {
            target.textContent = current.substring(0, charIdx + 1);
            charIdx++;
        }

        let speed = isDeleting ? 35 : 65;

        if (!isDeleting && charIdx === current.length) {
            speed = 2000;
            isDeleting = true;
        } else if (isDeleting && charIdx === 0) {
            isDeleting = false;
            phraseIdx = (phraseIdx + 1) % phrases.length;
            speed = 500;
        }

        setTimeout(type, speed);
    }
    type();
}

document.addEventListener('DOMContentLoaded', startTypingEffect);
