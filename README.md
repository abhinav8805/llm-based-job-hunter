# LLM-Based Job Hunter

An AI-powered job recommendation system that analyzes a candidate's resume and recommends the most relevant job opportunities by combining semantic search, vector embeddings, and Large Language Models (LLMs).

## Features

* 📄 Resume parsing (PDF)
* 🧠 Semantic embedding generation
* 🔍 Vector search using ChromaDB
* 🤖 LLM-powered job matching
* 📊 Personalized job recommendations
* ⚡ Fast similarity search for relevant jobs

## Tech Stack

### Languages

* Python

### AI/ML

* LangChain
* ChromaDB
* Sentence Transformers
* Transformers
* Groq API

### Data Processing

* Docling
* NumPy
* Pandas

## Project Structure

```text
.
├── data/
│   └── vector_store/
├── notebook/
├── resumes/
├── src/
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/abhinav8805/llm-based-job-hunter.git
cd llm-based-job-hunter
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_api_key_here
```

> **Never commit your `.env` file to GitHub.**

## Usage

Run the application:

```bash
python main.py
```

The application will:

1. Load resumes.
2. Generate embeddings.
3. Store embeddings in ChromaDB.
4. Match resumes against available job descriptions.
5. Return the most relevant jobs.

## Future Improvements

* LinkedIn job scraping
* Web interface using Streamlit or FastAPI
* Resume scoring
* ATS compatibility analysis
* Skill gap detection
* Salary prediction
* Cover letter generation
* Multi-resume comparison

## Contributing

Contributions, suggestions, and feature requests are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a Pull Request.

## License

This project is licensed under the MIT License.
