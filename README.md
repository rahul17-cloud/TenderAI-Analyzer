# TenderAI

### An Explainable Transformer-Based Document Intelligence System for Government Tender Evaluation

---

# 📌 Overview

TenderAI is an AI-powered procurement intelligence platform designed to automate the tender evaluation process for government organizations and procurement agencies.

The system uses:

* Natural Language Processing (NLP)
* Transformers
* OCR
* LayoutLM
* Semantic Similarity Models
* Explainable AI

TenderAI analyzes tender documents and bidder submissions, extracts eligibility criteria, semantically matches bidder information, and generates explainable eligibility decisions.

---

# 🚀 Features

## ✅ Tender Understanding

* Extracts eligibility criteria from tender documents
* Identifies:

  * Financial conditions
  * Technical requirements
  * Compliance rules
  * Mandatory certifications

## ✅ Bidder Understanding

* Processes:

  * PDFs
  * Scanned documents
  * Images
  * Certificates
  * Tables

## ✅ Transformer-Based Semantic Matching

* Uses SBERT for semantic understanding
* Handles wording variations intelligently

## ✅ Layout-Aware Document AI

* Uses LayoutLM for:

  * Tables
  * Forms
  * Scanned certificates
  * Structured documents

## ✅ OCR Integration

* Extracts text from scanned and image-based files

## ✅ Explainable AI Dashboard

* Criterion-level verdicts
* Confidence scores
* Evidence extraction
* Human-review support

## ✅ Human-in-the-Loop Review

* Flags ambiguous cases for manual verification

---

# 🧠 Problem Statement

Government organizations such as the Central Reserve Police Force (CRPF) issue tenders containing:

* technical specifications
* financial thresholds
* compliance conditions
* certifications
* eligibility criteria

Bidder submissions arrive in multiple formats:

* typed PDFs
* scanned documents
* Word files
* tables
* certificate images

Traditional evaluation is:

* manual
* slow
* inconsistent
* error-prone
* difficult to audit

TenderAI automates this process using AI-driven document understanding and explainable eligibility evaluation.

---

# 🏗️ System Architecture

```text
Tender PDF / Bidder Documents
                ↓
OCR + PDF Parsing
                ↓
Transformer Extraction (BERT)
                ↓
LayoutLM Document Understanding
                ↓
Semantic Matching (SBERT)
                ↓
Rule-Based Decision Engine
                ↓
Explainability Dashboard
                ↓
Final Verdict + Audit Report
```

---

# 🛠️ Technologies Used

## Frontend

* React.js
* Tailwind CSS
* Axios

## Backend

* Python
* FastAPI

## AI / NLP

* Transformers
* BERT
* SBERT
* LayoutLM

## OCR & Document Processing

* Tesseract OCR
* pdfplumber
* pdf2image
* Pillow

## Deep Learning Frameworks

* PyTorch
* HuggingFace Transformers

---

# 📂 Project Structure

```text
TenderAI/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.js
│   │   └── index.css
│   └── package.json
│
├── backend/
│   ├── src/
│   │   ├── ingestion/
│   │   ├── nlp/
│   │   ├── matching/
│   │   ├── decision/
│   │   └── utils/
│   │
│   ├── main.py
│   └── requirements.txt
│
├── data/
│   ├── sample_tender.pdf
│   └── sample_bidder.pdf
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation & Setup

## Step 1 — Clone Repository

```bash
git clone <your-repository-url>
cd TenderAI
```

---

# 🖥️ Backend Setup

## Step 2 — Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 3 — Install Backend Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4 — Run Backend Server

```bash
cd backend
uvicorn main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

# 🌐 Frontend Setup

## Step 5 — Install Frontend Dependencies

```bash
cd frontend
npm install
```

---

## Step 6 — Start Frontend

```bash
npm start
```

Frontend runs on:

```text
http://localhost:3000
```

---

# 📦 Required External Installations

## Tesseract OCR

Download and install:

[https://github.com/tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract)

Add Tesseract to system PATH.

---

## Poppler (Required for PDF to Image Conversion)

Download:

[https://github.com/oschwartz10612/poppler-windows/releases/](https://github.com/oschwartz10612/poppler-windows/releases/)

Extract and add:

```text
poppler/bin
```

to Environment Variables → PATH

---

# 🧪 How to Test the Project

## Upload:

* Tender PDF
* Bidder PDF

The system will:

1. Extract tender criteria
2. Process bidder documents
3. Run OCR + LayoutLM
4. Perform semantic matching
5. Generate eligibility verdict
6. Show explainable AI results

---

# 🎯 Example Output

## Final Decision

```text
ELIGIBLE
```

## Criteria Evaluation

| Criterion        | Status | Confidence |
| ---------------- | ------ | ---------- |
| Turnover         | PASS   | 91%        |
| GST Registration | PASS   | 88%        |
| ISO 9001         | PASS   | 85%        |

---

# 🔍 Explainability Features

TenderAI provides:

* criterion-level decisions
* confidence scores
* extracted evidence
* document snippets
* semantic reasoning
* audit-ready outputs

---

# 🔐 Security & Auditability

## Audit Trail

The system stores:

* uploaded documents
* extracted entities
* AI decisions
* timestamps
* evaluation logs

## Human Review Support

Low-confidence or ambiguous cases are marked:

```text
REVIEW REQUIRED
```

instead of automatic rejection.

---

# 📈 Future Scope

* Multi-bidder comparison dashboard
* AI-generated audit reports
* Fraud detection system
* RAG-based tender chatbot
* Multilingual tender support
* Cloud deployment
* Real-time procurement analytics

---

# 🎓 Research & AI Concepts Used

* Natural Language Processing (NLP)
* Transformers
* BERT
* SBERT
* LayoutLM
* OCR
* Semantic Similarity
* Explainable AI (XAI)
* Document Intelligence

---

# 👨‍💻 Team Roles (Example)

| Role               | Responsibility                |
| ------------------ | ----------------------------- |
| Project Lead       | Coordination & architecture   |
| NLP Engineer       | Transformer & semantic models |
| Backend Developer  | FastAPI APIs                  |
| Frontend Developer | React dashboard               |
| OCR Engineer       | Tesseract integration         |
| AI Engineer        | LayoutLM integration          |
| Database Engineer  | Storage & audit logs          |
| QA & Documentation | Testing & reports             |

---

# 📚 References

## HuggingFace Transformers

[https://huggingface.co/docs/transformers/index](https://huggingface.co/docs/transformers/index)

## LayoutLM Documentation

[https://huggingface.co/docs/transformers/model_doc/layoutlm](https://huggingface.co/docs/transformers/model_doc/layoutlm)

## FastAPI

[https://fastapi.tiangolo.com](https://fastapi.tiangolo.com)

## Tesseract OCR

[https://github.com/tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract)

## Sentence Transformers

[https://www.sbert.net](https://www.sbert.net)

---

# 🤝 Contribution

Contributions are welcome.

Fork the repository and submit a pull request.

---

# 📜 License

This project is developed for educational, research, and hackathon purposes.

---

# 🙌 Acknowledgements

Special thanks to:

* HuggingFace
* FastAPI
* Open-source AI community
* Government procurement innovation initiatives

---

# ⭐ Final Note

TenderAI demonstrates how modern AI technologies such as Transformers, LayoutLM, OCR, and Explainable AI can transform traditional government procurement workflows into scalable, transparent, and intelligent digital systems.
