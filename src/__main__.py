from src.indexing.indexing import Indexing
from src.retrieval.retrieval import Retrieval
import fire


class Pipeline:
    def default(self):
        self.index()
        self.search("How to add 1 and 2?")
        self.search_dataset()
        self.answer()
        self.answer_dataset()
        self.evaluate()

    def index(self, max_chunk_size: int = 2000):
        self.index = Indexing(max_chunk_size)
        self.retrieval = Retrieval()
        self.retrieval.index([str(chunk) for chunk in self.index.chunks])

    def search(self, query: str, k: int = 5):
        print(self.retrieval.search(k, query))

    def search_dataset(self):
        pass

    def answer(self):
        pass

    def answer_dataset(self):
        pass

    def evaluate(self):
        pass


if __name__ == "__main__":
    fire.Fire(component=Pipeline)
