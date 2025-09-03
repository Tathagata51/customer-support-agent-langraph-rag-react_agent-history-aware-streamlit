import streamlit as st

from customer_support_agent.langgraph_implementation.graph import call_graph

if "formatted_chat_history" not in st.session_state:
    st.session_state["formatted_chat_history"] = []
if "graph_chat_history" not in st.session_state:
    st.session_state["graph_chat_history"] = []

st.write("Customer support agent")

# Display chat history
for chat in st.session_state["formatted_chat_history"]:
    with st.chat_message("user"):
        st.write(chat["input"])
    with st.chat_message("assistant"):
        st.write(chat["output"])

# Input box at the bottom
if prompt := st.chat_input("What is your query"):
    # Add user message to chat history immediately
    with st.chat_message("user"):
        st.write(prompt)

    # Get response from agent
    answer,graph_chat_history,formatted_chat_history = call_graph(prompt, st.session_state["graph_chat_history"])

    # Display assistant response immediately
    with st.chat_message("assistant"):
        st.write(answer)

    # Update session state
    st.session_state["graph_chat_history"]=graph_chat_history
    st.session_state["formatted_chat_history"].append(formatted_chat_history)