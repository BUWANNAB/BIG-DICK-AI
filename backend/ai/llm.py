from openai import OpenAI
import os


client = OpenAI(
    api_key="sk-    YOUR_API_KEY",
    base_url="https://api.deepseek.com"
)



def chat_with_ai(messages):

    response = client.chat.completions.create(

        model="deepseek-chat",

        messages=messages,

        temperature=0.7

    )


    return response.choices[0].message.content