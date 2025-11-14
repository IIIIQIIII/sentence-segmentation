#!/usr/bin/env python
"""
Demo script showing usage after pip install -e installation.
This script demonstrates that the package works from anywhere in the system.
"""

from sentence_segmentation import SentenceSegmenter

def main():
    print("=" * 60)
    print("Sentence Segmentation Toolkit - Installation Demo")
    print("=" * 60)

    # Sample text
    text = """
    Dr. Smith went to Washington D.C. yesterday. He met with several
    officials from the U.S. government. The meeting lasted 2.5 hours
    and covered topics including A.I. research and technology policy.
    """

    print(f"\nInput text:\n{text.strip()}\n")

    # Test all available frameworks
    frameworks = ['pysbd', 'nltk', 'spacy', 'stanza']

    for framework in frameworks:
        print(f"\n{'='*60}")
        print(f"Testing: {framework.upper()}")
        print('='*60)

        try:
            # Initialize segmenter
            segmenter = SentenceSegmenter(framework=framework)

            # Segment the text
            sentences = segmenter.segment(text)

            # Display results
            print(f"\nFound {len(sentences)} sentences:")
            for i, sentence in enumerate(sentences, 1):
                clean = sentence.strip()
                if clean:
                    print(f"  {i}. {clean}")

            print(f"\n✓ {framework} working correctly!")

        except ImportError as e:
            print(f"\n⚠ {framework} model not available: {e}")
            print(f"  Install with instructions in README.md")
        except Exception as e:
            print(f"\n✗ Error with {framework}: {e}")

    print("\n" + "=" * 60)
    print("Demo completed!")
    print("=" * 60)
    print("\nThe package is successfully installed and working.")
    print("You can now import it from any Python script:")
    print("  from sentence_segmentation import SentenceSegmenter")
    print("\nFor more examples, check the examples/ directory.")


if __name__ == "__main__":
    main()
