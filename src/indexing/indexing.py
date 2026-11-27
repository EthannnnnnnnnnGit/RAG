from pathlib import Path
from src.indexing.chunking import (PythonChunking, MarkdownChunking,
                                   TextChunking)


class Indexing:
    def __init__(self, chunk_size: int):
        self.path = Path("data/raw")
        self.get_files()
        self.py_chunk = PythonChunking(self.python_files, chunk_size)
        self.md_chunk = MarkdownChunking(self.markdown_files, chunk_size)
        self.txt_chunk = TextChunking(self.text_files, chunk_size)
        self.py_chunk.read_files()
        self.md_chunk.read_files()
        self.txt_chunk.read_files()
        self.chunks = self.py_chunk.chunks + self.md_chunk.chunks + self.txt_chunk.chunks

    def get_files(self):
        self.python_files = list(self.path.rglob("*.py"))
        self.markdown_files = list(self.path.rglob("*.md"))
        self.text_files = list(self.path.rglob("*.txt"))
