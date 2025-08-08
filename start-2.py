'''
import ollama 


res = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": "why is the sky blue?"}
    ]
    , stream=True
)

for chunk in res:
    print(chunk["message"]["content"], end="", flush=True) 
'''

modelfile = """
FROM llama3.2
SYSTEM You are very smart assistant who knows everything about oceans.
PARAMETER temperature 0.1
"""

ollama.create(model="knowitall", modelfile=modelfile)

res = ollama.generate(model="knowitall", prompt="why is the ocean blue?")
print(res["response"])