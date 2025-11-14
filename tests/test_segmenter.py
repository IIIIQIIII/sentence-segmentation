"""
Unit tests for sentence segmenter.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import pytest
from sentence_segmentation import SentenceSegmenter


class TestSentenceSegmenter:
    """Test cases for SentenceSegmenter class."""

    def test_initialization_valid_framework(self):
        """Test that valid frameworks can be initialized."""
        for framework in ['nltk', 'spacy', 'pysbd', 'stanza', 'blingfire']:
            # We'll just test initialization, not actual segmentation
            # since models might not be downloaded yet
            try:
                segmenter = SentenceSegmenter(framework=framework)
                assert segmenter.framework == framework
            except ImportError:
                # Skip if models not downloaded
                pytest.skip(f"Models for {framework} not downloaded")

    def test_initialization_invalid_framework(self):
        """Test that invalid framework raises ValueError."""
        with pytest.raises(ValueError):
            SentenceSegmenter(framework='invalid_framework')

    def test_empty_text(self):
        """Test segmentation of empty text."""
        segmenter = SentenceSegmenter(framework='pysbd')  # PySBD doesn't need model download
        assert segmenter.segment("") == []
        assert segmenter.segment("   ") == []

    def test_basic_segmentation(self):
        """Test basic sentence segmentation."""
        segmenter = SentenceSegmenter(framework='pysbd')
        text = "Hello world. This is a test. How are you?"
        sentences = segmenter.segment(text)

        assert len(sentences) == 3
        assert "Hello world." in sentences[0]
        assert "test" in sentences[1]
        assert "How are you?" in sentences[2]

    def test_single_sentence(self):
        """Test text with single sentence."""
        segmenter = SentenceSegmenter(framework='pysbd')
        text = "This is a single sentence"
        sentences = segmenter.segment(text)

        assert len(sentences) == 1
        assert sentences[0] == text

    def test_abbreviations(self):
        """Test handling of abbreviations."""
        segmenter = SentenceSegmenter(framework='pysbd')
        text = "Dr. Smith went to Washington D.C. He was happy."
        sentences = segmenter.segment(text)

        # Should be 2 sentences, not broken at abbreviations
        assert len(sentences) == 2

    def test_benchmark(self):
        """Test benchmark functionality."""
        segmenter = SentenceSegmenter(framework='pysbd')
        text = "Hello world. This is a test."

        results = segmenter.benchmark(text, iterations=10)

        assert 'framework' in results
        assert 'total_time' in results
        assert 'average_time' in results
        assert 'iterations' in results
        assert 'sentences_per_second' in results
        assert results['framework'] == 'pysbd'
        assert results['iterations'] == 10
        assert results['total_time'] > 0
        assert results['average_time'] > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
