import streamlit as st
from chatbot_model import chatbot
from PIL import Image

# -------------------------
# Cover image
# -------------------------
image = Image.open("png_file.png")  # আপনার image path
st.image(image, use_column_width=True)

st.title("🤖 Mahfuz Assistant")
st.write("স্বাগতম! নিচে টাইপ করুন এবং Enter চাপুন।")

# -------------------------
# Initialize chat history
# -------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------
# User input
# -------------------------
user_input = st.text_input("You:")

if user_input:
    response = chatbot(user_input)
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Bot", response))

    # Goodbye handling
    if response.lower() in ["goodbye!", "bye!"]:
        st.write("Thank you for chatting with me. Have a great day!")
        st.stop()

# -------------------------
# Display conversation history
# -------------------------
for sender, msg in st.session_state.history:
    if sender == "You":
        st.markdown(f"**👤 {sender}:** {msg}")
    else:
        st.markdown(f"**🤖 {sender}:** {msg}")
