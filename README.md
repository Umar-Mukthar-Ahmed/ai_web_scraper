# 🤖 AI Web Scraper & Summarizer

An intelligent web scraping and summarization tool powered by Azure OpenAI.

## 🎯 Features

- **Web Content Extraction**: Fetch and parse any publicly accessible webpage
- **Intelligent Cleaning**: Remove scripts, styles, and irrelevant HTML elements
- **Content Validation**: Ensure extracted content meets quality standards
- **AI Summarization**: Generate summaries using Azure OpenAI (GPT-4/GPT-3.5)
- **Flexible Output**: Choose summary length (short/medium/long) and style (bullet/paragraph/both)
- **Error Handling**: Comprehensive error handling with detailed user feedback
- **Interactive UI**: Beautiful Streamlit interface for easy interaction

## 🛠️ Technologies Used

- **Python 3.10+**
- **Azure OpenAI**: LLM-powered summarization
- **Streamlit**: Interactive web interface
- **BeautifulSoup4**: HTML parsing and cleaning
- **Requests**: HTTP client for web fetching
- **Pydantic**: Data validation and modeling
- **Tenacity**: Retry logic for API calls

## 📋 Prerequisites

1. Python 3.10 or higher
2. Azure OpenAI account with:
   - API endpoint
   - API key
   - Deployed model (GPT-4 or GPT-3.5-Turbo)

## 🚀 Installation

1. **Clone/Download the project**
```bash
   cd ai_web_scraper
```

2. **Create virtual environment**
```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

4. **Configure environment**
   
   Create `.env` file with your Azure OpenAI credentials:
```env
   AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE.openai.azure.com/
   AZURE_OPENAI_API_KEY=your_api_key_here
   AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name
   AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

## 💻 Usage

### Backend (CLI)

Test the scraper from command line:
```bash
python main.py
```

### Frontend (Streamlit)

Launch the web interface:
```bash
streamlit run app.py
```

Then:
1. Enter a webpage URL
2. Choose summary length and style
3. Click "Summarize"
4. View and download results

## 📁 Project Structure
```
ai_web_scraper/
│
├── app.py                 # Streamlit frontend
├── main.py                # Backend CLI
├── requirements.txt       # Dependencies
├── .env                   # Configuration (not in repo)
├── README.md              # Documentation
│
├── scraper/               # Web scraping module
│   ├── fetcher.py         # HTTP fetching
│   ├── cleaner.py         # HTML cleaning
│   └── validator.py       # Content validation
│
├── summarizer/            # AI summarization module
│   ├── azure_client.py    # Azure OpenAI setup
│   └── summarize.py       # Summarization logic
│
├── models/                # Data models
│   └── output_model.py    # Pydantic schemas
│
└── utils/                 # Utilities
    └── errors.py          # Custom exceptions
```

## 🎓 Assignment Objectives

This project demonstrates:

1. ✅ **Web API Integration**: HTTP requests for content retrieval
2. ✅ **Azure OpenAI Integration**: LLM-powered text summarization
3. ✅ **Error Handling**: Comprehensive exception handling
4. ✅ **Content Validation**: Data quality assurance
5. ✅ **Structured Output**: Pydantic models for data validation
6. ✅ **User Interface**: Interactive Streamlit frontend

## 🐛 Troubleshooting

**Issue**: Module not found errors
```bash
pip install -r requirements.txt --upgrade
```

**Issue**: Azure OpenAI authentication errors
- Verify `.env` file has correct credentials
- Check endpoint URL format
- Ensure API key is valid

**Issue**: Webpage fetch timeout
- Check internet connection
- Try a different URL
- Increase timeout in `fetcher.py`

## 📝 License

This is an educational project for assignment purposes.

## 👨‍💻 Author

Created for Assignment 1 - AI Web Scraper & Summarizer