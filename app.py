
import streamlit as st
import random
import time
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Math Rush",
    page_icon="⚡",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #101827;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton button {
    width: 100%;
    border-radius: 12px;
    height: 45px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

LEVELS = [
    {"name": "Pemula", "max": 5, "target": 5},
    {"name": "Menengah", "max": 10, "target": 10},
    {"name": "Sulit", "max": 20, "target": 15},
    {"name": "Master", "max": 50, "target": 20}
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
        "finished": False,
        "unlocked": 0,
        "feedback": ""
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def new_question():
    maximum = LEVELS[st.session_state.level]["max"]
    a = random.randint(1, maximum)
    b = random.randint(1, maximum)

    st.session_state.question = f"{a} × {b}"
    st.session_state.answer = a * b

def start_game():
    st.session_state.score = 0
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.level = 0
    st.session_state.playing = True
    st.session_state.finished = False
    st.session_state.start_time = time.time()
    st.session_state.feedback = ""
    new_question()

def next_level():
    st.session_state.level += 1
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.start_time = time.time()
    st.session_state.feedback = ""
    new_question()

init()

st.title("⚡ MATH RUSH")
st.caption("Tantangan kecepatan perkalian matematika")

if not st.session_state.playing and not st.session_state.finished:

    st.markdown("## Selamat Datang!")
    st.write("Uji kemampuan perkalianmu dan selesaikan semua level.")

    st.info("""
    🌱 Pemula: Perkalian 1–5
    🔥 Menengah: Perkalian 1–10
    🚀 Sulit: Perkalian 1–20
    👑 Master: Perkalian 1–50
    """)

    if st.button("▶ MULAI PERMAINAN"):
        start_game()
        st.rerun()

if st.session_state.playing:

    remaining = 60 - int(
        time.time() - st.session_state.start_time
    )

    if remaining <= 0:
        st.session_state.playing = False
        st.session_state.feedback = "Waktu habis!"
        st.rerun()

    st_autorefresh(interval=1000, key="timer")

    level = LEVELS[st.session_state.level]

    st.subheader(
        f"Level {st.session_state.level + 1}: {level['name']}"
    )

    col1, col2 = st.columns(2)

    col1.metric("⏱ Waktu", f"{remaining} detik")
    col2.metric("🏆 Skor", st.session_state.score)

    st.progress(
        st.session_state.correct / level["target"]
    )

    st.write(
        f"Target: {level['target']} jawaban benar"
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

            new_question()

            if st.session_state.correct >= level["target"]:
                st.session_state.playing = False
                st.session_state.unlocked = max(
                    st.session_state.unlocked,
                    st.session_state.level + 1
                )

            st.rerun()

    st.write(st.session_state.feedback)

    col1, col2 = st.columns(2)

    col1.metric("Benar", st.session_state.correct)
    col2.metric("Salah", st.session_state.wrong)

    if st.session_state.correct >= level["target"]:
        st.success("🎉 Level berhasil diselesaikan!")

        if st.session_state.level == 3:
            st.session_state.finished = True
            st.success("🏆 KAMU MASTER PERKALIAN!")
            if st.button("Lihat hasil akhir"):
                st.rerun()
        else:
            if st.button("Lanjut ke Level Berikutnya"):
                next_level()
                st.rerun()

    elif remaining <= 0:
        st.error("Waktu habis!")

if st.session_state.finished:
    st.title("🏆 SELAMAT!")
    st.subheader("Kamu berhasil menyelesaikan semua level!")
    st.metric("Total Skor", st.session_state.score)

    if st.button("Main Lagi"):
        st.session_state.finished = False
        start_game()
        st.rerun()

if not st.session_state.playing and not st.session_state.finished:
    if st.session_state.unlocked > 0:
        st.info("Kamu bisa mencoba permainan kembali dari awal.")
