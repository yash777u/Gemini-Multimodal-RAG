# ElectroTech Support - Gemini Multimodal RAG

A powerful RAG (Retrieval-Augmented Generation) application built with **Streamlit** and **Google Gemini**, designed to provide technical support by analyzing documents and images.

## ⚡ Features

-   **Multimodal Analysis**: capable of reading and understanding:
    -   **PDF Documents** (manuals, contracts)
    -   **Images** (diagrams, photos)
    -   **Excel/CSV** (rate lists, specs)
    -   **Text Files** (code, notes)
-   **Smart Context Injection**: Automatically ingests all files in the `files/` directory and feeds them to the Gemini model as context.
-   **Modern Interface**: Custom-styled dark mode UI with a clean chat interface.
-   **Model Fallback**: Tries to use the latest `gemini-2.5-flash-lite` model, gracefully falling back to `gemini-1.5-flash` if unavailable.

## 🛠️ Tech Stack

-   **Frontend**: Streamlit (Python)
-   **AI Model**: Google Gemini (via `google-generativeai`)
-   **File Processing**:
    -   `PyPDF2` (PDFs)
    -   `pandas` (Excel/CSV)
    -   `Pillow` (Images)

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Gemini-Multimodal-RAG
```

### 2. Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file in the root directory and add your Google Gemini API key:
```ini
GEMINI_API_KEY=your_api_key_here
```

### 5. Add Knowledge Base
Place your technical documents, manuals, and rate lists into the `files/` directory. The app will verify this folder exists and read everything inside it on startup.

## ▶️ Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

The application will open in your default browser (usually `http://localhost:8501`). You can now chat with the AI, and it will answer based on the documents you provided in the `files/` folder!

## 📂 Project Structure

```
Gemini-Multimodal-RAG/
├── app.py              # Main application logic & UI
├── utils.py            # File loading & text extraction helpers
├── requirements.txt    # Python dependencies
├── .env                # API Key configuration (git-ignored)
└── files/              # Knowledge base directory (PDFs, Images, etc.)
```
