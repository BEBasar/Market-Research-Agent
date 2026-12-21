import ollama

response = ollama.chat(
    model="qwen2.5:7b",
    messages=[
        {
            "role": "user",
            "content": "What are the main competitors of Apple?"
        }
    ]
)

print(response.message.content)
