
import streamlit as st
from translator.translate import translate_text

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translator")
st.caption("Translate text between multiple languages instantly.")

st.divider()

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Portuguese": "pt",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te"
}

col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Source Language",
        list(languages.keys()),
        index=0
    )

with col2:
    target_language = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

st.divider()

input_text = st.text_area(
    "Enter text to translate",
    placeholder="Type something here...",
    height=150
)

if st.button("🌐 Translate", use_container_width=True):

    if source_language == target_language:
        st.warning("Please select two different languages.")

    elif not input_text.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            with st.spinner("Translating your text..."):

                result = translate_text(
                    input_text,
                    languages[source_language],
                    languages[target_language]
                )

                st.session_state["translated_text"] = result

        except Exception as e:
            st.error(str(e))

if "translated_text" in st.session_state:
    st.subheader("Translated Text")

    st.code(
        st.session_state["translated_text"],
        language=None
    )

    st.success("Translation completed successfully!")
