
import streamlit as st

st.set_page_config(
    page_title="A Little Surprise",
    page_icon="🌙",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}

h1, h2, p, label {
    color: white !important;
    text-align: center;
}

div.stButton > button {
    background-color: #b8a9ff;
    color: #1a1535;
    border-radius: 20px;
    border: none;
    width: 100%;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #d4caff;
    color: #1a1535;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🌙 Now the fun begins :)</h1>",
            unsafe_allow_html=True)

st.markdown(
    "<p>Go to our favorite place to waste time at night.</p>",
    unsafe_allow_html=True
)

st.write("")

pw = st.text_input(
    "Enter the password:",
    type="password",
    placeholder="Your secret password..."
)

if st.button("Unlock your surprise"):
    if pw == "typeshi67onbaby":
        st.success(
            "Your gift is in a place that was once a very hot box."
        )
    else:
        st.error("Wrong password. Try again :)")
