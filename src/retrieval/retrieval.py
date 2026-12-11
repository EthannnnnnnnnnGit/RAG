from src.models.minimal_source import MinimalSource
from src.models.answers import MinimalSearchResults
from src.models.questions import UnansweredQuestion
import numpy as np
import re


class Indexed:
    chunk: MinimalSource
    words: dict[str, int] = dict()
    score: int = 0


class Retrieval:
    def __init__(self):
        self.indexed: list[Indexed] = []
        self.k1 = 1.2

    def split_words(self, string: str) -> list[str]:
        return re.split(r"[ \(\):]+", string)

    def index(self, chunks: list[MinimalSource]) -> None:
        for chunk in chunks:
            self.index_chunk(chunk)

    def index_chunk(self, chunk: MinimalSource) -> None:
        words = self.split_words(chunk.text)
        index = Indexed()
        index.chunk = chunk
        for word in words:
            if index.words.get(word):
                index.words[word] += 1
            else:
                index.word[word] = 1
        self.indexed.append(index)

    def search(self, question: UnansweredQuestion,
               k: int) -> MinimalSearchResults:
        words = self.split_words(question.question)
        scores: list = []
        for chunk in self.indexed:
            scores.append(self.evaluate(chunk, words))
        result = MinimalSearchResults()
        result.question = question.question
        result.question_id = question.question_id
        for _ in range(k):
            if scores:
                result.retrieved_sources.append(
                    self.indexed[np.argmax(scores)]
                )
        return result

    def define_vars(self, words: list[str]) -> None:
        self.nb_docs: list = [0] * len(words)
        tot_size = 0
        for chunk in self.indexed:
            for i, word in words:
                if word in chunk:
                    self.nb_docs[i] += 1
            tot_size += len(chunk)
        self.len = len(self.indexed)
        self.avrg = tot_size / self.len

    def evaluate(self, chunk: Indexed, words: list[str]) -> float:
        score = 0
        chunk_len = len(chunk)
        for i, word in enumerate(words):
            if chunk.words.get(word):
                occur = chunk.words[word]
                idf = np.log((((self.len - self.nb_docs[i] + 0.5) /
                               (self.nb_docs[i] + 0.5)) + 1))
                score += idf * ((occur * (self.k1 + 1)) /
                                ((occur + self.k1) *
                                 (1 - self.b + self.b *
                                  (chunk_len / self.avrg))))
        return score
