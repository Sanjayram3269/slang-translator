import streamlit as st

st.set_page_config(page_title="Bengaluru Slang Translator", layout="centered")

st.title("🗣️ Bengaluru Local Slang Translator")
st.caption("Understands Bengaluru slang using local cultural context")

user_input = st.text_input("Enter a Bengaluru slang sentence:")

if user_input:
    prompt = f"""
You are a Bengaluru local slang expert.

Using ONLY the knowledge from product.md:
1. Explain the meaning of the sentence in simple English.
2. Add cultural context.
3. Mention if the tone may sound rude or friendly.

Sentence: "{user_input}"
"""

    # Placeholder for Kiro response
    st.subheader("Explanation")
    st.write("Kiro will generate the response here using product.md context.")
