
import streamlit as st
import base64
import streamlit.components.v1 as components
import random
import time
import streamlit.components.v1 as components
with open("music.mp3.mp3", "rb") as file:
    music_data = base64.b64encode(file.read()).decode()

components.html("""
<div style="text-align:center; padding:8px;">
    <audio id="bgmusic" loop>
        <source src="data:audio/mpeg;base64,MUSIC_DATA"
                type="audio/mpeg">
    </audio>

    <button id="musicBtn"
        style="background:#ff69b4; color:white;
        border:none; padding:12px 22px;
        border-radius:20px; font-weight:bold;
        cursor:pointer;">
        🎵 PUTAR MUSIK
    </button>
</div>
<script>
const music = document.getElementById("bgmusic");
const btn = document.getElementById("musicBtn");

btn.onclick = async function() {
    if (music.paused) {
        try {
            await music.play();
            btn.innerHTML = "🔊 MATIKAN MUSIK";
        } catch (error) {
            btn.innerHTML = "⚠️ MUSIK GAGAL DIPUTAR";
            console.log(error);
        }
    } else {
        music.pause();
        btn.innerHTML = "🎵 PUTAR MUSIK";
    }
};
</script>
""".replace("MUSIC_DATA", music_data), height=65)
components.html("""
<script>
const doc = window.parent.document;

if (!doc.body.dataset.soundReady) {
    doc.body.dataset.soundReady = "true";

    window.parent.playGameSound = function(type) {
        const AudioContext = window.parent.AudioContext ||
                             window.parent.webkitAudioContext;
        const ctx = new AudioContext();

        const osc = ctx.createOscillator();
        const gain = ctx.createGain();

        if (type === "wrong") {
            osc.type = "square";
            osc.frequency.value = 180;
        } else if (type === "correct") {
            osc.type = "sine";
            osc.frequency.value = 950;
        } else {
            osc.type = "sine";
            osc.frequency.value = 700;
        }

        gain.gain.value = 0.35;
        osc.connect(gain);
        gain.connect(ctx.destination);

        osc.start();
        osc.stop(ctx.currentTime + 0.25);
    };
}
</script>
""", height=0)
components.html("""
<script>
const doc = window.parent.document;

if (!doc.body.dataset.clickSoundReady) {
    doc.body.dataset.clickSoundReady = "true";

    doc.addEventListener("click", function(event) {
        const button = event.target.closest("button");

        if (!button) return;

        const AudioContext = window.parent.AudioContext ||
                             window.parent.webkitAudioContext;

        const ctx = new AudioContext();
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();

        osc.type = "sine";
        osc.frequency.value = 850;

        gain.gain.value = 0.35;

        osc.connect(gain);
        gain.connect(ctx.destination);

        osc.start();
        osc.stop(ctx.currentTime + 0.12);
    });
}
</script>
""", height=0)
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Math Rush",
    page_icon="⚡",
    layout="centered"
)

st.markdown("""
<style>

.level-card {
    background: linear-gradient(145deg, #fff0f6, #ffe0ed);
    border: 2px solid #f4a9c8;
    border-radius: 22px;
    padding: 20px 12px;
    margin-bottom: 15px;
    text-align: center;
    min-height: 220px;
    box-shadow: 0 5px 12px rgba(220, 100, 150, 0.15);
}

.level-card h3 {
    color: #d63384;
    margin: 0 0 10px 0;
}

.level-card h4 {
    color: #a83268;
    margin: 5px 0 12px 0;
}

.level-card p {
    color: #75445b;
    margin: 7px 0;
    font-size: 14px;
}

.stApp {
    background: #FFF5F8;
    color: #702C48;
}

h1, h2, h3, p, label {
    color: #702C48 !important;
}

/* Background utama */
[data-testid="stAppViewContainer"] {
    background: #FFF5F8;
}

/* Area konten */
[data-testid="stHeader"] {
    background: #FFF5F8;
}

/* Kotak informasi */
.stAlert {
    background: #FCE7F0 !important;
    color: #702C48 !important;
    border-radius: 12px;
}

/* Tombol pink soft */
.stButton button,
.stFormSubmitButton button {
    width: 100%;
    min-height: 48px;
    border-radius: 12px;
    background-color: #F4A7C3 !important;
    color: #702C48 !important;
    border: 1px solid #E98EAF !important;
    font-weight: bold;
}

/* Efek ketika tombol diarahkan */
.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #EC8FB3 !important;
    color: white !important;
    border: 1px solid #F7BBD0 !important;
}
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #101827 !important;
}
</style>
""", unsafe_allow_html=True)

