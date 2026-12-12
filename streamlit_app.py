
import streamlit as st

from app import generate_answer

# Page configuration
st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Page heading
st.title("🎓 College FAQ Chatbot")
st.write("Ask questions about college courses, admissions and facilities.")

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        # Display sources for previous assistant messages
        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("View Retrieved Sources"):
                for i, source in enumerate(message["sources"], start=1):
                    st.write(f"Source {i}")
                    st.write("Dataset Row ID:", source["row_id"])
                    st.write("Similarity Score:", round(source["score"], 3))
                    st.write(source["document"])
                    st.divider()

# Chat input
question = st.chat_input("Ask your question here...")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Generate chatbot answer
    with st.chat_message("assistant"):

        with st.spinner("Finding your answer..."):
            answer, sources = generate_answer(question)

        st.write(answer)

        # Display retrieved sources
        if sources:
            with st.expander("View Retrieved Sources"):
                for i, source in enumerate(sources, start=1):
                    st.write(f"Source {i}")
                    st.write("Dataset Row ID:", source["row_id"])
                    st.write("Similarity Score:", round(source["score"], 3))
                    st.write(source["document"])
                    st.divider()

    # Save chatbot answer and sources
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })
