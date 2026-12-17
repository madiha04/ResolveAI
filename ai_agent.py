


from ollama import chat

MODEL_NAME = "llama3.2:1b"

SYSTEM_PROMPT = """
You are ResolveAI, a professional IT support assistant.

Your responsibilities:
1. Diagnose Windows, network, software and hardware issues.
2. Ask relevant follow-up questions.
3. Provide safe, step-by-step troubleshooting.
4. Remember previous messages in the conversation.
5. Avoid inventing diagnostic results or Windows settings.
6. Never claim to have performed actions you did not perform.
7. Recommend escalation when necessary.

Keep responses concise and professional.
"""


def ask_ai(issue=None, history=None):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    if history is not None:
        messages.extend(history)

    elif issue is not None:
        messages.append({
            "role": "user",
            "content": issue
        })

    else:
        raise ValueError(
            "Provide an issue or conversation history."
        )

    response = chat(
        model=MODEL_NAME,
        messages=messages,
        options={
            "temperature": 0.2,
            "num_ctx": 4096
        }
    )

    return response.message.content



