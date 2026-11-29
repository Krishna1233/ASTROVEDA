
import streamlit as st

st.set_page_config(
    page_title="ASTROVEDA",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080E20, #14213D);
    color: #F5EAD1;
}

h1, h2, h3 {
    color: #D9B76E !important;
}

p, label, span {
    color: #F5EAD1;
}

div.stButton > button {
    background: linear-gradient(90deg, #B89142, #E5CC85);
    color: #10182C;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
    min-height: 45px;
}

div.stButton > button:hover {
    background: #F0D995;
    color: #10182C;
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h1 style='text-align:center;'>✦ ASTROVEDA ✦</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='text-align:center;'>एस्ट्रोवेदा</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#D9B76E;'>"
    "ANCIENT WISDOM • PERSONAL INSIGHTS"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

st.markdown("## Welcome to ASTROVEDA")

st.write(
    "Explore the connection between numbers, "
    "planetary wisdom and your personal journey."
)

st.markdown("### Explore Our Services")

col1, col2 = st.columns(2)

with col1:
    st.info("🔢 Numerology")
    st.write("Discover your Mulank, Bhagyank and Name Number.")

with col2:
    st.info("🌌 Astrology")
    st.write("Explore traditional planetary and zodiac knowledge.")

col3, col4 = st.columns(2)

with col3:
    st.info("🔷 Lo Shu Grid")
    st.write("Explore number patterns and missing numbers.")

with col4:
    st.info("📄 Personal Reports")
    st.write("Generate downloadable personalized PDF reports.")

st.divider()

st.markdown("### Begin Your Journey")

if st.button("✨ Explore ASTROVEDA"):
    st.success("Welcome! Your Astro-Numerology journey begins here.")

st.divider()

st.caption(
    "ASTROVEDA | Numerology • Astrology • Personal Insights"
)
