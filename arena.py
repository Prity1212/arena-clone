def battle(prompt):
    msgs = [{"role": "user", "content": prompt}]
    # Model A — Llama on Groq
    a = groq_client.chat.completions.create(model="llama-3.3-70b-versatile", messages=msgs)
    # Model B — llama-3.1-8b-instant  on Groq (same code, different brain!)
    b = groq_client.chat.completions.create(model="llama-3.1-8b-instant", messages=msgs)
    return a.choices[0].message.content, b.choices[0].message.content
# …now we wrap this in Gradio with two columns + thumbs up/down 👇