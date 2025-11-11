import streamlit as st
import random
import time

# Ryhmien salasanat (kirjainkoolla ei väliä)
passwords = {
    "A": "tanssija",
    "B": "lumikasa",
    "C": "kirjasto",
    "D": "pelikone",
    "E": "ristikko",
    "F": "tulipalo",
    "G": "kuningas",
    "H": "kesäloma"
}

# CSS tyylit liikkuville palloille
st.markdown("""
<style>
@keyframes move {
    0% {transform: translate(0, 0);}
    50% {transform: translate(50px, 50px);}
    100% {transform: translate(0, 0);}
}
.ball {
    width: 50px;
    height: 50px;
    border-radius: 50%;
    position: absolute;
    animation: move 5s infinite;
}
</style>
""", unsafe_allow_html=True)

# Näytetään satunnaisia palloja
for i in range(10):
    color = random.choice(["red", "blue", "green", "purple", "orange", "pink"])
    top = random.randint(50, 400)
    left = random.randint(50, 600)
    st.markdown(f'<div class="ball" style="background:{color}; top:{top}px; left:{left}px;"></div>', unsafe_allow_html=True)

st.title("🎟 Porin Helluntaikirkon Sisäänpääsy")

# Valitse ryhmä
group = st.selectbox("Valitse ryhmä (A-H):", list(passwords.keys()))

# Syötä salasana
password_input = st.text_input("Syötä ryhmän salasana:")

# Tarkistus
if st.button("Kirjaudu"):
    if password_input.lower() == passwords[group].lower():
        st.balloons()  # Konfetti-animaatio
        st.success("✅ Salasana oikein!")
        st.markdown("""
        <div style="text-align:center; padding:20px; border:5px solid #ff69b4; border-radius:15px; background:linear-gradient(45deg, #ff69b4, #87ceeb); color:white; font-size:24px;">
            🎫 SISÄÄNPÄÄSYLIPPU 🎫<br>
            <b>Porin Helluntaikirkko</b><br>
            Ryhmä: {group}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.error("❌ Väärä salasana!")
