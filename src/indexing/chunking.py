from langchain_text_splitters import Language, RecursiveCharacterTextSplitter
import re


class PythonChunking:
    def __init__(self, files, chunk_size) -> None:
        self.files = files
        self.splitter = RecursiveCharacterTextSplitter.from_language(
            language=Language.PYTHON, chunk_size=chunk_size, chunk_overlap=0
        )

    def read_files(self):
        self.data = dict()
        for file in self.files:
            try:
                with open(file, "r") as f:
                    data = f.read()
                self.data.update({file: data})
            except OSError:
                continue
        self.chunks = self.splitter.create_documents(
            list(self.data.values())
        )


class MarkdownChunking:
    def __init__(self, files, chunk_size) -> None:
        self.files = files
        self.splitter = RecursiveCharacterTextSplitter.from_language(
            language=Language.MARKDOWN, chunk_size=chunk_size, chunk_overlap=0
        )

    def read_files(self):
        self.data = dict()
        for file in self.files:
            try:
                with open(file, "r") as f:
                    data = f.read()
                self.data.update({file: data})
            except OSError:
                continue
        self.chunks = self.splitter.create_documents(
            list(self.data.values())
        )


class TextChunking:
    def __init__(self, files, chunk_size) -> None:
        self.files = files
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size, chunk_overlap=0
        )

    def read_files(self):
        self.data = dict()
        for file in self.files:
            try:
                with open(file, "r") as f:
                    data = f.read()
                self.data.update({file: data})
            except OSError:
                continue
        self.chunks = self.splitter.create_documents(
            list(self.data.values())
        )


class Chunking():
    def __init__(self, size: int) -> None:
        self.size = size

    def chunking(self, text: str, seperators: list[str]):
        finished = False
        chunks = [text]
        while finished:
            for chunk in chunks:
                self.check_chunk(chunk)

    def check_check(self, chunk: str) -> ...:
        ...
