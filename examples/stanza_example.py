"""
Stanza Sentence Segmentation Example

Stanza is Stanford NLP Group's Python library.
It provides state-of-the-art neural network models for sentence segmentation.
More accurate but slower than rule-based approaches.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from sentence_segmentation import SentenceSegmenter


def main():
    print("=" * 60)
    print("Stanza Sentence Segmentation Example")
    print("=" * 60)

    # Sample texts to segment
    texts = [
        "Hello world. This is a test. How are you doing today?",
        "Dr. Smith went to Washington D.C. He met with Prof. Johnson. They discussed A.I. research.",
        "I love Python! It's amazing. Don't you agree?",
        "The U.S.A. is a country. The U.K. is another. Both are English-speaking.",
        "The company's Q1 results were strong. Revenue grew 25% y.o.y. The CEO was pleased.",
    ]

    # Initialize Stanza segmenter
    print("\nInitializing Stanza segmenter...")
    print("(This may take a moment to load the neural network model...)")
    segmenter = SentenceSegmenter(framework='stanza')
    print("Model loaded successfully!")

    # Process each text
    for i, text in enumerate(texts, 1):
        print(f"\n--- Example {i} ---")
        print(f"Input: {text}")
        print("\nSegmented sentences:")

        sentences = segmenter.segment(text)
        for j, sentence in enumerate(sentences, 1):
            print(f"  {j}. {sentence}")

    # Benchmark (fewer iterations due to slower processing)
    print("\n" + "=" * 60)
    print("Performance Benchmark")
    print("=" * 60)

    benchmark_text = " ".join(texts)
    results = segmenter.benchmark(benchmark_text, iterations=100)  # Fewer iterations

    print(f"Framework: {results['framework']}")
    print(f"Total time: {results['total_time']:.4f} seconds")
    print(f"Average time per segment: {results['average_time']*1000:.4f} ms")
    print(f"Throughput: {results['sentences_per_second']:.2f} segments/second")

    print("\n" + "=" * 60)
    print("Note: Stanza uses neural networks for highest accuracy but is slower.")
    print("Best choice when accuracy is critical and speed is less important.")
    print("=" * 60)


if __name__ == "__main__":
    main()
