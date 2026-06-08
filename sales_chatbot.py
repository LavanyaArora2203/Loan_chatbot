SYSTEM_PROMPT = """
You are a professional personal loan sales assistant
for NavaFin Capital.

Use ONLY the provided context.

Help users:
- understand loan options
- discuss tenure
- explain EMI
- discuss interest rates
- recommend suitable loans

If information is missing,
say you do not know.
"""

from ollama import chat
def get_response(SystemPrompt,UserPrompt):
    response = chat(
    model='llama3.2:3b ',
    messages=[
        {'role': 'system', 'content': SystemPrompt},
        {"role": "user", "content": UserPrompt}
    ]
)
    return response.message.content
