import os

import pandas as pd
from langchain_community.document_loaders import TextLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_DIR = "data"
CHROMA_DIR = "chroma_db"


def get_retriever():
    os.makedirs(DATA_DIR, exist_ok=True)
    sample_file = os.path.join(DATA_DIR, "sample_cases.txt")
    if not os.path.exists(sample_file):
        with open(sample_file, "w", encoding="utf-8") as f:
            f.write("案例1：冒充公检法诈骗。骗子自称警察，要求受害者将资金转入安全账户。\n")
            f.write("案例2：刷单诈骗。以兼职刷单为名，先返还小额佣金，诱骗大额投入后失联。\n")
            f.write("案例3：杀猪盘诈骗。通过交友建立信任，诱导投资虚假平台。\n")

    documents = []
    for filename in os.listdir(DATA_DIR):
        file_path = os.path.join(DATA_DIR, filename)
        if filename.endswith(".txt"):
            loader = TextLoader(file_path, encoding="utf-8")
            documents.extend(loader.load())
        elif filename.endswith(".csv"):
            df = pd.read_csv(file_path)
            for _, row in df.iterrows():
                text = " ".join(map(str, row.values))
                documents.append(Document(page_content=text, metadata={"source": filename}))

    if not documents:
        return None

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        separators=["\n", "。", "！", "？", "，", " ", ""],
    )
    chunks = text_splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(model_name="shibing624/text2vec-base-chinese")
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR,
    )
    return vectorstore.as_retriever(search_kwargs={"k": 2})
