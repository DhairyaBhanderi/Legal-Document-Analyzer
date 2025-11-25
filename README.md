# ⚖️ Legal Document Analyzer

> AI-powered legal document analysis engine that automatically extracts and categorizes key insights from terms of service, privacy policies, and user agreements into **Benefits** and **Risks**.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

<div align="center">
  <img src="assets/demo-main.png" alt="Main Interface" width="800"/>
  <p><em>Dual-input interface: Upload files or paste text directly</em></p>
</div>

---

## 🎯 Overview

Transform dense legal jargon into actionable insights within seconds. Powered by Google Gemini Pro, this analyzer processes legal documents and presents structured analysis through a clean, intuitive interface.

### 🔑 Key Capabilities

| Feature | Description |
|---------|-------------|
| **✅ Benefits Detection** | Identifies user rights, protections, guarantees, and favorable terms |
| **⚠️ Risk Analysis** | Surfaces obligations, liabilities, restrictions, and potential concerns |
| **📊 Dual Input Modes** | Upload PDF/TXT files or paste text directly |
| **⚡ Real-time Processing** | Analysis completes in 10-15 seconds |
| **🎯 Structured Output** | Tabbed interface for easy navigation between categories |
| **💾 Export Reports** | Download analysis as formatted text files |

### 📈 Specifications

- **Processing Time**: 10-15 seconds average
- **Max Document Size**: 30,000 characters
- **Supported Formats**: PDF, TXT
- **AI Model**: Google Gemini Pro (gemini-1.5-pro)
- **Concurrent Support**: Multi-request handling

---

## 📸 User Interface

### Main Dashboard
<div align="center">
  <img src="assets/ui-upload.png" alt="Upload Interface" width="750"/>
  <p><em>File upload mode with metadata preview</em></p>
</div>

### Analysis Results
<div align="center">
  <img src="assets/ui-results.png" alt="Results Display" width="750"/>
  <p><em>Tabbed output: Benefits vs Risks separation</em></p>
</div>

### Text Input Mode
<div align="center">
  <img src="assets/ui-text.png" alt="Text Input" width="750"/>
  <p><em>Direct text paste with character tracking</em></p>
</div>

### Sidebar Metrics
<div align="center">
  <img src="assets/ui-sidebar.png" alt="Sidebar" width="300"/>
  <p><em>Technology stack and performance indicators</em></p>
</div>

---

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.9+
- Google Cloud API key with Gemini API enabled

### 2. Installation

```bash
# Clone repository
git clone <your-repo-url>
cd "Text Sum"

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Configure API key
copy .env.example .env
# Edit .env and add your GOOGLE_API_KEY
```

### 3. Run Application

**Terminal 1 - Backend:**
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
python -m streamlit run streamlit_app.py --server.port 8501
```

**Access:**
- UI: http://localhost:8501
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

---

## 📖 Usage

### Web Interface
1. Open http://localhost:8501
2. Choose input method:
   - **Upload File**: Select PDF or TXT document
   - **Paste Text**: Copy/paste document text
3. Click "Analyze" button
4. View categorized results

### API Direct

**Analyze Text:**
```bash
curl -X POST "http://localhost:8000/summarize/text" \
  -H "Content-Type: application/json" \
  -d '{"text": "Your legal document text..."}'
```

**Upload File:**
```bash
curl -X POST "http://localhost:8000/summarize/upload" \
  -F "file=@document.pdf"
```

### Python Integration

```python
import requests

# Analyze text
response = requests.post(
    'http://localhost:8000/summarize/text',
    json={'text': 'Your document text here'}
)
result = response.json()
print(result['summary'])

# Upload file
with open('document.pdf', 'rb') as f:
    response = requests.post(
        'http://localhost:8000/summarize/upload',
        files={'file': f}
    )
    result = response.json()
    print(result['summary'])
```

---

## 🏗️ Architecture

```mermaid
graph TD
    A[User] -->|Upload File/Text| B[Streamlit Frontend]
    B -->|HTTP POST| C[FastAPI Backend]
    C -->|Extract| D[Document Parser]
    D -->|Raw Text| E[LangChain Agent]
    E -->|Prompt| F[Google Gemini Pro]
    F -->|Structured Analysis| E
    E -->|JSON Response| C
    C -->|Format| B
    B -->|Display| A
```

### Data Flow

```
1. Input Reception
   ├── File Upload (PDF/TXT) → PyPDF2 Extraction
   └── Text Paste → Direct Processing

2. Preprocessing
   ├── Character Limit Enforcement (30K)
   ├── Text Chunking (RecursiveCharacterTextSplitter)
   └── Sanitization & Validation

3. AI Processing
   ├── Prompt Construction (Custom Template)
   ├── Gemini Pro Invocation
   └── Structured Output Parsing

