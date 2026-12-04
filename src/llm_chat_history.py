# Does the model remember what you told it a moment ago? Only if we send the chat history again.
# run from the repo root:  python src/llm_chat_history.py
from llm_client import get_client

client, MODEL = get_client()


def ask(messages):
    response = client.chat.completions.create(model=MODEL, messages=messages)
    return response.choices[0].message.content


# call 1: introduce ourselves
first = [{"role": "user", "content": "Hi! My name is Ana and I work on churn models at a telecom company."}]
reply = ask(first)
print("CALL 1  (we say our name)\n ", reply, "\n")

# call 2: a brand-new call that only contains the question
print("CALL 2  (new call, question only)\n ", ask([{"role": "user", "content": "What's my name, and what do I work on?"}]), "\n")

# call 3: the same question, but we send the whole conversation again
history = first + [
    {"role": "assistant", "content": reply},
    {"role": "user", "content": "What's my name, and what do I work on?"},
]
print("CALL 3  (we resend the conversation)\n ", ask(history))
