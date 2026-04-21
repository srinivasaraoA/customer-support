# 📄 research.md

# LangGraph AI Agent – Research & Analysis

## 🧭 Overview
This project demonstrates a **minimal LangGraph-based AI workflow** where a user query is processed through a single node that invokes an LLM (Google Gemini via Vertex AI) and returns a response.

---

## 🏗️ Architecture

```
User Input
   ↓
StateGraph (MyState)
   ↓
[ask_llm Node]
   ↓
LLM (Gemini Model)
   ↓
Response stored in state
   ↓
END
```

---

## 🧠 State Design

```python
class MyState(TypedDict):
    query: str
    result: str
```

### Explanation:
- `query` → Input from user
- `result` → Output from LLM

👉 This represents **short-term memory (graph state)**

---

## ⚙️ Node: ask_llm

### Purpose:
Handles interaction with the LLM

### Flow:
1. Load project from environment
2. Initialize Gemini model
3. Send user query
4. Receive response
5. Store result in state

```python
def ask_llm(state: MyState):
    project = os.getenv("GOOGLE_CLOUD_PROJECT")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        vertexai=True,
        project=project
    )

    PROMPT = state["query"]
    response = llm.invoke(PROMPT)

    return {"result": response}
```

---

## 🔄 Graph Construction

```python
graph = StateGraph(MyState)

graph.add_node("ask_llm", ask_llm)

graph.add_edge(START, "ask_llm")
graph.add_edge("ask_llm", END)

compile_graph = graph.compile()
```

### Explanation:
- Single-node linear workflow
- No branching or conditional logic

---

## ▶️ Execution Flow

```python
prompt = input("Enter your prompt: ")
respose = compile_graph.invoke(
    MyState(query=prompt, result="")
)
```

### Steps:
1. User enters prompt
2. Graph starts at START
3. Moves to `ask_llm`
4. LLM generates response
5. Result returned to user

---

## 🧠 Agentic AI Perspective

### Current Capability
- Single-step reasoning
- No tool usage
- No memory persistence
- No multi-agent collaboration

### Classification:
👉 This is a **basic LLM workflow**, not yet a full agentic system

---

## ⚠️ Limitations

- LLM initialized on every call (inefficient)
- No error handling
- No retry logic
- No long-term memory
- No structured prompt (SystemMessage missing)

---

## 🚀 Recommended Improvements

### 1. Reuse LLM Instance
Move LLM initialization outside node

---

### 2. Add System Prompt

```python
messages = [
    SystemMessage(content="You are a helpful assistant"),
    HumanMessage(content=state["query"])
]
response = llm.invoke(messages)
```

---

### 3. Add Error Handling

```python
try:
    response = llm.invoke(PROMPT)
except Exception as e:
    return {"result": str(e)}
```

---

### 4. Add Conditional Routing (Agentic Upgrade)

- Classifier node
- Router function
- Multiple nodes (FAQ, billing, etc.)

---

### 5. Add Memory Layer

- Store previous queries
- Personalize responses

---

## 🎯 Mapping to Customer Support AI

This graph can evolve into:

```
User Query
   ↓
Classifier Node
   ↓
Router
   ↓
[Billing Agent | Tech Agent | FAQ Agent]
   ↓
Response
```

---

## 🧠 Key Takeaways

- Demonstrates basic LangGraph pipeline
- Good starting point for agentic AI
- Needs multi-node expansion for real-world use

---

## ✅ Summary

| Feature | Status |
|--------|-------|
| State Management | ✅ |
| LLM Integration | ✅ |
| Multi-Agent | ❌ |
| Memory | ❌ |
| Routing | ❌ |

---

## 🚀 Next Steps

- Convert to multi-node agent system
- Add tool calling
- Integrate with ticketing system
- Add long-term memory

---

