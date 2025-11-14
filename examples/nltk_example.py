"""
NLTK Sentence Segmentation Example

NLTK is a classic NLP library with good performance and accuracy.
It uses the Punkt tokenizer for sentence boundary detection.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from sentence_segmentation import SentenceSegmenter


def main():
    print("=" * 60)
    print("NLTK Sentence Segmentation Example")
    print("=" * 60)

    # Sample texts to segment
    texts = [
        "Hello world. This is a test. How are you doing today?",
        "Dr. Smith went to Washington D.C. He met with Prof. Johnson. They discussed A.I. research.",
        "I love Python! It's amazing. Don't you agree?",
        "The U.S.A. is a country. The U.K. is another. Both are English-speaking.",
    ]

    # Initialize NLTK segmenter
    print("\nInitializing NLTK segmenter...")
    segmenter = SentenceSegmenter(framework='nltk')

    # Process each text
    for i, text in enumerate(texts, 1):
        print(f"\n--- Example {i} ---")
        print(f"Input: {text}")
        print("\nSegmented sentences:")

        sentences = segmenter.segment(text)
        for j, sentence in enumerate(sentences, 1):
            print(f"  {j}. {sentence}")

    # Benchmark
    print("\n" + "=" * 60)
    print("Performance Benchmark")
    print("=" * 60)

    benchmark_text = " ".join(texts)
    results = segmenter.benchmark(benchmark_text, iterations=1000)

    print(f"Framework: {results['framework']}")
    print(f"Total time: {results['total_time']:.4f} seconds")
    print(f"Average time per segment: {results['average_time']*1000:.4f} ms")
    print(f"Throughput: {results['sentences_per_second']:.2f} segments/second")


if __name__ == "__main__":
    main()
