from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_pinecone import PineconeVectorStore
from langchain_huggingface import HuggingFaceEmbeddings

text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=500)
embedding=HuggingFaceEmbeddings(
    model_name="mixedbread-ai/mxbai-embed-large-v1",
    model_kwargs={"device": "cpu"}
)
vector_database=PineconeVectorStore(index_name="customer-support-docs",embedding=embedding)
llm=ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")