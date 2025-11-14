"""
Quick verification script to check if the environment is set up correctly.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

print("=" * 60)
print("Sentence Segmentation Toolkit - Setup Verification")
print("=" * 60)

# Check Python version
print(f"\n✓ Python version: {sys.version}")

# Check core dependencies
print("\nChecking dependencies...")

dependencies = {
    'nltk': 'NLTK',
    'spacy': 'spaCy',
    'pysbd': 'PySBD',
    'stanza': 'Stanza',
    'blingfire': 'BlingFire',
    'dotenv': 'python-dotenv'
}

missing = []
installed = []

for module, name in dependencies.items():
    try:
        __import__(module)
        print(f"  ✓ {name}")
        installed.append(name)
    except ImportError:
        print(f"  ✗ {name} - Not installed")
        missing.append(name)
    except OSError as e:
        if 'blingfire' in str(e).lower() or 'incompatible architecture' in str(e).lower():
            print(f"  ⚠ {name} - Installed but incompatible architecture (x86_64 vs arm64)")
            print(f"    This is a known issue on ARM Macs. Other frameworks will work fine.")
            installed.append(name + " (incompatible)")
        else:
            print(f"  ✗ {name} - Error: {e}")
            missing.append(name)

# Check our package
print("\nChecking sentence_segmentation package...")
try:
    from sentence_segmentation import SentenceSegmenter
    print("  ✓ sentence_segmentation module")

    # Quick test with PySBD (no model download required)
    print("\nRunning quick test with PySBD...")
    segmenter = SentenceSegmenter(framework='pysbd')
    test_text = "Hello world. This is a test."
    sentences = segmenter.segment(test_text)
    print(f"  Input: {test_text}")
    print(f"  Output: {len(sentences)} sentences")
    for i, sent in enumerate(sentences, 1):
        print(f"    {i}. {sent}")
    print("  ✓ Basic segmentation works!")

except Exception as e:
    print(f"  ✗ Error: {e}")
    missing.append("sentence_segmentation")

# Summary
print("\n" + "=" * 60)
print("Summary")
print("=" * 60)
print(f"Installed: {len(installed)}/{len(dependencies)} dependencies")

if missing:
    print(f"\nMissing dependencies: {', '.join(missing)}")
    print("\nTo install missing dependencies:")
    print("  uv pip install -r requirements.txt")
else:
    print("\n✓ All dependencies installed!")
    print("\nNext steps:")
    print("  1. Download NLP models:")
    print("     - NLTK: python -c \"import nltk; nltk.download('punkt')\"")
    print("     - spaCy: python -m spacy download en_core_web_sm")
    print("     - Stanza: python -c \"import stanza; stanza.download('en')\"")
    print("  2. Run examples:")
    print("     python examples/pysbd_example.py")
    print("     python examples/nltk_example.py")
    print("  3. Run tests:")
    print("     pytest tests/")

print("\n" + "=" * 60)
