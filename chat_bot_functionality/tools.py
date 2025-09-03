from functools import partial
from langchain_core.tools import Tool
from langchain_tavily import TavilySearch
from pydantic import BaseModel, Field

from customer_support_agent.chat_bot_functionality.rag import get_retriver_chain

def retrive_customer_support_data(query: str, chat_history=[]):
    '''
    :param query: Query From Customer
    :param chat_history: previous chat history
    :return: data retrieved from vector database
    '''
    chain = get_retriver_chain()
    res = chain.invoke({"input": query, "chat_history": chat_history})
    answer = res['answer']
    chat_history.append({"role": "human", "content": query})
    chat_history.append({"role": "ai", "content": answer})
    return answer  # Return just the answer, not the tuple

class CustomerSupportInput(BaseModel):
    query: str = Field(description="The customer support query to search for")

def fetch_tools(chat_history=[]):
    tools = [
        Tool(
            func=lambda query: retrive_customer_support_data(query, chat_history),
            name="customer_support_data_retriever",
            description="Fetches answers for product or any customer support query from vector DB. Use this when customers ask about products, services, or support issues.",
            args_schema=CustomerSupportInput,
        ),
        TavilySearch()
    ]
    return tools