# INISIALISASI PROGRES
if "unlocked_level" not in st.session_state:
    st.session_state.unlocked_level = 0

if "level_stars" not in st.session_state:
    st.session_state.level_stars = {}

if "total_score" not in st.session_state:
    st.session_state.total_score = 0

if "level_rewards" not in st.session_state:
    st.session_state.level_rewards = 0

LEVELS = [
    {"name": "Pemula", "max": 5, "target": 10, "emoji": "🌱", "reward": 50, "time": 60},
    {"name": "Dasar", "max": 7, "target": 10, "emoji": "🌼", "reward": 75, "time": 60},
    {"name": "Menengah", "max": 10, "target": 10, "emoji": "🔥", "reward": 100, "time": 60},
    {"name": "Terampil", "max": 12, "target": 10, "emoji": "⭐", "reward": 125, "time": 60},
    {"name": "Cepat", "max": 15, "target": 15, "emoji": "⚡", "reward": 150, "time": 90},
    {"name": "Mahir", "max": 20, "target": 15, "emoji": "🚀", "reward": 175, "time": 100},
    {"name": "Expert", "max": 25, "target": 15, "emoji": "💎", "reward": 200, "time": 110},
    {"name": "Master", "max": 30, "target": 20, "emoji": "👑", "reward": 250, "time": 120},
    {"name": "Legend", "max": 40, "target": 20, "emoji": "🏆", "reward": 300, "time": 150},
    {"name": "Ultimate", "max": 50, "target": 20, "emoji": "🌈", "reward": 500, "time": 180}
]


