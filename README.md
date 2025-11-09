🤖 LangGraph + Groq Chatbot – Smart Sentiment Analysis App

An AI chatbot powered by LangGraph and Groq LLM that analyzes sentiment in real-time while chatting with users.

🌟 Overview

This project combines LangGraph, Groq API, and Gradio to build a conversational AI with sentiment detection.
It not only responds intelligently but also classifies each user message as positive 😊, negative 😞, or neutral 😐.

🎯 Key Features
Feature	Description
💬 Conversational AI	Chat in real time with Groq-powered responses
🧠 Sentiment Analysis	Detects tone of each message (Positive, Negative, Neutral)
⚙️ LangGraph Workflow	Modular flow: preprocess → analyze → respond
🚀 Fast Response	Uses Groq’s Llama 3.1-8B model for instant replies
🎨 Modern UI	Built with Gradio’s elegant chat interface
🧩 Tech Stack
Component	Technology
💬 Language Model	Groq Llama 3.1 (via langchain_groq)
🧠 Framework	LangGraph
🌐 Interface	Gradio
🧰 Language	Python
🔎 Logic	Preprocessing + Sentiment Classification + Chat Response
⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/yourusername/langgraph-groq-chatbot.git
cd langgraph-groq-chatbot

2️⃣ Install Dependencies
pip install -q langchain_groq langgraph typing_extensions gradio

3️⃣ Add Your Groq API Key

Replace the placeholder in the code:

llm = ChatGroq(
    groq_api_key="your_groq_api_key",
    model_name="llama-3.1-8b-instant"
)


You can get your API key from Groq Console
.

4️⃣ Run the App
python app.py


Gradio will provide a local and shareable link (e.g., https://xxxxx.gradio.live)

💡 How It Works

User Message → Preprocessing

Cleans and formats the latest message.

Sentiment Analysis

Classifies message as positive, negative, or neutral using Groq LLM.

Chat Response Generation

Responds contextually to the user message.

Visualization

Displays chat bubbles and sentiment emoji in a friendly Gradio UI.

🖥️ Example Interaction

You: I’m so happy with this new project!
Bot: That’s great to hear! Keep up the good work!
Sentiment → 😊 Positive

You: I think this isn’t working well.
Bot: I’m sorry to hear that! Let’s try to fix it together.
Sentiment → 😞 Negative

🔮 Future Improvements

Multi-language sentiment detection

Memory-based contextual chat

Export chat history

Custom user avatars

🙌 Credits

LangGraph – for modular AI workflow building

Groq API – for ultra-fast LLM inference

Gradio – for interactive and beautiful UI

Llama 3.1 (Groq) – for natural, human-like conversations

🏁 Conclusion

The LangGraph + Groq Chatbot shows how modern LLMs can be combined with workflow-based logic to create smarter, emotion-aware chatbots.
It’s a perfect base for projects in AI assistants, NLP applications, and real-time sentiment-aware systems.

👩‍💻 Developed by: Sandhya Gunti
🧠 Tech: Python | LangGraph | Groq | Gradio | Llama 3.1
🚀 Focus: Conversational AI • Workflow Graphs • Sentiment Intelligence
