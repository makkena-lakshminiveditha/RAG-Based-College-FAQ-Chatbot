# RAG Chatbot – Test Report

## 1. Project Details

- **Project:** Retrieval-Augmented Generation (RAG) Chatbot
- **Language:** Python
- **Dataset:** `dataset/college_faq.csv`
- **Embedding Model:** all-MiniLM-L6-v2
- **Vector Database:** FAISS
- **LLM:** Groq – openai/gpt-oss-120b
- **User Interface:** Streamlit

## 2. Testing Objective

To verify that the chatbot retrieves relevant information from the provided dataset and generates answers based only on that information.

If the requested information is not available, the chatbot must return:

`I could not find this information in the provided dataset.`

## 3. Test Cases and Results

| Test No. | Question | Expected Result | Status |
|---|---|---|---|
| 1 | Which courses are available? | B.Tech, MBA, MCA | PASS |
| 2 | What is the admission process? | Admission portal | PASS |
| 3 | Where is the college located? | Hyderabad | PASS |
| 4 | What documents are required for admission? | Academic certificates | PASS |
| 5 | Are hostel facilities available? | Hostel facilities information | PASS |
| 6 | Is transportation available? | Transportation information | PASS |
| 7 | What is the library facility? | Academic books and reference materials | PASS |
| 8 | Are placement opportunities available? | Placement assistance | PASS |
| 9 | What is the annual fee? | Exact fallback response | PASS |
| 10 | Who is the Prime Minister of India? | Exact fallback response | PASS |

## 4. Test Summary

- Total test cases: 10
- Passed: 10
- Failed: 0
- Test success rate: 100%

**Note:** These tests use keyword-based checks to verify the expected answer content. This result reflects the executed test cases, not a guarantee of accuracy for every possible question.

## 5. Additional Testing

The chatbot was also manually tested with questions about:

- Courses
- Hostel facilities
- Transportation
- Library facilities
- College location

The chatbot returned relevant answers and displayed retrieved dataset sources with similarity scores.

## 6. Conclusion

The RAG chatbot successfully completed all 10 automated test cases. It retrieves relevant dataset information, generates answers using the Groq language model, and returns the required fallback response when information is unavailable.

The project demonstrates a working Retrieval-Augmented Generation pipeline with a Streamlit-based user interface.