4. Response Formatting
   ├── Markdown Structuring (### GOOD / ### RISK)
   ├── Tab-based UI Rendering
   └── Metrics Calculation
```

### Components

**Backend (`app/`)**
- `main.py` - FastAPI routes and middleware
- `agent.py` - LangChain + Gemini integration
- `utils.py` - Document processing (PDF extraction, text chunking)
- `prompts.py` - AI prompt templates

**Frontend**
- `streamlit_app.py` - Interactive web interface

**Core Features**
- Document preprocessing (30K char limit)
- Semantic analysis via Gemini Pro
- Structured output formatting
- Error handling and validation

---

## 📁 Project Structure

```
/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application
│   ├── agent.py         # AI integration
│   ├── prompts.py       # Analysis prompts
│   └── utils.py         # Document processing
├── tests/
│   └── sample_terms.txt # Test documents
├── streamlit_app.py     # UI application
├── requirements.txt     # Dependencies
├── .env.example         # Environment template
├── .gitignore
└── README.md
```

---

## 🛠️ Technology Stack

### Core Technologies

| Layer | Technology | Purpose |
|-------|------------|----------|
| **AI Engine** | Google Gemini Pro 1.5 | Document understanding & analysis |
| **Orchestration** | LangChain | Agent workflow management |
| **Backend API** | FastAPI | Async REST endpoints |
| **Frontend** | Streamlit | Interactive web interface |
| **PDF Processing** | PyPDF2 | Binary file text extraction |
| **Text Chunking** | RecursiveCharacterTextSplitter | Semantic document segmentation |
| **Environment** | python-dotenv | Secure configuration management |

### System Requirements

```bash
Python: 3.9+
Memory: 512MB minimum
Storage: 100MB
Network: Required (Gemini API calls)
```

---

## ⚙️ Configuration

### Environment Variables

Create `.env` file:
```bash
GOOGLE_API_KEY=your_api_key_here
```

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/summarize/text` | Analyze raw text |
| POST | `/summarize/upload` | Analyze uploaded file |

---

## 🧪 Testing

**Sample Document:**
```bash
# Test with provided sample
curl -X POST "http://localhost:8000/summarize/upload" \
  -F "file=@tests/sample_terms.txt"
```

**Expected Output:**
- Status: 200 OK
- Processing time: 10-15s
- Categorized GOOD/RISK sections

---

## 📊 Performance Benchmarks

| Metric | Value | Notes |
|--------|-------|-------|
| **Average Latency** | 12 seconds | 5K character document |
| **Max Document Size** | 30,000 characters | Hard limit enforced |
| **Throughput** | Concurrent requests | FastAPI async support |
| **Memory Footprint** | ~500MB | Per running instance |
| **API Timeout** | 60 seconds | Client-side configuration |
| **Upload Size Limit** | 10MB | File size restriction |

### Optimization Notes

- **Caching**: No persistence layer (stateless design)
- **Rate Limiting**: Governed by Gemini API quotas
- **Scaling**: Horizontal via multiple FastAPI instances
- **Latency Factors**: Document length, API response time, network conditions

---

## 🔒 Security

- API keys stored in environment variables
- No data persistence (stateless processing)
- CORS enabled for cross-origin requests
- Input validation and sanitization

---

## 🐛 Troubleshooting

**API Connection Error:**
```
Cannot connect to API service
```
→ Ensure FastAPI backend is running on port 8000

**Timeout Error:**
```
Request timed out
```
→ Document too large (>30K chars) or API key issue

**Invalid API Key:**
```
GOOGLE_API_KEY not found
```
→ Check `.env` file configuration

---

## 🤝 Contributing

1. Fork repository
2. Create feature branch (`git checkout -b feature/name`)
3. Commit changes (`git commit -m 'Add feature'`)
4. Push to branch (`git push origin feature/name`)
5. Open Pull Request

---

## 📝 License

MIT License - See LICENSE file for details

---

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- LangChain for orchestration framework
- Streamlit for rapid UI development
- FastAPI for high-performance backend

---

## 💡 Use Cases

- **Legal Professionals**: Rapid contract review and risk assessment
- **Software Developers**: API terms validation before integration
- **Businesses**: Vendor agreement analysis and compliance checks
- **Consumers**: Understanding service terms before signup
- **Researchers**: Comparative policy analysis at scale

---

## 🎯 Roadmap

- [ ] Multi-language support (Spanish, French, German)
- [ ] Batch processing for multiple documents
- [ ] Comparison mode (side-by-side analysis)
- [ ] Custom prompt templates
- [ ] Export to PDF/DOCX formats
- [ ] Historical analysis tracking
- [ ] Claude/GPT model integration

---

## 📧 Support

- GitHub: [@DhairyaBhanderi](https://github.com/DhairyaBhanderi) 

---

<div align="center">
  <strong>Built for legal professionals, developers, and informed consumers</strong>
  <br><br>
  <sub>⚖️ Empowering transparency in legal agreements through AI</sub>
</div>
