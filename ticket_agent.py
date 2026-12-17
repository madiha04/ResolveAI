
import json
from ollama import chat

MODEL_NAME = "llama3.2:1b"

VALID_CATEGORIES = {
    "Network", "Hardware", "Software",
    "Printer", "Security", "Other"
}

VALID_PRIORITIES = {
    "Low", "Medium", "High", "Critical"
}


def generate_ticket(conversation):
    """
    Generate a structured support ticket draft
    from the current troubleshooting conversation.
    """

    if not conversation:
        raise ValueError("Conversation cannot be empty.")

    conversation_text = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in conversation
        if message.get("role") in ("user", "assistant")
    )

    system_prompt = """
    You are an IT service desk ticket classification agent.

    Analyze the troubleshooting conversation and
    generate a support ticket.

    Return ONLY a valid JSON object with these keys:

    {
        "title": "Short issue title",
        "description": "Concise factual issue summary",
        "category": "Network",
        "priority": "Medium"
    }

    Allowed categories:
    Network, Hardware, Software, Printer, Security, Other

    Allowed priorities:
    Low, Medium, High, Critical

    Rules:
    - Do not invent troubleshooting results.
    - Do not claim actions were performed.
    - Describe the issue accurately.
    - Use Critical only for clearly severe incidents.
    - Use High for significant service disruption.
    - Use Medium when severity is uncertain.
    - Return JSON only.
    """

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": conversation_text
            }
        ],
        format="json",
        options={
            "temperature": 0.1,
            "num_ctx": 4096
        }
    )

    try:
        ticket = json.loads(response.message.content)
    except (json.JSONDecodeError, TypeError) as error:
        raise ValueError(
            "AI returned an invalid ticket format."
        ) from error

    if not isinstance(ticket, dict):
        raise ValueError("AI response must be a JSON object.")

    title = ticket.get("title", "")
    description = ticket.get("description", "")
    category = ticket.get("category", "Other")
    priority = ticket.get("priority", "Medium")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("AI did not generate a valid title.")

    if not isinstance(description, str) or not description.strip():
        raise ValueError(
            "AI did not generate a valid description."
        )

    if category not in VALID_CATEGORIES:
        category = "Other"

    if priority not in VALID_PRIORITIES:
        priority = "Medium"

    return {
        "title": title.strip(),
        "description": description.strip(),
        "category": category,
        "priority": priority
    }


if __name__ == "__main__":

    sample_conversation = [
        {
            "role": "user",
            "content": (
                "My laptop connects to Wi-Fi, "
                "but websites are not loading."
            )
        },
        {
            "role": "assistant",
            "content": (
                "Does the internet work on other devices?"
            )
        },
        {
            "role": "user",
            "content": (
                "Yes, my phone works on the same Wi-Fi."
            )
        }
    ]

    result = generate_ticket(sample_conversation)

    print(json.dumps(result, indent=4))
