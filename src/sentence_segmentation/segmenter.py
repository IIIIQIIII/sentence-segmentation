"""
Unified sentence segmentation interface for multiple NLP frameworks.
"""

from typing import List, Optional
import warnings


class SentenceSegmenter:
    """
    A unified interface for sentence segmentation using various NLP frameworks.

    Supported frameworks:
    - nltk: Natural Language Toolkit
    - spacy: Industrial-strength NLP
    - pysbd: Python Sentence Boundary Disambiguation
    - stanza: Stanford NLP
    - blingfire: Microsoft's fast text analysis

    Example:
        >>> segmenter = SentenceSegmenter(framework='spacy')
        >>> sentences = segmenter.segment("Hello world. How are you?")
        >>> print(sentences)
        ['Hello world.', 'How are you?']
    """

    SUPPORTED_FRAMEWORKS = ['nltk', 'spacy', 'pysbd', 'stanza', 'blingfire']

    def __init__(self, framework: str = 'spacy', language: str = 'en'):
        """
        Initialize the sentence segmenter.

        Args:
            framework: The NLP framework to use ('nltk', 'spacy', 'pysbd', 'stanza', 'blingfire')
            language: Language code (default: 'en' for English)

        Raises:
            ValueError: If the framework is not supported
            ImportError: If the required framework is not installed
        """
        if framework not in self.SUPPORTED_FRAMEWORKS:
            raise ValueError(
                f"Framework '{framework}' not supported. "
                f"Choose from: {', '.join(self.SUPPORTED_FRAMEWORKS)}"
            )

        self.framework = framework
        self.language = language
        self._model = None
        self._initialize_framework()

    def _initialize_framework(self):
        """Initialize the selected framework and load necessary models."""
        if self.framework == 'nltk':
            self._initialize_nltk()
        elif self.framework == 'spacy':
            self._initialize_spacy()
        elif self.framework == 'pysbd':
            self._initialize_pysbd()
        elif self.framework == 'stanza':
            self._initialize_stanza()
        elif self.framework == 'blingfire':
            self._initialize_blingfire()

    def _initialize_nltk(self):
        """Initialize NLTK."""
        try:
            import nltk
            try:
                nltk.data.find('tokenizers/punkt')
            except LookupError:
                warnings.warn(
                    "NLTK punkt tokenizer not found. Downloading now...",
                    UserWarning
                )
                nltk.download('punkt', quiet=True)
            self._model = nltk
        except ImportError:
            raise ImportError(
                "NLTK is not installed. Install it with: pip install nltk"
            )

    def _initialize_spacy(self):
        """Initialize spaCy."""
        try:
            import spacy
            model_name = f"{self.language}_core_web_sm"
            try:
                self._model = spacy.load(model_name)
            except OSError:
                raise ImportError(
                    f"spaCy model '{model_name}' not found. "
                    f"Install it with: python -m spacy download {model_name}"
                )
        except ImportError:
            raise ImportError(
                "spaCy is not installed. Install it with: pip install spacy"
            )

    def _initialize_pysbd(self):
        """Initialize PySBD."""
        try:
            import pysbd
            self._model = pysbd.Segmenter(language=self.language, clean=False)
        except ImportError:
            raise ImportError(
                "PySBD is not installed. Install it with: pip install pysbd"
            )

    def _initialize_stanza(self):
        """Initialize Stanza."""
        try:
            import stanza
            try:
                self._model = stanza.Pipeline(
                    lang=self.language,
                    processors='tokenize',
                    verbose=False
                )
            except Exception as e:
                raise ImportError(
                    f"Stanza model for '{self.language}' not found. "
                    f"Download it with: python -c \"import stanza; stanza.download('{self.language}')\""
                )
        except ImportError:
            raise ImportError(
                "Stanza is not installed. Install it with: pip install stanza"
            )

    def _initialize_blingfire(self):
        """Initialize BlingFire."""
        try:
            import blingfire
            self._model = blingfire
        except ImportError:
            raise ImportError(
                "BlingFire is not installed. Install it with: pip install blingfire"
            )

    def segment(self, text: str) -> List[str]:
        """
        Segment text into sentences.

        Args:
            text: The text to segment

        Returns:
            A list of sentences

        Example:
            >>> segmenter = SentenceSegmenter(framework='nltk')
            >>> segmenter.segment("Hello. How are you?")
            ['Hello.', 'How are you?']
        """
        if not text or not text.strip():
            return []

        if self.framework == 'nltk':
            return self._segment_nltk(text)
        elif self.framework == 'spacy':
            return self._segment_spacy(text)
        elif self.framework == 'pysbd':
            return self._segment_pysbd(text)
        elif self.framework == 'stanza':
            return self._segment_stanza(text)
        elif self.framework == 'blingfire':
            return self._segment_blingfire(text)

    def _segment_nltk(self, text: str) -> List[str]:
        """Segment using NLTK."""
        return self._model.sent_tokenize(text)

    def _segment_spacy(self, text: str) -> List[str]:
        """Segment using spaCy."""
        doc = self._model(text)
        return [sent.text.strip() for sent in doc.sents]

    def _segment_pysbd(self, text: str) -> List[str]:
        """Segment using PySBD."""
        return self._model.segment(text)

    def _segment_stanza(self, text: str) -> List[str]:
        """Segment using Stanza."""
        doc = self._model(text)
        sentences = []
        for sentence in doc.sentences:
            sentences.append(sentence.text)
        return sentences

    def _segment_blingfire(self, text: str) -> List[str]:
        """Segment using BlingFire."""
        result = self._model.text_to_sentences(text)
        return result.split('\n') if result else []

    def benchmark(self, text: str, iterations: int = 100) -> dict:
        """
        Benchmark the segmentation speed.

        Args:
            text: The text to segment
            iterations: Number of iterations for benchmarking

        Returns:
            Dictionary with timing information
        """
        import time

        start = time.time()
        for _ in range(iterations):
            self.segment(text)
        end = time.time()

        total_time = end - start
        avg_time = total_time / iterations

        return {
            'framework': self.framework,
            'total_time': total_time,
            'average_time': avg_time,
            'iterations': iterations,
            'sentences_per_second': iterations / total_time
        }
