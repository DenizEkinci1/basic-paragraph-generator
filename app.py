import streamlit as st
import ollama

MODEL_NAME = "llama3"

st.set_page_config(page_title="Paragraph Generator", layout="centered")

st.title("Paragraph Generator")

st.write(
    "This app generates a paragraph based on a topic, length, tone, "
    "writing style, and language. It uses a local Ollama model."
)

topic = st.text_input("Topic")
length = st.slider("Paragraph length in words", 50, 300, 100, 10)
tone = st.selectbox("Tone", ["neutral", "positive", "negative"])
style = st.selectbox("Writing style", ["formal", "informal", "academic", "conversational"])
language = st.selectbox("Language", ["English", "Turkish", "Spanish", "French", "German"])
reduce_punctuation = st.checkbox("Reduce punctuation")

if st.button("Generate paragraph"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        prompt = (
            f"Write a {length}-word paragraph about '{topic.strip()}'. "
            f"Use a {tone} tone and a {style} writing style. "
            f"Write in {language}. "
            "Return only the paragraph."
        )

        if reduce_punctuation:
            prompt += " Use fewer punctuation marks and keep the sentences simple."

        with st.spinner("Generating paragraph..."):
            try:
                response = ollama.chat(
                    model=MODEL_NAME,
                    messages=[{"role": "user", "content": prompt}]
                )

                paragraph = response["message"]["content"]

                st.subheader("Generated paragraph")
                st.write(paragraph)

                st.download_button(
                    label="Download as TXT",
                    data=paragraph,
                    file_name="paragraph.txt",
                    mime="text/plain"
                )

            except Exception:
                st.error(
                    "Could not generate the paragraph. Make sure Ollama is installed, "
                    "running, and the llama3 model is available."
                )
