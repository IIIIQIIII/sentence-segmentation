# Installation Guide

This document provides detailed installation instructions for the Sentence Segmentation Toolkit.

## Installation Methods

### Method 1: Editable Installation (Recommended for Development)

If you want to modify the code or contribute to the project, install in editable mode:

```bash
# Navigate to the project directory
cd sentence-segmentation

# Create virtual environment
uv venv
# or: python -m venv .venv

# Activate the environment
source activate.sh
# or: source .venv/bin/activate

# Install in editable mode with uv
uv pip install -e .

# Or with pip
pip install -e .
```

**Benefits of editable installation:**
- Code changes take effect immediately without reinstalling
- Perfect for development and testing
- Package is installed as a link to the source code

**Usage after installation:**
```python
from sentence_segmentation import SentenceSegmenter

segmenter = SentenceSegmenter(framework='pysbd')
sentences = segmenter.segment("Hello world. This is a test.")
print(sentences)
```

### Method 2: Regular Installation from Source

For production use without development needs:

```bash
# Navigate to the project directory
cd sentence-segmentation

# Install with uv
uv pip install .

# Or with pip
pip install .
```

### Method 3: Install with Dependencies

Install the package along with all dependencies:

```bash
# Install with main dependencies
uv pip install -e .

# Install with development dependencies
uv pip install -e ".[dev]"
```

Development dependencies include:
- pytest (testing)
- black (code formatting)
- flake8 (linting)
- mypy (type checking)

## Post-Installation Steps

### 1. Download NLP Models

After installation, download the required models for each framework:

```bash
# NLTK punkt tokenizer
python -c "import nltk; nltk.download('punkt')"

# spaCy English model
uv pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl

# Stanza English model
python -c "import stanza; stanza.download('en')"
```

### 2. Verify Installation

Run the verification script:

```bash
python verify_setup.py
```

Or test manually:

```python
from sentence_segmentation import SentenceSegmenter

# Test with PySBD (no model download needed)
segmenter = SentenceSegmenter(framework='pysbd')
result = segmenter.segment("Hello. World.")
print(result)  # ['Hello. ', 'World.']
```

## Package Information

After installation, you can check package details:

```bash
# Show package info
uv pip show sentence-segmentation

# List installed packages
uv pip list | grep sentence
```

## Uninstallation

To remove the package:

```bash
# With uv
uv pip uninstall sentence-segmentation

# With pip
pip uninstall sentence-segmentation
```

## Directory Structure

The package follows the `src` layout:

```
sentence-segmentation/
├── src/
│   └── sentence_segmentation/    # Main package
│       ├── __init__.py
│       └── segmenter.py
├── pyproject.toml                # Package configuration
└── setup.py                      # (auto-generated if needed)
```

## Troubleshooting

**Issue: Package not found after installation**
- Make sure you're using the correct Python environment
- Check with: `which python` and `python -c "import sys; print(sys.prefix)"`

**Issue: Import error**
- Verify installation: `uv pip show sentence-segmentation`
- Try reinstalling: `uv pip install -e . --reinstall`

**Issue: ModuleNotFoundError**
- Ensure you activated the virtual environment
- Check PYTHONPATH: `python -c "import sys; print(sys.path)"`

## Development Workflow

For active development:

1. Install in editable mode: `uv pip install -e ".[dev]"`
2. Make changes to source code in `src/sentence_segmentation/`
3. Changes take effect immediately (no reinstall needed)
4. Run tests: `pytest tests/`
5. Format code: `black src/ examples/ tests/`
6. Type check: `mypy src/`

## Building Distribution

To create distribution packages:

```bash
# Install build tools
uv pip install build

# Build wheel and source distribution
python -m build

# Output will be in dist/
# - sentence_segmentation-0.1.0-py3-none-any.whl
# - sentence_segmentation-0.1.0.tar.gz
```

## Publishing to PyPI

(For maintainers only)

```bash
# Install twine
uv pip install twine

# Upload to PyPI
python -m twine upload dist/*
```

After publishing, users can install with:
```bash
pip install sentence-segmentation
```
