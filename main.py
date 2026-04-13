import streamlit as st
from utils.file_loader import load_faq_text
from utils.embedder import chunk_text, load_or_build_faiss, search_chunks
from utils.qa_chain import generate_answer
from utils.translator import translate_answer
import os

# --- Page Configuration ---
st.set_page_config(
    page_title="Multilingual Banking FAQ Assistant",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Multilingual Banking FAQ Assistant")
st.markdown("Upload a Banking FAQ PDF and ask questions in any language!")

# --- Sidebar Settings ---
st.sidebar.header("⚙️ Settings")
target_language = st.sidebar.selectbox(
    "Select Response Language",
    ["English", "Hindi", "French", "Spanish", "German", "Arabic", "Chinese", "Japanese"]
)

# --- File Upload ---
uploaded_file = st.file_uploader("📄 Upload Banking FAQ PDF", type=["pdf"])

if uploaded_file:
    # Save uploaded file temporarily
    temp_path = f"/tmp/{uploaded_file.name}"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    # Load and index (cache per file)
    with st.spinner("🔍 Processing PDF and building search index..."):
        raw_text = load_faq_text(temp_path)
        chunks = chunk_text(raw_text)
        index, chunks = load_or_build_faiss(chunks)

    st.success(f"✅ PDF loaded! {len(chunks)} text chunks indexed.")

    # --- Question Input ---
    st.markdown("---")
    question = st.text_input("❓ Ask your banking question:")

    if st.button("Get Answer") and question:
        with st.spinner("🤖 Thinking..."):
            # Retrieve relevant chunks
            relevant_chunks = search_chunks(index, chunks, question, top_k=3)

            # Generate answer in English
            english_answer = generate_answer(question, relevant_chunks)

            # Translate if needed
            final_answer = translate_answer(english_answer, target_language)

        st.markdown("### 💬 Answer:")
        st.info(final_answer)

        if target_language != "English":
            with st.expander("🔤 View Original English Answer"):
                st.write(english_answer)

        with st.expander("📚 View Retrieved Context Chunks"):
            for i, chunk in enumerate(relevant_chunks, 1):
                st.markdown(f"**Chunk {i}:**\n{chunk}")

else:
    st.info("👆 Please upload a Banking FAQ PDF to get started.")
    st.markdown("""
    ### How it works:
    1. **Upload** your Banking FAQ PDF document
    2. **Ask** any banking-related question
    3. **Get** accurate answers powered by RAG + Gemini AI
    4. **Choose** your preferred language for the response
    """)