def init():
    defaults = {
        "level": 0,
        "score": 0,
        "correct": 0,
        "wrong": 0,
        "playing": False,
        "question": None,
        "answer": None,
        "start_time": 0,
        "level_complete": False,
        "time_up": False,
        "feedback": ""
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value



def new_question():
    import random

    level = LEVELS[st.session_state.level]
    operasi = random.choice(["+", "-", "×", "÷"])

    a = random.randint(1, level["max"])
    b = random.randint(1, level["max"])

    if operasi == "+":
        hasil = a + b

    elif operasi == "-":
        if a < b:
            a, b = b, a
        hasil = a - b

    elif operasi == "×":
        hasil = a * b

    else:
        hasil = a * b
        a = hasil
        operasi = "÷"

    soal_baru = (a, operasi, b)

    if (
        "last_question" in st.session_state
        and soal_baru == st.session_state.last_question
    ):
        return new_question()

    st.session_state.last_question = soal_baru
    st.session_state.question = f"{a} {operasi} {b}"
    st.session_state.answer = hasil


    # Menyimpan pertanyaan dan jawaban
    st.session_state.question = f"{a} × {b}"
    st.session_state.answer = a * b

    st.session_state.last_question = soal_baru
    st.session_state.num1 = a
    st.session_state.num2 = b
    st.session_state.answer = a * b

def start_game(level_index):
    st.session_state.level = level_index
    st.session_state.score = 0
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.playing = True
    st.session_state.level_complete = False
    st.session_state.time_up = False
    st.session_state.start_time = time.time()
    st.session_state.feedback = ""
    new_question()

def back_to_menu():
    st.session_state.playing = False
    st.session_state.level_complete = False
    st.session_state.time_up = False

init()

st.markdown("""
<div class="math-header">
    <div class="bubble-decoration">🫧 ✨ 🩷</div>
    <h1>⚡ MATH RUSH ⚡</h1>
    <p>Tantangan Kecepatan Perkalian Matematika</p>
    <div class="bubble-decoration">🌸 🫧 🌷</div>
</div>
""", unsafe_allow_html=True)

# PILIH LEVEL
if (
    not st.session_state.playing
    and not st.session_state.level_complete
    and not st.session_state.time_up
):

    st.markdown(
        "<h2 style='text-align:center'>Selamat Datang!</h2>",
        unsafe_allow_html=True
    )

   
    st.write("Pilih level permainan yang ingin kamu coba.")
    st.markdown("---")

   
    for i in range(0, len(LEVELS), 2):
        cols = st.columns(2)

        for j in range(2):
            level_index = i + j

            if level_index < len(LEVELS):
                level = LEVELS[level_index]

                with cols[j]:
                    st.markdown(
                        f"""
                        <div class="level-card">
                            <h3>{level['emoji']} LEVEL {level_index + 1}</h3>
                            <h4>{level['name'].upper()}</h4>
                            <p>➕ Penjumlahan</p>
                            <p>➖ Pengurangan</p>
                            <p>✖️ Perkalian</p>
                            <p>➗ Pembagian</p>
                            <p>📝 {level['target']} soal</p>
                            <p>⏱️ {level['time']} detik</p>
                            <p>🏆 {level['reward']} poin</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    if st.button(
                        f"🌸 PILIH LEVEL {level_index + 1}",
                        key=f"level_{level_index}",
                        use_container_width=True
                    ):
                        start_game(level_index)
                        st.rerun()


    st.markdown("---")
    st.info("⏱️ Waktu permainan berbeda pada setiap level.")


# PERMAINAN
if st.session_state.playing:
    level = LEVELS[st.session_state.level]

    remaining = level["time"] - int(
        time.time() - st.session_state.start_time
    )

    if remaining <= 0:
        st.session_state.playing = False
        st.session_state.time_up = True
        st.rerun()

    st_autorefresh(interval=1000, key="timer")

    st.subheader(
        f"{level['emoji']} Level {st.session_state.level + 1}: {level['name']}"
    )

    st.subheader(
        f"{level['emoji']} Level {st.session_state.level + 1}: {level['name']}"
    )

    col1, col2 = st.columns(2)
    col1.metric("⏱ Waktu", f"{remaining} detik")
    col2.metric("🏆 Skor", st.session_state.score)

    st.progress(
        min(st.session_state.correct / level["target"], 1.0)
    )

    st.write(
        f"Target: {level['target']} soal benar"
    )

    st.markdown("---")

    st.markdown(
        f"<h1 style='text-align:center;font-size:55px'>"
        f"{st.session_state.question} = ?</h1>",
        unsafe_allow_html=True
    )

    with st.form("answer_form"):
        answer = st.number_input(
            "Masukkan jawaban:",
            min_value=0,
            step=1
        )

        submit = st.form_submit_button("KIRIM JAWABAN")

    if submit:
        if answer == st.session_state.answer:
            st.session_state.score += 10
            st.session_state.correct += 1
            st.session_state.feedback = "✅ Jawaban benar!"
        else:
            st.session_state.wrong += 1
            st.session_state.feedback = "❌ Jawaban belum tepat!"

        if st.session_state.correct >= level["target"]:
            st.session_state.playing = False
            st.session_state.level_complete = True
        else:
            new_question()

        st.rerun()

    st.write(st.session_state.feedback)
if st.session_state.feedback == "✅ Jawaban benar!":
    components.html("""
    <script>
    const ctx = new (window.parent.AudioContext || window.parent.webkitAudioContext)();
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();

    osc.type = "sine";
    osc.frequency.value = 1000;
    gain.gain.value = 0.5;

    osc.connect(gain);
    gain.connect(ctx.destination);

    osc.start();
    osc.stop(ctx.currentTime + 0.3);
    </script>
    """, height=0)

elif st.session_state.feedback == "❌ Jawaban belum tepat!":
    components.html("""
    <script>
    const ctx = new (window.parent.AudioContext || window.parent.webkitAudioContext)();

    const osc = ctx.createOscillator();
    const gain = ctx.createGain();

    osc.type = "square";
    osc.frequency.setValueAtTime(250, ctx.currentTime);
    osc.frequency.setValueAtTime(140, ctx.currentTime + 0.15);

    gain.gain.setValueAtTime(0.7, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.45);

    osc.connect(gain);
    gain.connect(ctx.destination);

    osc.start();
    osc.stop(ctx.currentTime + 0.45);
    </script>
    """, height=0)
col1, col2 = st.columns(2)
col1.metric("Benar", st.session_state.correct)
col2.metric("Salah", st.session_state.wrong)

# LEVEL SELESAI
if st.session_state.level_complete:

    st.success("🎉 SELAMAT! LEVEL BERHASIL DISELESAIKAN!")

    st.metric("Skor", st.session_state.score)

    if st.session_state.level == 3:
        st.title("🏆 KAMU MASTER PERKALIAN!")

    else:
        next_index = st.session_state.level + 1

        if st.button("LANJUT KE LEVEL BERIKUTNYA"):
            start_game(next_index)
            st.rerun()

    if st.button("KEMBALI PILIH LEVEL"):
        back_to_menu()
        st.rerun()

# WAKTU HABIS
if st.session_state.time_up:

    st.error("⏰ Waktu habis!")

    st.write(f"Jawaban benar: {st.session_state.correct}")
    st.write(f"Jawaban salah: {st.session_state.wrong}")
    st.metric("Skor akhir", st.session_state.score)

    if st.button("COBA LAGI"):
        start_game(st.session_state.level)
        st.rerun()

    if st.button("PILIH LEVEL LAIN"):
        back_to_menu()
        st.rerun()
