from langchain_text_splitters import RecursiveCharacterTextSplitter
import BM25
import time


text = "if True: return (None)"
splitter = RecursiveCharacterTextSplitter(chunk_size=6, chunk_overlap=0)
chunks = splitter.split_text(text)
retrieval = BM25.index(chunks)
start = time.time()
print(retrieval.search(["True"], k=6))
print(time.time() - start)
