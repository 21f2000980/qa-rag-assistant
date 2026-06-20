# QA RAG Assistant

A Question Answering Assistant built using Retrieval-Augmented Generation (RAG) over a PDF corpus. The system ingests a PDF document, retrieves the most relevant content for a user query, and uses Google Gemini to generate answers grounded in the retrieved context.

---

## Project Structure

```text
qa-rag-assistant/
│
├── data/
│   └── RegsNavyIV.pdf
│
├── vector_store/
│   ├── chunks.pkl
│   ├── vectorizer.pkl
│   └── vectors.pkl
│
├── src/
│   ├── ingest.py
│   ├── query.py
│   └── test_gemini.py
│
├── evaluation/
│   └── test_questions.csv
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## System Workflow

### Ingestion Pipeline

1. Load the PDF document.
2. Extract text from all pages.
3. Split the text into overlapping chunks.
4. Generate TF-IDF vector representations for all chunks.
5. Store chunks, vectorizer, and vectors locally.

Workflow:

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
TF-IDF Vectorization
 ↓
Store Chunks + Vectors
```

Run:

```bash
python src/ingest.py
```

---

### Query Pipeline

1. User submits a question.
2. Question is converted into a TF-IDF vector.
3. Cosine similarity retrieves the most relevant chunks.
4. Retrieved chunks are provided as context to Gemini.
5. Gemini generates an answer grounded in the retrieved context.

Workflow:

```text
User Question
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity Search
      ↓
Top Relevant Chunks
      ↓
Google Gemini 2.5 Flash
      ↓
Grounded Answer
```

Run:

```bash
python src/query.py
```

---

## Setup Instructions

### Create Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

---

## Design Choices

### Chunking Strategy

* Chunk Size: 1000 characters
* Overlap: 200 characters

Reason:

* Preserves context across chunk boundaries.
* Reduces information loss during retrieval.

### Retrieval Method

* TF-IDF Vectorization
* Cosine Similarity Search

Reason:

* Lightweight and easy to run locally.
* No external embedding service required.
* Fast indexing and retrieval.

### LLM

* Google Gemini 2.5 Flash

Reason:

* Fast response time.
* Strong instruction-following capability.
* Good performance for grounded question answering.

### Top-K Retrieval

* Top 5 chunks are retrieved.

Reason:

* Balances recall and precision.
* Provides sufficient context while avoiding excessive noise.

---

## Handling Unanswerable Questions

The system is instructed to answer only from the retrieved context.

If the answer cannot be found in the retrieved context, it returns:

```text
I don't know based on the provided document.
```

This helps reduce hallucinations and ensures answers remain grounded in the source document.

---

## Evaluation

Evaluation questions are stored in:

```text
evaluation/test_questions.csv
```

Metrics considered:

1. Retrieval Accuracy

   * Whether relevant chunks are retrieved.

2. Answer Correctness

   * Whether generated answers match expected answers.

3. Faithfulness

   * Whether answers are supported by the retrieved context.

Example evaluation questions include:

* Questions answerable from the document.
* Questions intentionally outside the document scope to test unanswerable handling.

---

## Future Improvements

With additional development time, the following improvements could be implemented:

1. Semantic Embeddings

   * Replace TF-IDF with embedding-based retrieval.

2. FAISS Vector Database

   * Faster and more scalable similarity search.

3. Hybrid Search

   * Combine keyword search and semantic retrieval.

4. Source Citations

   * Return page numbers and supporting passages.

5. RAG Evaluation Framework

   * Use RAGAS for automated evaluation.

6. Streamlit Interface

   * Provide a web-based user interface.

---

## Technologies Used

* Python
* Google Gemini 2.5 Flash
* TF-IDF Vectorization
* Cosine Similarity
* PyPDF
* Scikit-learn
* LangChain
* dotenv
