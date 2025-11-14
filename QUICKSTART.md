# Quick Start Guide

Get started with the Sentence Segmentation Toolkit in minutes!

## Step 1: Setup

```bash
# Navigate to the project
cd sentence-segmentation

# Create virtual environment (if not done yet)
uv venv

# Activate environment
source activate.sh

# Install dependencies (if not done yet)
uv pip install -r requirements.txt

# Verify setup
python verify_setup.py
```

## Step 2: Try PySBD (No model download needed!)

```bash
python examples/pysbd_example.py
```

Output:
```
============================================================
PySBD Sentence Segmentation Example
============================================================

Initializing PySBD segmenter...

--- Example 1 ---
Input: Hello world. This is a test. How are you doing today?

Segmented sentences:
  1. Hello world.
  2. This is a test.
  3. How are you doing today?
...
```

## Step 3: Download Models for Other Frameworks

### NLTK
```bash
python -c "import nltk; nltk.download('punkt')"
python examples/nltk_example.py
```

### spaCy
```bash
python -m spacy download en_core_web_sm
python examples/spacy_example.py
```

### Stanza (Note: This is slow on first run as it downloads the model)
```bash
python -c "import stanza; stanza.download('en')"
python examples/stanza_example.py
```

## Step 4: Use the Unified API

Create a new Python file `my_test.py`:

```python
from sentence_segmentation import SentenceSegmenter

# Choose your framework: 'nltk', 'spacy', 'pysbd', 'stanza'
segmenter = SentenceSegmenter(framework='pysbd')

# Segment some text
text = """
Dr. Smith went to Washington D.C. yesterday.
He met with several officials.
The meeting lasted 2.5 hours.
"""

sentences = segmenter.segment(text)

print(f"Found {len(sentences)} sentences:")
for i, sentence in enumerate(sentences, 1):
    print(f"{i}. {sentence.strip()}")
```

Run it:
```bash
python my_test.py
```

## Step 5: Compare Frameworks

Create `compare.py`:

```python
from sentence_segmentation import SentenceSegmenter

text = "Dr. Smith went to Washington D.C. He met with Prof. Johnson."

frameworks = ['nltk', 'spacy', 'pysbd', 'stanza']

for framework in frameworks:
    try:
        print(f"\n{framework.upper()}:")
        segmenter = SentenceSegmenter(framework=framework)
        sentences = segmenter.segment(text)
        for i, sent in enumerate(sentences, 1):
            print(f"  {i}. {sent}")

        # Benchmark
        results = segmenter.benchmark(text, iterations=100)
        print(f"  Speed: {results['average_time']*1000:.2f} ms per segment")
    except Exception as e:
        print(f"  Error: {e}")
```

## Tips

1. **Start with PySBD** - No model download required, fast, and accurate
2. **Use spaCy for production** - Good balance of speed and accuracy
3. **Use NLTK for simplicity** - Lightweight and reliable
4. **Use Stanza for research** - Highest accuracy, but slower
5. **Avoid BlingFire on ARM Macs** - Known compatibility issues

## Next Steps

- Read the full [README.md](README.md)
- Check out the [examples/](examples/) directory
- Run tests: `pytest tests/`
- Customize the `SentenceSegmenter` class in `src/sentence_segmentation/segmenter.py`
