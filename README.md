# Sentence Segmentation Toolkit

A comprehensive toolkit for sentence segmentation (sentence boundary detection) using multiple popular NLP frameworks.

## Features

This project provides examples and unified interfaces for the following NLP frameworks:

- **NLTK** - Classic Natural Language Toolkit
- **spaCy** - Industrial-strength NLP
- **PySBD** - Python Sentence Boundary Disambiguation
- **Stanza** - Stanford NLP Group's Python library
- **BlingFire** - Microsoft's fast text analysis library

## Project Structure

```
sentence-segmentation/
├── src/
│   └── sentence_segmentation/
│       ├── __init__.py
│       └── segmenter.py          # Unified API for all frameworks
├── examples/
│   ├── nltk_example.py           # NLTK usage example
│   ├── spacy_example.py          # spaCy usage example
│   ├── pysbd_example.py          # PySBD usage example
│   ├── stanza_example.py         # Stanza usage example
│   └── blingfire_example.py      # BlingFire usage example
├── tests/
│   └── test_segmenter.py         # Unit tests
├── requirements.txt              # Dependencies
├── pyproject.toml               # Project configuration
└── activate.sh                  # Environment activation script
```

## Installation

### Prerequisites

- Python 3.8 or higher
- uv (recommended) or pip

### Setup Steps

1. **Clone or navigate to the project:**
   ```bash
   cd sentence-segmentation
   ```

2. **Create virtual environment using uv:**
   ```bash
   uv venv
   ```

3. **Activate the environment:**
   ```bash
   source activate.sh
   ```

4. **Install dependencies:**
   ```bash
   uv pip install -r requirements.txt
   ```

5. **Download required models:**
   ```bash
   # NLTK punkt tokenizer
   python -c "import nltk; nltk.download('punkt')"

   # spaCy English model
   python -m spacy download en_core_web_sm

   # Stanza English model (first run will auto-download)
   python -c "import stanza; stanza.download('en')"
   ```

### Alternative Installation (using pip)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Quick Start

### Using the Unified API

```python
from sentence_segmentation.segmenter import SentenceSegmenter

# Initialize with your preferred framework
segmenter = SentenceSegmenter(framework='spacy')

# Segment text into sentences
text = "Hello world. This is a test. How are you?"
sentences = segmenter.segment(text)
print(sentences)
```

### Running Examples

```bash
# Run individual framework examples
python examples/nltk_example.py
python examples/spacy_example.py
python examples/pysbd_example.py
python examples/stanza_example.py
python examples/blingfire_example.py
```

## Framework Comparison

| Framework   | Speed | Accuracy | Language Support | Model Size |
|-------------|-------|----------|------------------|------------|
| NLTK        | Fast  | Good     | Many             | Small      |
| spaCy       | Fast  | Excellent| Many             | Medium     |
| PySBD       | Fast  | Good     | Many             | Small      |
| Stanza      | Slow  | Excellent| Many             | Large      |
| BlingFire   | Fastest | Good   | Limited          | Small      |

## Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black src/ examples/ tests/
```

### Type Checking

```bash
mypy src/
```

## Environment Variables

Copy `.env.sample` to `.env` and configure as needed:

```bash
cp .env.sample .env
```

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Follow PEP 8 style guidelines
2. Add tests for new features
3. Update documentation as needed

## License

MIT License

## Resources

- [NLTK Documentation](https://www.nltk.org/)
- [spaCy Documentation](https://spacy.io/)
- [PySBD Documentation](https://github.com/nipunsadvilkar/pySBD)
- [Stanza Documentation](https://stanfordnlp.github.io/stanza/)
- [BlingFire Documentation](https://github.com/microsoft/BlingFire)

## Troubleshooting

### Common Issues

**Issue: Import errors**
- Make sure you've activated the virtual environment: `source activate.sh`
- Verify all dependencies are installed: `uv pip list`

**Issue: Model not found**
- Run the model download commands in the Installation section

**Issue: Permission denied on activate.sh**
- Make the script executable: `chmod +x activate.sh`

**Issue: BlingFire incompatible architecture on ARM Macs (Apple Silicon)**
- BlingFire may have architecture compatibility issues on ARM-based Macs (M1/M2/M3)
- This is a known issue with the pre-built binaries
- Workaround: Use other frameworks (NLTK, spaCy, PySBD, or Stanza) which work perfectly on ARM Macs
- All other frameworks in this toolkit are fully compatible with Apple Silicon
