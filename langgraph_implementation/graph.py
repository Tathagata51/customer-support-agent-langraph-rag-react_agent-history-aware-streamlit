from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, END, MessagesState
from customer_support_agent.langgraph_implementation.nodes import agent_reasoning_node,tool_nude

load_dotenv()

NODE_REASON= "agent_reason"
NODE_ACT= "act"
LAST=-1
flow=StateGraph(MessagesState)
def decide_node(state:MessagesState):
    if not state['messages'][LAST].tool_calls:
        return END
    return NODE_ACT
#START FLOW
#CREATE NODE
flow.add_node(NODE_REASON, agent_reasoning_node)
flow.add_node(NODE_ACT, tool_nude)
#SET ENTRY POINT
flow.set_entry_point(NODE_REASON)
#SET EDGES
flow.add_conditional_edges(NODE_REASON,decide_node,{END:END,NODE_ACT:NODE_ACT})
flow.add_edge(NODE_ACT,NODE_REASON)
app=flow.compile()

def call_graph(user_input,chat_history=[]):
    human_input = HumanMessage(content=user_input)
    answer = app.invoke({"messages": chat_history + [human_input]})
    ai_message = answer["messages"][-1]
    new_chat_history=[]
    new_chat_history.append(human_input)
    new_chat_history.append(ai_message)
    formatted_chat_history = {"input": user_input, "output": ai_message.content}
    return ai_message.content,chat_history+new_chat_history,formatted_chat_history

if __name__=="__main__":
    chat_history=[]
    print("hello langgraph")
    while True:
        user_input=input("You:")
        if user_input.lower() in ["exit","quit"]:
            break
        answer,chat_history,formatted_chat_history = take_query(user_input,chat_history)
        print(chat_history)
