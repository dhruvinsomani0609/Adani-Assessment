# Quick Start Guide

## 1. Setup (First Time Only)

### Option A: Automated Setup (Windows)
```bash
setup.bat
```

### Option B: Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Configure API Key

```bash
# Copy environment template
copy .env.example .env

# Edit .env and add your Google Gemini API key
# GOOGLE_API_KEY=your-google-api-key-here
```

## 3. Run the System

### Interactive Mode
```bash
python main.py path\to\your\document.pdf
```

### Run Acceptance Tests
```bash
python test_acceptance.py path\to\your\document.pdf
```

## Example Usage

```bash
# After uploading your PDF to the project directory
python main.py adani_report.pdf
```

Then ask questions like:
- "What are the major business segments?"
- "What is the consolidated total income in H1-26?"
- "Summarize airport performance"

## Troubleshooting

### "GOOGLE_API_KEY not found"
Make sure you:
1. Created `.env` file (not `.env.example`)
2. Added your API key: `GOOGLE_API_KEY=your-google-api-key-here`

### "No module named 'fitz'"
Run: `pip install pymupdf`

### "PDF file not found"
Use the correct path to your PDF:
```bash
python main.py "C:\path\to\document.pdf"
```

## Next Steps

See [README.md](README.md) for full documentation.
