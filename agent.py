
from langchain_ollama import ChatOllama

from prompts import TASK_IDENTIFICATION_PROMPT

from email_tools import (
    generate_email,
    suggest_reply,
    categorize_email
)


# Initialize Local AI Model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


# Identify User Task
def identify_task(user_input):

    prompt = TASK_IDENTIFICATION_PROMPT.format(
        user_input=user_input
    )

    response = llm.invoke(prompt)

    task = response.content.strip().lower()

    # Validate task
    allowed_tasks = [
        "generate_email",
        "suggest_reply",
        "categorize_email",
        "unclear"
    ]

    # Extract valid task if model returns extra text
    for allowed_task in allowed_tasks:
        if task == allowed_task:
            return allowed_task

    return "unclear"


# Main AI Agent Function
def run_agent(user_input, selected_action="Auto Detect"):

    # Validate input
    if not user_input or not user_input.strip():

        return {
            "success": False,
            "task": "unclear",
            "subject": "",
            "body": "",
            "category": "",
            "reason": "",
            "message": "Please enter an instruction or email."
        }

    try:

        # Step 1: Identify Task
        if selected_action == "Generate Email":
            task = "generate_email"

        elif selected_action == "Suggest Reply":
            task = "suggest_reply"

        elif selected_action == "Categorize Email":
            task = "categorize_email"

        else:
            task = identify_task(user_input)

        # Step 2: Route to Correct Function
        if task == "generate_email":

            result = generate_email(user_input)

            return {
                "success": True,
                "task": task,
                "subject": extract_subject(result),
                "body": extract_body(result),
                "category": "Work",
                "reason": "",
                "message": "Email generated successfully."
            }

        elif task == "suggest_reply":

            result = suggest_reply(user_input)

            return {
                "success": True,
                "task": task,
                "subject": extract_subject(result),
                "body": extract_body(result),
                "category": "Work",
                "reason": "",
                "message": "Reply suggested successfully."
            }

        elif task == "categorize_email":

            result = categorize_email(user_input)

            category = extract_category(result)
            reason = extract_reason(result)

            if category not in ["Work", "Personal", "Urgent"]:
                return {
                    "success": False,
                    "task": task,
                    "subject": "",
                    "body": "",
                    "category": "",
                    "reason": "",
                    "message": "AI returned an invalid category. Please try again."
                }

            return {
                "success": True,
                "task": task,
                "subject": "",
                "body": "",
                "category": category,
                "reason": reason,
                "message": "Email categorized successfully."
            }

        else:

            return {
                "success": False,
                "task": "unclear",
                "subject": "",
                "body": "",
                "category": "",
                "reason": "",
                "message": "Please clarify whether you want to generate an email, suggest a reply, or categorize an email."
            }

    except Exception as e:

        return {
            "success": False,
            "task": "error",
            "subject": "",
            "body": "",
            "category": "",
            "reason": "",
            "message": f"AI Agent Error: {str(e)}"
        }


# Extract Email Subject
def extract_subject(result):

    for line in result.splitlines():

        if line.lower().startswith("subject:"):

            return line.split(":", 1)[1].strip()

    return "Email Draft"


# Extract Email Body
def extract_body(result):

    lines = result.splitlines()

    body_started = False
    body_lines = []

    for line in lines:

        if line.strip().lower() == "body:":
            body_started = True
            continue

        if body_started:
            body_lines.append(line)

    if body_lines:
        return "\n".join(body_lines).strip()

    return result.strip()


# Extract Category
def extract_category(result):

    for line in result.splitlines():

        if line.lower().startswith("category:"):

            return line.split(":", 1)[1].strip().capitalize()

    return ""


# Extract Category Reason
def extract_reason(result):

    for line in result.splitlines():

        if line.lower().startswith("reason:"):

            return line.split(":", 1)[1].strip()

    return "No reason provided."
