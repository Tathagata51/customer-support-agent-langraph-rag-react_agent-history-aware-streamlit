from langchain import hub
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.history_aware_retriever import create_history_aware_retriever
from langchain.chains.retrieval import create_retrieval_chain
from langchain_community.chat_models.litellm_router import model_extra_key_name
from langchain_pinecone import PineconeVectorStore
from langchain_huggingface import HuggingFaceEmbeddings

from customer_support_agent.util.util import vector_database, embedding,llm

embedding=embedding
vectorstore=vector_database

def get_retriver_chain():
    retrieval_qa_chat_prompt = hub.pull("langchain-ai/retrieval-qa-chat")
    rephrase_prompt = hub.pull("langchain-ai/chat-langchain-rephrase")
    history_aware_retriver=create_history_aware_retriever(
        llm=llm,retriever=vectorstore.as_retriever(), prompt=rephrase_prompt
    )
    stuff_document_chain=create_stuff_documents_chain(
        llm=llm,
        prompt=retrieval_qa_chat_prompt
    )
    retrival_chain=create_retrieval_chain(
        retriever=history_aware_retriver,
        combine_docs_chain=stuff_document_chain
    )

    return retrival_chain

if __name__=="__main__":
    chain=get_retriver_chain()
    chat_history=[]
    res=chain.invoke({"input":"Tell me about Initial charge of SmartWatch Pro X1",
                      "chat_history":chat_history})
    answer=res['answer']
    chat_history.append(answer)
    print(answer)
    res = chain.invoke({"input": "Tell me about Key features os that watch",
                        "chat_history": chat_history})
    answer = res['answer']
    chat_history.append(answer)
    print(answer)
    res = chain.invoke({"input": "Tell me abot the battery if",
                        "chat_history": chat_history})
    answer = res['answer']
    chat_history.append(answer)
    print(answer)
