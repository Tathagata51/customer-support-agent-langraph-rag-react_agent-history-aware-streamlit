from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode
from customer_support_agent.chat_bot_functionality.tools import fetch_tools

chat_history = []

chat_message = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful customer support assistant with access to tools. Use the customer_support_data_retriever tool when users ask about products, services, or support issues. Always pass the user's query as the 'query' parameter to the tool."),
    ("placeholder", "{messages}")
])

langgraph_llm = (ChatGoogleGenerativeAI(model="models/gemini-2.5-flash", temperature=0)
                 .bind_tools(fetch_tools(chat_history)))

def agent_reasoning_node(state: MessagesState) -> MessagesState:
    '''
    Run the agent reasoning node
    '''
    response = langgraph_llm.invoke(state["messages"])
    return {"messages": [response]}

tool_nude = ToolNode(fetch_tools(chat_history))