#!pip install -q langchain_groq langgraph typing_extensions gradio

 # pip install langchain langgraph langsmith langchain_groq langchain_community

from langchain_groq import ChatGroq
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
import gradio as gr

# --- LLM Setup ---
llm = ChatGroq(
    groq_api_key="your_groq_api_key",
    model_name="llama-3.1-8b-instant"
)

# --- State Definition ---
class State(TypedDict):
    messages: Annotated[list, add_messages]
    sentiment: str

# --- Workflow Functions ---
def preprocess(state:State) ->State:
   cleaned = state['messages'][-1].content.strip()
   state['messages'][-1].content = cleaned
   return state

def analyze_sentiment(state: State) -> State:
    msg = state["messages"][-1].content
    resp = llm.invoke([("user", f"Classify sentiment: positive, negative, or neutral.\n{msg}")])
    t = resp.content.lower()
    state["sentiment"] = "positive" if "positive" in t else "negative" if "negative" in t else "neutral"
    return state

def chatbot(state: State) -> State:
    return {"messages": llm.invoke(state["messages"])}

# --- LangGraph Build ---
builder = StateGraph(State)
for name, fn in [("preprocess", preprocess), ("analyze_sentiment", analyze_sentiment), ("chatbot", chatbot)]:
    builder.add_node(name, fn)
builder.add_edge(START, "preprocess")
builder.add_edge("preprocess", "analyze_sentiment")
builder.add_edge("analyze_sentiment", "chatbot")
builder.add_edge("chatbot", END)
graph = builder.compile()

# --- Chat Handler ---
def chat_with_bot(msg, history):
    s = graph.invoke({"messages": ("user", msg)})
    reply, sentiment = s["messages"][-1].content, s["sentiment"]
    icon = {"positive": "😊", "negative": "😞", "neutral": "😐"}[sentiment]
    history.append((f"You: {msg}", f"Bot: {reply}\n\nSentiment → {icon} {sentiment.title()}"))
    return history, ""

# --- Gradio Interface ---
with gr.Blocks(theme=gr.themes.Soft(primary_hue="indigo")) as demo:
    gr.Markdown(
        "<h3 style='text-align:center;'>🤖 LangGraph + Groq Chatbot</h3>"
        "<p style='text-align:center; font-size:13px;'>Smart Sentiment Analysis powered by <b>Groq LLM</b></p>"
    )

    clear_btn = gr.Button("🧹 Clear", variant="secondary", scale=0)
    chatbot_ui = gr.Chatbot(
        height=420,
        bubble_full_width=False,
        autoscroll=True,
        avatar_images=(
            "https://cdn-icons-png.flaticon.com/512/194/194938.png",
            "https://cdn-icons-png.flaticon.com/512/4712/4712109.png",
        ),
    )
    user_msg = gr.Textbox(placeholder="Type your message and press Enter...", lines=1, label="Your Message")
    send_btn = gr.Button("Send 🚀", variant="primary")

    # Events
    user_msg.submit(chat_with_bot, [user_msg, chatbot_ui], [chatbot_ui, user_msg])
    send_btn.click(chat_with_bot, [user_msg, chatbot_ui], [chatbot_ui, user_msg])
    clear_btn.click(lambda: None, None, chatbot_ui, queue=False)

demo.launch(share=True)
