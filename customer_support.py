from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv

from langgraph.graph import StateGraph, START, END
from typing import TypedDict

from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


# lets create state
class MyState(TypedDict):
    """This class represents the state of the graph
    """
    query: str
    result: str

# node function
def ask_llm(state: MyState):
    """This function represents the node function of the graph
    """
    
    project = os.getenv("GOOGLE_CLOUD_PROJECT")

    # create a chat model
    llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash-lite",
    vertexai = True,
    project = project
    )

    # get the response from the chat model
    PROMPT = state["query"]
    response = llm.invoke(PROMPT)
    print(response)

    # update the state with the response
   
    return {"result" : response}

# create a graph
graph = StateGraph(MyState)

# add nodes to the graph
graph.add_node("ask_llm", ask_llm)
# add edges to the graph
graph.add_edge(START, "ask_llm")
graph.add_edge("ask_llm", END)

# complete graph
compile_graph = graph.compile()
compile_graph


if __name__ == "__main__":
# execute the graph
    prompt = input("Enter your prompt: ")
    respose = compile_graph.invoke(
        MyState(query=prompt, result="")
    )
    print(respose)