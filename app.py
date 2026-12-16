
import streamlit as st
from pathlib import Path
from hashlib import sha256
import tempfile

from src.rag import prepare_documents, ask_question


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI-Powered Document Q&A Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1020;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background-color: #111a2e;
    border-right: 1px solid #293752;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #182848, #263c70);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #344b78;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #cbd5e1;
    font-size: 16px;
}

.metric-card {
    background: #151f35;
    border: 1px solid #2a3956;
    border-radius: 14px;
    padding: 20px;
    min-height: 105px;
}

.metric-label {
    color: #9fb0ca;
    font-size: 13px;
}

.metric-value {
    color: white;
    font-size: 26px;
    font-weight: 700;
    margin-top: 8px;
}

.section-heading {
    font-size: 21px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

[data-testid="stChatMessage"] {
    background: #151f35;
    border: 1px solid #293752;
    border-radius: 14px;
    padding: 12px;
}

[data-testid="stFileUploader"] {
    background: #151f35;
    border: 1px dashed #52688e;
    border-radius: 14px;
    padding: 15px;
}

.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 40px;
}

.contact-heading {
    text-align: center;
    font-size: 22px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SESSION STATE
# ==================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "document_fingerprint" not in st.session_state:
    st.session_state.document_fingerprint = None

if "document_index" not in st.session_state:
    st.session_state.document_index = None

if "document_chunks" not in st.session_state:
    st.session_state.document_chunks = None


# ==================================================
# 4. CACHED DOCUMENT PROCESSING
# ==================================================

@st.cache_resource(show_spinner=False)
def process_uploaded_documents(files_data):

    temporary_paths = []

    try:

        with tempfile.TemporaryDirectory() as temp_dir:

            for position, (file_name, file_bytes) in enumerate(files_data):

                safe_name = Path(file_name).name

                file_path = (
                    Path(temp_dir) /
                    f"{position}_{safe_name}"
                )

                file_path.write_bytes(file_bytes)

                temporary_paths.append(str(file_path))

            # Create FAISS index and metadata chunks
            index, chunks = prepare_documents(
                temporary_paths
            )

            return index, chunks

    finally:
        temporary_paths.clear()


# ==================================================
# 5. SIDEBAR
# ==================================================
with st.sidebar:

    st.title("AI Document Q&A")

    st.caption("Intelligent Document Assistant")

    st.divider()

    st.subheader("AI Configuration")

    st.write("AI Model: Gemini")
    st.write("Vector Search: FAISS")
    st.write("Embeddings: MiniLM")
    st.write("Temperature: 0.2")

    st.divider()

    st.subheader("Controls")

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    if st.button("Reset Documents", use_container_width=True):
        st.session_state.document_fingerprint = None
        st.session_state.document_index = None
        st.session_state.document_chunks = None
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    st.subheader(" Developer")

    st.write("**Santhosh Kamatam**")

    st.link_button(
        "LinkedIn",
        "https://www.linkedin.com/in/kamatamsanthosh/",
        use_container_width=True
    )

    st.link_button(
        "GitHub",
        "https://github.com/santhoshkamatam",
        use_container_width=True
    )

    st.link_button(
        "Email",
        "mailto:santhosh.kamatam2004@gmail.com",
        use_container_width=True
    )



# ==================================================
# 6. MAIN HEADER
# ==================================================


# ==================================================
# 6. MAIN HEADER
# ==================================================

st.title(" AI-Powered Document Q&A Assistant")

st.write(
    "Upload multiple documents, ask questions, "
    "and get intelligent AI-powered answers "
    "with document source references."
)

st.caption(
    "Generative AI | Retrieval-Augmented Generation | "
    "Gemini | FAISS | Python"
)

st.divider()

# ==================================================
# 7. DOCUMENT UPLOAD
# ==================================================

st.markdown(
    '<div class="section-heading">📂 Upload Your Documents</div>',
    unsafe_allow_html=True
)

uploaded_files = st.file_uploader(
    "Upload PDF, DOCX or TXT documents",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True,
    help="Upload multiple documents at once."
)


if uploaded_files:

    files_data = []

    for uploaded_file in uploaded_files:

        safe_name = Path(uploaded_file.name).name

        file_bytes = uploaded_file.getvalue()

        files_data.append(
            (safe_name, file_bytes)
        )


    # ==================================================
    # 8. DOCUMENT FINGERPRINT
    # ==================================================

    fingerprint_hash = sha256()

    for name, content in files_data:

        fingerprint_hash.update(
            name.encode("utf-8")
        )

        fingerprint_hash.update(content)

    fingerprint = fingerprint_hash.hexdigest()


    # ==================================================
    # 9. PROCESS DOCUMENTS ONLY WHEN CHANGED
    # ==================================================

    if st.session_state.document_fingerprint != fingerprint:

        with st.spinner(
            " Processing documents and building search index..."
        ):

            try:

                index, chunks = process_uploaded_documents(
                    tuple(files_data)
                )

                st.session_state.document_index = index

                st.session_state.document_chunks = chunks

                st.session_state.document_fingerprint = fingerprint

                st.session_state.chat_history = []

                st.success(
                    "Documents processed successfully!"
                )

            except Exception as error:

                st.error(
                    f"Document processing failed: {error}"
                )

                st.stop()


    # ==================================================
    # 10. DASHBOARD METRICS
    # ==================================================

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                Uploaded Documents
            </div>
            <div class="metric-value">
                {len(files_data)}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                Processed Chunks
            </div>
            <div class="metric-value">
                {len(st.session_state.document_chunks)}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">
                Search Index
            </div>
            <div class="metric-value">
                Ready ✓
            </div>
        </div>
        """, unsafe_allow_html=True)


    # ==================================================
    # 11. UPLOADED DOCUMENTS
    # ==================================================

    with st.expander(" View Uploaded Documents"):

        for name, content in files_data:

            st.write(f" {name}")


    st.divider()


    # ==================================================
    # 12. CHAT INTERFACE
    # ==================================================

    st.markdown(
        '<div class="section-heading">  Chat with Your Documents</div>',
        unsafe_allow_html=True
    )


    # Display previous conversations
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):

                with st.expander(" View Source References"):

                    for number, source in enumerate(
                        message["sources"], start=1
                    ):

                        st.markdown(
                            f"**Source {number}**"
                        )

                        st.write(
                            f"Document: {source['source']}"
                        )

                        if source["page"] is not None:

                            st.write(
                                f"Page: {source['page']}"
                            )

                        st.write(source["text"])

                        st.caption(
                            f"FAISS distance: {source['distance']:.4f}"
                        )

                        st.divider()


    # ==================================================
    # 13. QUESTION INPUT
    # ==================================================

    question = st.chat_input(
        "Ask anything about your uploaded documents..."
    )


    # ==================================================
    # 14. GENERATE ANSWER
    # ==================================================

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Searching documents and generating answer..."
            ):

                try:

                    index = st.session_state.document_index

                    chunks = st.session_state.document_chunks

                    result = ask_question(
                        index,
                        chunks,
                        question,
                        top_k=10
                    )

                    answer = result["answer"]

                    sources = result["sources"]

                    st.markdown(answer)


                    # Display citations
                    with st.expander("📚 View Source References"):

                        for number, source in enumerate(
                            sources, start=1
                        ):

                            st.markdown(
                                f"**Source {number}**"
                            )

                            st.write(
                                f"Document: {source['source']}"
                            )

                            if source["page"] is not None:

                                st.write(
                                    f"Page: {source['page']}"
                                )

                            st.write(source["text"])

                            st.divider()


                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })


                except Exception as error:

                    error_message = (
                        f"Unable to generate answer: {error}"
                    )

                    st.error(error_message)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": error_message
                    })


else:

    st.info(
        " Welcome! Upload one or more documents to get started."
    )

    st.markdown("""
    ###  Features

    -  Multiple PDF, DOCX and TXT uploads
    -  Semantic document search
    -  Gemini-powered question answering
    -  Source document references
    -  PDF page citations
    -  Cached document processing
    -  Conversational chat interface
    """)


# ==================================================
# 15. PROFESSIONAL FOOTER - NATIVE STREAMLIT
# ==================================================

st.divider()

st.title("AI-Powered Document Q&A Assistant")

st.caption("Built by Santhosh Kamatam")

footer_col1, footer_col2, footer_col3 = st.columns(3)

with footer_col1:
    st.link_button(
        "LinkedIn",
        "https://www.linkedin.com/in/kamatamsanthosh/",
        use_container_width=True
    )

with footer_col2:
    st.link_button(
        "Email",
        "mailto:santhosh.kamatam2004@gmail.com",
        use_container_width=True
    )

with footer_col3:
    st.link_button(
        "GitHub",
        "https://github.com/santhoshkamatam",
        use_container_width=True
    )

st.caption(
    "Generative AI · RAG · Python · FAISS · Gemini"
)