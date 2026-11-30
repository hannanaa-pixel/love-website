from flask import Flask, render_template_string
import os

app = Flask(__name__)

HTML = r"""
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>LOVE.exe ♡</title>

<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Playfair+Display:wght@400;500;600;700&display=swap');

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    background: #170f19;
    color: #f8eaf0;
    font-family: 'DM Sans', sans-serif;
    overflow-x: hidden;
}

nav {
    position: fixed;
    top: 0;
    width: 100%;
    padding: 20px 8%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(23,15,25,.93);
    backdrop-filter: blur(12px);
    z-index: 100;
}

.logo {
    color: #e9a4c1;
    font-family: 'Playfair Display', serif;
    font-size: 20px;
}

.nav-links {
    display: flex;
    gap: 22px;
}

.nav-links a {
    color: #d9c2ce;
    text-decoration: none;
    font-size: 12px;
}

.nav-links a:hover {
    color: #f4a6c7;
}

.hero {
    min-height: 100vh;
    padding: 150px 20px 70px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    background: radial-gradient(ellipse at center, #46243c, #170f19 70%);
}

.label {
    color: #d88eae;
    font-size: 10px;
    letter-spacing: 4px;
    margin-bottom: 25px;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif;
}

.hero h1 {
    font-size: clamp(43px, 8vw, 80px);
    line-height: 1.2;
}

.hero h1 span {
    color: #e9a4c1;
    font-style: italic;
}

.subtext, .paragraph {
    max-width: 600px;
    color: #c4aeba;
    line-height: 2;
    font-size: 14px;
    margin-top: 25px;
}

button {
    cursor: pointer;
    font-family: inherit;
    transition: .3s;
}

button:hover {
    transform: translateY(-4px);
    filter: brightness(1.2);
}

.hero button, .penutup button {
    border: 1px solid #d98eae;
    color: white;
    background: #9f5478;
    border-radius: 40px;
    padding: 15px 30px;
    margin-top: 35px;
}

.scroll-text {
    margin-top: 90px;
    color: #a88999;
    letter-spacing: 3px;
    font-size: 10px;
}

.section {
    min-height: 75vh;
    padding: 120px 8%;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    scroll-margin-top: 65px;
}

.section h2, .penutup h2 {
    font-size: clamp(30px, 5vw, 48px);
    color: #f0c0d5;
}

.hiasan {
    font-size: 55px;
    color: #df91b3;
    margin-top: 35px;
}

.surat-section, .pertanyaan {
    background: #211623;
}

.amplop {
    margin-top: 40px;
    width: 260px;
    padding: 35px 20px;
    background: #58334b;
    border: 1px solid #a56b8a;
    border-radius: 15px;
    cursor: pointer;
    transition: .4s;
}

.amplop:hover {
    transform: scale(1.06);
    box-shadow: 0 0 30px #df91b344;
}

.amplop-icon {
    font-size: 55px;
    margin-bottom: 15px;
}

.amplop p {
    font-size: 12px;
    color: #ffe4ef;
}

.kertas {
    background: #fff1f5;
    color: #633e50;
    max-width: 550px;
    padding: 35px;
    border-radius: 12px;
    margin-top: 30px;
    line-height: 2;
    text-align: left;
    animation: muncul .7s ease;
}

.kertas h3 {
    margin-bottom: 20px;
    font-size: 24px;
}

.kertas p {
    margin-bottom: 15px;
}

.tanda-tangan {
    text-align: right;
    font-style: italic;
}

.hidden {
    display: none !important;
}

.kartu-container {
    width: 100%;
    max-width: 900px;
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 18px;
    margin-top: 45px;
}

.kartu {
    text-align: left;
    padding: 30px;
    background: #2b1d2b;
    border: 1px solid #654259;
    border-radius: 15px;
    cursor: pointer;
    transition: .3s;
}

.kartu:hover {
    background: #44283c;
    transform: translateY(-7px);
}

.kartu span {
    color: #df91b3;
    font-size: 11px;
}

.kartu h3 {
    font-size: 22px;
    margin: 20px 0 10px;
}

.kartu p {
    color: #c6a6b6;
    font-size: 12px;
    line-height: 1.8;
}

.pesan-container {
    display: flex;
    gap: 20px;
    margin: 40px 0;
}

.kotak-pesan {
    width: 90px;
    height: 90px;
    border: 1px solid #bd789a;
    background: #40253b;
    color: #f1b5d0;
    font-size: 35px;
    border-radius: 15px;
}

.kotak-pesan:hover {
    background: #854767;
}

.hasil-pesan, .jawaban {
    max-width: 500px;
    color: #f1b5d0;
    line-height: 1.8;
    padding: 20px;
}

.pilihan {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 12px;
    margin-top: 30px;
}

.pilihan button {
    background: #42273b;
    color: #f8d9e7;
    border: 1px solid #93617c;
    padding: 13px 20px;
    border-radius: 30px;
}

.penutup {
    min-height: 100vh;
    padding: 100px 20px 40px;
    text-align: center;
    display: flex;
    align-items: center;
    flex-direction: column;
    justify-content: center;
    background: radial-gradient(ellipse, #49263f, #170f19 70%);
}

.hati-besar {
    font-size: 85px;
    color: #e78bb1;
    animation: detak 1.5s infinite;
    margin-bottom: 30px;
}

.penutup p {
    max-width: 500px;
    color: #d0b3c1;
    line-height: 2;
    margin-top: 20px;
}

.penutup .akhir {
    color: #f0b0ce;
    font-family: 'Playfair Display', serif;
    font-size: 22px;
}

footer {
    margin-top: 90px;
    font-size: 9px;
    line-height: 2.5;
    letter-spacing: 3px;
    color: #a88999;
}

.hati-terbang {
    position: fixed;
    bottom: -30px;
    color: #dc87ad;
    pointer-events: none;
    z-index: 200;
    animation: terbang 6s linear forwards;
}

@keyframes detak {
    50% { transform: scale(1.2); }
}

@keyframes muncul {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes terbang {
    to {
        transform: translateY(-110vh) rotate(360deg);
        opacity: 0;
    }
}

@media(max-width:600px) {
    nav { padding: 15px 5%; }
    .nav-links { gap: 10px; }
    .nav-links a { font-size: 10px; }
    .logo { font-size: 15px; }
    .kartu-container { grid-template-columns: 1fr; }
    .section { padding: 100px 7%; }
    .kertas { padding: 23px; }
    .pesan-container { gap: 10px; }
    .kotak-pesan { width: 75px; height: 75px; }
}
</style>
</head>

<body>

<nav>
    <div class="logo">LOVE.exe ♡</div>
    <div class="nav-links">
        <a href="#beranda">Beranda</a>
        <a href="#surat">Surat</a>
        <a href="#alasan">Alasan</a>
        <a href="#pesan">Pesan</a>
    </div>
</nav>

<section id="beranda" class="hero">
    <p class="label">SEBUAH HALAMAN KECIL TENTANG RASA</p>
    <h1>Untuk seseorang<br>yang <span>istimewa.</span></h1>
    <p class="subtext">
        Ada sesuatu yang ingin kusampaikan.
        Mungkin tidak banyak, tetapi semoga bisa membuatmu tersenyum.
    </p>
    <button onclick="masuk()">Mulai Membaca ♡</button>
    <div class="scroll-text">GULIR PERLAHAN ↓</div>
</section>

<section id="sambutan" class="section">
    <p class="label">01 — SEBUAH SAPAAN</p>
    <h2>Hai, kamu. ♡</h2>
    <p class="paragraph">
        Selamat datang di halaman kecil ini.
        Aku tidak tahu kapan kamu membacanya,
        tetapi aku berharap kamu sedang dalam keadaan baik.
    </p>
    <p class="paragraph">
        Halaman ini dibuat dengan sedikit kreativitas,
        beberapa kata, dan banyak sekali perasaan.
        Jadi, luangkan waktumu sebentar, ya.
    </p>
    <div class="hiasan">♡</div>
</section>

<section id="surat" class="section surat-section">
    <p class="label">02 — SESUATU UNTUKMU</p>
    <h2>Ada surat untukmu.</h2>
    <p class="paragraph">
        Tidak semua hal mudah diucapkan secara langsung.
        Terkadang, tulisan bisa menyampaikan sesuatu
        yang sulit diungkapkan oleh suara.
    </p>

    <div class="amplop" onclick="bukaSurat()">
        <div class="amplop-icon">💌</div>
        <p id="teks-amplop">Ketuk untuk membuka surat</p>
    </div>

    <div id="isi-surat" class="kertas hidden">
        <h3>Untukmu, seseorang yang istimewa.</h3>
        <p>
            Aku hanya ingin mengatakan bahwa keberadaanmu
            adalah sesuatu yang patut dihargai.
        </p>
        <p>
            Semoga hari-harimu dipenuhi hal-hal baik.
            Semoga kamu selalu menemukan alasan untuk tersenyum,
            bahkan ketika dunia terasa sedikit melelahkan.
        </p>
        <p>
            Jangan pernah merasa bahwa dirimu tidak berarti.
            Kamu tetap berharga, bahkan pada hari-hari
            ketika kamu merasa tidak melakukan apa-apa.
        </p>
        <p class="tanda-tangan">Dengan penuh kehangatan, ♡</p>
    </div>
</section>

<section id="alasan" class="section">
    <p class="label">03 — HAL-HAL KECIL</p>
    <h2>Beberapa alasan untuk tersenyum.</h2>
    <p class="paragraph">
        Terkadang, hal sederhana memiliki arti yang luar biasa.
        Coba tekan setiap kartu di bawah ini.
    </p>

    <div class="kartu-container">
        <div class="kartu" onclick="pesanKartu(this, 'Senyummu bisa menjadi hal sederhana yang membuat hari terasa lebih baik.')">
            <span>01</span><h3>Sebuah senyuman</h3>
            <p>Klik untuk membaca ♡</p>
        </div>
        <div class="kartu" onclick="pesanKartu(this, 'Kamu tidak harus sempurna untuk menjadi seseorang yang berharga.')">
            <span>02</span><h3>Dirimu sendiri</h3>
            <p>Klik untuk membaca ♡</p>
        </div>
        <div class="kartu" onclick="pesanKartu(this, 'Hal-hal kecil yang kamu lakukan mungkin berarti lebih dari yang kamu bayangkan.')">
            <span>03</span><h3>Hal sederhana</h3>
            <p>Klik untuk membaca ♡</p>
        </div>
        <div class="kartu" onclick="pesanKartu(this, 'Semoga kamu selalu dikelilingi orang-orang yang menghargai keberadaanmu.')">
            <span>04</span><h3>Keberadaanmu</h3>
            <p>Klik untuk membaca ♡</p>
        </div>
    </div>
</section>

<section id="pesan" class="section">
    <p class="label">04 — PESAN TERSEMBUNYI</p>
    <h2>Ada sesuatu yang tersembunyi.</h2>
    <p class="paragraph">
        Aku menyimpan beberapa pesan kecil di sini.
        Pilih salah satu kotak untuk menemukannya.
    </p>

    <div class="pesan-container">
        <button class="kotak-pesan" onclick="bukaPesan(0)">♡</button>
        <button class="kotak-pesan" onclick="bukaPesan(1)">♡</button>
        <button class="kotak-pesan" onclick="bukaPesan(2)">♡</button>
    </div>

    <div id="hasil-pesan" class="hasil-pesan">
        Pilih salah satu pesan di atas.
    </div>
</section>

<section class="section pertanyaan">
    <p class="label">05 — SEBELUM KITA SELESAI</p>
    <h2>Satu pertanyaan kecil.</h2>
    <p class="paragraph">
        Jika hari ini terasa berat, apa yang paling kamu butuhkan?
    </p>

    <div class="pilihan">
        <button onclick="jawab('Pelukan hangat untukmu. Jangan lupa beristirahat, ya. ♡')">Pelukan hangat</button>
        <button onclick="jawab('Semoga kamu menemukan seseorang yang mau mendengarkan ceritamu.')">Seseorang untuk bercerita</button>
        <button onclick="jawab('Semoga besok menjadi hari yang jauh lebih baik.')">Hari yang lebih baik</button>
    </div>
    <div id="jawaban" class="jawaban"></div>
</section>

<section class="penutup">
    <div class="hati-besar">♥</div>
    <h2>Sampai di sini, ya.</h2>
    <p>
        Terima kasih sudah meluangkan waktumu
        untuk membaca halaman kecil ini.
    </p>
    <p class="akhir">Semoga kamu selalu bahagia. ♡</p>
    <button onclick="kembaliKeAtas()">Kembali ke awal ↑</button>

    <footer>
        DIBUAT DENGAN PENUH KASIH SAYANG · 2026
        <br>LOVE.exe
    </footer>
</section>

<script>
function masuk() {
    document.getElementById("sambutan").scrollIntoView({
        behavior: "smooth"
    });
}

function bukaSurat() {
    const surat = document.getElementById("isi-surat");
    const teks = document.getElementById("teks-amplop");

    surat.classList.toggle("hidden");

    if (surat.classList.contains("hidden")) {
        teks.innerText = "Ketuk untuk membuka surat";
    } else {
        teks.innerText = "Surat telah terbuka ♡";
        surat.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });
    }
}

function pesanKartu(kartu, pesan) {
    kartu.querySelector("p").innerText = pesan;
    kartu.style.background = "#60364f";
}

const pesanRahasia = [
    "Kamu tidak perlu menjadi sempurna untuk dicintai. ♡",
    "Jangan lupa bahwa dirimu juga pantas mendapatkan kebahagiaan.",
    "Terima kasih sudah menjadi dirimu sendiri. Itu sudah cukup."
];

function bukaPesan(index) {
    document.getElementById("hasil-pesan").innerText =
        pesanRahasia[index];

    document.querySelectorAll(".kotak-pesan").forEach((kotak, i) => {
        kotak.innerText = i === index ? "♥" : "♡";
    });
}

function jawab(pesan) {
    document.getElementById("jawaban").innerText = pesan;
}

function kembaliKeAtas() {
    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}

function buatHati() {
    const hati = document.createElement("div");

    hati.className = "hati-terbang";
    hati.innerText = "♥";
    hati.style.left = Math.random() * 100 + "vw";
    hati.style.fontSize = (12 + Math.random() * 20) + "px";
    hati.style.animationDuration = (4 + Math.random() * 4) + "s";

    document.body.appendChild(hati);

    setTimeout(() => hati.remove(), 8000);
}

setInterval(buatHati, 900);
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    print("=" * 40)
    print("       LOVE.exe BERHASIL DIMULAI")
    print("=" * 40)
    print("Buka browser: http://127.0.0.1:5000")
    app.run(debug=True)
