# 🤖 Manual RAG Chatbot with Gemini & ChromaDB

A Python-based **Retrieval-Augmented Generation (RAG)** chatbot that reads your PDF documents and answers questions based *only* on their content.

This project demonstrates how to build a RAG pipeline "from scratch" without relying on high-level abstraction frameworks like LangChain or LlamaIndex. It manually handles PDF loading, text chunking, vector embeddings, and retrieval.

## 🌟 Features

* **Manual PDF Loader:** extracts text directly using `pypdf`.
* **Custom Text Splitter:** chunks text into manageable pieces for better context.
* **Semantic Search:** uses `SentenceTransformer` to find the most relevant information.
* **Vector Database:** stores embeddings locally using `ChromaDB`.
* **AI Integration:** generates natural language answers using Google's **Gemini 1.5 Flash**.
* **Continuous Chat:** runs in a loop until you type "exit".

## 🛠️ Tech Stack

* **Python 3.x**
* **Google Generative AI:** for the LLM (`gemini-1.5-flash`).
* **ChromaDB:** for vector storage and retrieval.
* **Sentence-Transformers:** for converting text to vector embeddings.
* **PyPDF:** for parsing PDF files.

## 🚀 Setup Instructions

### 1. Clone or Download the Repository
Ensure you have all the project files in one folder.

### 2. Install Dependencies
Make sure you have Python installed, then run:
```bash
pip install -r requirements.txt


You need a Google API Key to use Gemini.

Get your key from Google AI Studio.

Open rag.py.

Find the line:

Python
envir=os.environ["GOOGLE API KEY"]="Add your api key here"
Replace "Add your api key here" with your actual API key.

4. Add Your Data
Place the PDF you want to chat with in the project folder and rename it to:
data.pdf

🏃‍♂️ Usage
Run the script from your terminal:

Bash
python rag.py
The script will load the PDF, chunk the text, and create the vector database.

Once you see "Conversation Started", type your question.

The AI will search your PDF and generate an answer based on the context.

Type exit to stop the program.

📝 How It Works
Ingestion: The script reads data.pdf and splits it into 500-character chunks.

Embedding: Each chunk is converted into a numerical vector using the all-MiniLM-L6-v2 model.

Storage: Vectors and text are stored in a local ChromaDB collection.

Retrieval: When you ask a question, the system finds the text chunk mathematically closest to your query.

Generation: The retrieved text and your question are sent to Gemini, which writes the final answer.


### Next Step
You are officially done! 🎉
