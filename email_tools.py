
from langchain_ollama import ChatOllama
from prompts import (
    GENERATE_EMAIL_PROMPT,
    REPLY_EMAIL_PROMPT,
    CATEGORIZE_EMAIL_PROMPT
)

# Connect to local Ollama model
llm = ChatOllama(
    model="llama3.2",
    temperature=0.7
)


# 1. Generate New Email
def generate_email(user_input):

    prompt = GENERATE_EMAIL_PROMPT.format(
        user_input=user_input
    )

    response = llm.invoke(prompt)

    result = response.content

    return result


# 2. Suggest Email Reply
def suggest_reply(user_input):

    prompt = REPLY_EMAIL_PROMPT.format(
        user_input=user_input
    )

    response = llm.invoke(prompt)

    result = response.content

    return result


# 3. Categorize Email
def categorize_email(user_input):

    prompt = CATEGORIZE_EMAIL_PROMPT.format(
        user_input=user_input
    )

    response = llm.invoke(prompt)

    result = response.content

    return result
