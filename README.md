# PDF Q&A System with Grounded Citations

A production-ready conversational Q&A system that answers questions from PDF documents with grounded, cited responses. Built to prevent hallucination and provide transparent evidence for every answer.

## Features

### ✅ Core Capabilities

- **PDF Ingestion & Indexing**: Extract text per page, chunk intelligently, and build vector search index
- **Conversational Q&A**: Multi-turn conversations with context awareness
- **Grounded Answers**: Every answer includes citations pointing to source (page + chunk)
- **Hallucination Prevention**: Responds "Not found in the document" when answer isn't in context
- **Retrieval Visibility**: Shows retrieved chunks, scores, and evidence for debugging

### 🎯 Key Features

- **Hybrid Chunking**: Sentence-aware chunking with configurable overlap
- **Vector Search**: FAISS-based semantic search with similarity scoring
- **Citation Format**: `[p{page}:c{chunk}]` format for precise source tracking
- **Query Rewriting**: Automatically rewrites follow-up questions for better retrieval
- **Conversation History**: Maintains context across multiple turns
- **Debug Mode**: Shows retrieval scores and chunk snippets

## Architecture

```
┌─────────────┐
│   PDF File  │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ PDF Processor   │  Extract text per page
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Text Chunker    │  Chunk with metadata (page, chunk_id)
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Vector Store    │  Embed + Index with FAISS
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│   Q&A Engine    │  Retrieve + Generate grounded answers
└─────────────────┘
```

## Installation

### Prerequisites

- Python 3.8+
- Google Gemini API key

### Setup

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Configure environment**:
```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your Google Gemini API key
# GOOGLE_API_KEY=your-google-api-key-here
```

## Usage

### Interactive Mode

Run the system in interactive chat mode:

```bash
python main.py path/to/your/document.pdf
```

Example:
```bash
python main.py ./adani_report.pdf
```

The system will:
1. Extract text from the PDF
2. Chunk and index the content
3. Start an interactive Q&A session

### Interactive Commands

- **Ask questions**: Just type your question and press Enter
- **Reset conversation**: Type `reset` to clear history
- **Exit**: Type `quit`, `exit`, or press Ctrl+C

### Example Session

```
You: What are the major business segments discussed in the document?

ANSWER: The major business segments include Airports, Roads, and Energy [p5:c12].

EVIDENCE: [p5:c12] The company operates across three major verticals: 
Airports, Roads, and Energy infrastructure...

RETRIEVAL DEBUG (5 chunks)
[1] p5:c12 (page 5) - Score: 0.8234
    The company operates across three major verticals...
```

## Running Acceptance Tests

Run the automated acceptance test suite:

```bash
python test_acceptance.py path/to/your/document.pdf
```

This will test:
1. ✅ Grounded fact questions
2. ✅ Numeric questions
3. ✅ Cross-section questions
4. ✅ Negative control (not found)
5. ✅ Conversational follow-ups

## Configuration

Edit `config.py` or set environment variables in `.env`:

| Variable | Default | Description |
|----------|---------|-------------|
| `GOOGLE_API_KEY` | - | Your Google Gemini API key (required) |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Sentence transformer model |
| `LLM_MODEL` | `gemini-1.5-flash` | Google Gemini model for Q&A |
| `CHUNK_SIZE` | `500` | Target chunk size in characters |
| `CHUNK_OVERLAP` | `100` | Overlap between chunks |
| `TOP_K_RETRIEVAL` | `5` | Number of chunks to retrieve |

## Project Structure

```
.
├── main.py                 # Main application entry point
├── pdf_processor.py        # PDF text extraction
├── chunker.py             # Text chunking with metadata
├── vector_store.py        # FAISS vector search
├── qa_engine.py           # Q&A with grounding & citations
├── config.py              # Configuration settings
├── test_acceptance.py     # Acceptance test suite
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
└── README.md             # This file
```

## How It Works

### 1. Ingestion & Indexing

```python
# Extract text from PDF page by page
pdf_processor = PDFProcessor("document.pdf")
pages = pdf_processor.extract_text()

# Chunk text with metadata
chunker = TextChunker(chunk_size=500, overlap=100)
chunks = chunker.chunk_pages(pages)

# Build vector index
vector_store = VectorStore()
vector_store.build_index(chunks)
```

### 2. Question Answering

```python
# Retrieve relevant chunks
chunks = vector_store.search(question, top_k=5)

# Generate grounded answer with citations
qa_engine = QAEngine()
result = qa_engine.answer_question(question, chunks)
```

### 3. Citation Format

Every chunk has metadata:
```python
{
    'chunk_id': 42,
    'page_number': 13,
    'text': 'The consolidated revenue...',
    'citation': 'p13:c42'
}
```

Answers include citations like: `[p13:c42]`

## Grounding & Hallucination Prevention

The system uses several techniques to prevent hallucination:

1. **Explicit Instructions**: System prompt emphasizes only using provided context
2. **Low Temperature**: Uses `temperature=0.1` for factual responses
3. **Citation Requirement**: Forces model to cite sources
4. **Context Windowing**: Only provides retrieved chunks as context
5. **Refusal Logic**: Trained to say "Not found in the document" when uncertain

## Acceptance Criteria

### ✅ Minimum (Pass)
- [x] Runs end-to-end
- [x] Retrieves relevant text
- [x] Answers with citations
- [x] No hallucination (correct "Not found" behavior)
- [x] Multi-turn chat loop works

### ✅ Strong
- [x] Robust chunking and metadata
- [x] Good retrieval quality (top-k is relevant)
- [x] Answer format is clean: "Answer + citations + evidence"
- [x] Handles numeric questions without fabricating

### 🎁 Excellent (Bonus)
- [ ] Hybrid retrieval (BM25 + vectors) or reranking
- [ ] Better PDF handling (tables, layout, page headers)
- [ ] Per-sentence citations or evidence mapping
- [ ] Confidence thresholding / refusal logic

## Troubleshooting

### "GOOGLE_API_KEY not found"
Create a `.env` file with your API key:
```bash
GOOGAPI_KEY=your-google-api-key-here
```

### "PDF file not found"
Ensure the PDF path is correct:
```bash
python main.py ./path/to/document.pdf
```

### Poor retrieval quality
Try adjusting configuration:
- Increase `TOP_K_RETRIEVAL` for more context
- Decrease `CHUNK_SIZE` for more granular chunks
- Use a better embedding model (e.g., `all-mpnet-base-v2`)

### Slow indexing
- Use a smaller embedding model
- Reduce chunk count by increasing `CHUNK_SIZE`
- Consider using GPU for embeddings

## Alternative Models

### Using Different Gemini Models

Edit `config.py` or `.env`:

```bash
# Use Gemini 1.5 Pro (better quality)
LLM_MODEL=gemini-1.5-pro

# Use Gemini 1.5 Flash (faster, default)
LLM_MODEL=gemini-1.5-flash
```

### Using Different Embeddings

```bash
# Better quality (slower)
EMBEDDING_MODEL=all-mpnet-base-v2

# Faster (smaller)
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

## License

MIT License - feel free to use for any purpose.

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## Support

For issues or questions, please open an issue on GitHub.
