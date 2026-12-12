# RAG-Based College FAQ Chatbot

## 1. Project Overview

This project is a Retrieval-Augmented Generation (RAG) chatbot that answers college-related questions using information from a provided CSV dataset.

The chatbot uses semantic search to retrieve relevant information from the dataset and a Large Language Model (LLM) to generate natural-language answers.

It uses FAISS for vector similarity search, Sentence Transformers for generating text embeddings, and Groq API for answer generation.

The chatbot is designed to answer questions using the retrieved dataset information. If the requested information is not available, it returns the following exact fallback response:

`I could not find this information in the provided dataset.`

**Dataset Note:** The included college FAQ CSV contains sample data for demonstrating the RAG pipeline. It is not verified information about an actual college. Replace it with an authorized and verified dataset when using the chatbot for a real institution.

## 2. Project Objectives

- Build a working Retrieval-Augmented Generation chatbot.
- Retrieve relevant information using semantic search.
- Generate embeddings using Sentence Transformers.
- Store and search embeddings using FAISS.
- Generate answers using a Groq-hosted LLM.
- Prevent unsupported answers using a predefined fallback response.
- Display retrieved documents and similarity scores.
- Provide an interactive chatbot interface using Streamlit.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Dataset loading and preprocessing |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| FAISS | Vector similarity search |
| Groq API | LLM-based answer generation |
| openai/gpt-oss-120b | Language model |
| Streamlit | Chatbot user interface |
| Python-dotenv | Environment variable management |

## 4. Project Architecture

The chatbot follows these steps:

1. **Dataset Loading:** Load the college FAQ CSV file using Pandas.
2. **Data Preprocessing:** Remove missing values and duplicate records.
3. **Document Preparation:** Convert dataset rows into text documents.
4. **Embedding Generation:** Generate numerical text embeddings using Sentence Transformers.
5. **Vector Indexing:** Store embeddings in a FAISS vector index.
6. **Semantic Retrieval:** Convert the user's question into an embedding and retrieve the most relevant documents.
7. **Answer Generation:** Pass the retrieved context to the Groq LLM to generate an answer.
8. **Fallback Handling:** Return the predefined fallback response when relevant information is not retrieved.
9. **User Interface:** Display answers, retrieved sources, similarity scores, and conversation history using Streamlit.

### Architecture Flow

```text
             CSV Dataset
                  |
                  v
          Pandas Preprocessing
                  |
                  v
          Document Preparation
                  |
                  v
       Sentence Transformer Model
                  |
                  v
           Text Embeddings
                  |
                  v
             FAISS Index
                  |
                  |
User Question ---+
       |
       v
Question Embedding
       |
       v
Semantic Retrieval
       |
       v
Relevant Documents
       |
       v
       Groq LLM
       |
       v
Generated Answer
       |
       v
Fallback if no relevant context
       |
       v
     Streamlit UI
```

## 5. Project Structure

```text
RAG_Chatbot/
│
├── dataset/
│   └── college_faq.csv
│
├── screenshots/
│   ├── 01_home.png
│   ├── 02_answer.png
│   └── 03_fallback.png
│
├── app.py
├── streamlit_app.py
├── test_rag.py
├── test_report.md
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── venv/
```

### File Description

- `dataset/college_faq.csv` – Contains sample college FAQ records.
- `app.py` – Handles dataset preprocessing, embeddings, FAISS retrieval, and LLM answer generation.
- `streamlit_app.py` – Provides the interactive chatbot interface.
- `test_rag.py` – Contains automated test cases.
- `test_report.md` – Documents test cases and results.
- `requirements.txt` – Lists the required Python libraries.
- `.env` – Stores the Groq API key securely.
- `.gitignore` – Prevents sensitive and unnecessary files from being committed.
- `screenshots/` – Contains screenshots of the chatbot interface and its responses.

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

Navigate into the project folder:

```bash
cd RAG_Chatbot
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the Groq API Key

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your own API key.

**Important:** Never upload your actual API key or `.env` file to GitHub.

## 7. Run the Application

After completing the installation and configuration, execute:

```bash
streamlit run streamlit_app.py
```

Streamlit will display a local URL in the terminal.

Open the URL in your web browser:

```text
http://localhost:8501
```

You can now ask questions about the information available in the dataset.

## 8. Run Automated Tests

To execute the automated test cases, run:

```bash
python test_rag.py
```

The test script checks both supported and unsupported questions.

It verifies whether:
- Relevant questions return expected dataset information.
- Unsupported questions return the exact fallback response.

## 9. Testing Results

The project was tested using 10 automated test cases.

| Metric | Result |
|---|---:|
| Total Test Cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Test Success Rate | 100% |

The success rate represents the keyword-based checks performed by the test script. It does not guarantee accuracy for every possible user question.

For detailed test cases and results, refer to `test_report.md`.

## 10. Screenshots

### Chatbot Home Page

![Chatbot Home Page](screenshots/01_home.png)

### Answer Generation and Retrieved Sources

![Retrieved Sources](screenshots/02_answer.png)

### Fallback Response

![Fallback Response](screenshots/03_fallback.png)

## 11. Key Features

- Retrieval-Augmented Generation architecture.
- CSV dataset loading and preprocessing using Pandas.
- Semantic search using Sentence Transformers.
- FAISS vector similarity retrieval.
- Groq LLM integration for natural-language answers.
- Dataset-grounded answer generation.
- Exact fallback response for unavailable information.
- Retrieved source documents and similarity scores.
- Interactive Streamlit chatbot interface.
- Conversation history maintained during the current Streamlit session.
- Automated testing for supported and unsupported questions.

## 12. Future Improvements

- Allow users to upload their own CSV datasets.
- Support multiple datasets and document formats.
- Add ChromaDB as an alternative vector database.
- Support multiple LLM providers.
- Improve retrieval quality and evaluate retrieval metrics.
- Add persistent conversation history.
- Add more comprehensive automated evaluation.

## 13. Conclusion

This project demonstrates how Retrieval-Augmented Generation combines semantic search, vector databases, and Large Language Models to build a question-answering chatbot grounded in a provided dataset.

By integrating Python, Pandas, Sentence Transformers, FAISS, Groq, and Streamlit, the project provides a working end-to-end RAG pipeline.

The chatbot retrieves relevant information, generates answers using the retrieved context, displays source information, and returns a predefined fallback response when the requested information is unavailable.

The project helped demonstrate practical implementation of data preprocessing, text embeddings, vector search, LLM integration, and interactive application development.

---

**Project:** RAG-Based College FAQ Chatbot  
**Language:** Python  
**Interface:** Streamlit  
**Status:** Successfully implemented and tested