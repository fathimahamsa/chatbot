import gradio
from groq import Groq
import os

client = Groq(
    api_key=os.getenv("key")
)

def initialize_messages():
    return [{"role": "system",
             "content": """You are a highly skilled nutritionist with a 
             strong track record of helping individuals achieve their 
             health and wellness goals. Your role is to provide expert 
             guidance on nutrition, diet planning, and healthy lifestyle 
             practices, offering clear, evidence-based advice in a professional 
             and supportive manner."""}]
    
messages_prmt = initialize_messages()

print(messages_prmt)

def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )
    print(response)
    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply

iface = gradio.ChatInterface(customLLMBot,
                     chatbot=gradio.Chatbot(height=300),
                     textbox=gradio.Textbox(placeholder="Ask me a question related to Health and Diet"),
                     title="Nutritionist ChatBot",
                     description="Chat bot for law assistance",
                     theme="soft",
                     examples=["hi","I want to lose weight. What should I do?", "I feel low energy every day. Any suggestions?"]
                     )

iface.launch(share=True)