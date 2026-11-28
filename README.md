
# AI Email Assistant Agent

An AI-powered email productivity application that helps users generate professional emails, suggest replies to incoming emails, and categorize emails using a locally running Large Language Model (LLM).

## Features

- **Generate Email:** Create professional emails from simple instructions.
- **Suggest Reply:** Generate polite and relevant replies to incoming emails.
- **Categorize Email:** Classify emails into Work, Personal, or Urgent.
- **Auto Detect:** Automatically identify the user's requested task.
- **Edit Drafts:** Edit generated email subjects and body content.
- **Save Drafts:** Save email drafts using SQLite.
- **Draft History:** View previously saved email drafts.
- **Local AI Processing:** Uses Ollama and Llama 3.2 to process requests locally.
- **Error Handling:** Handles empty inputs and AI processing errors.

## Technologies Used

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3.2
- SQLite

## Project Structure

```text
ai-email-assistant-agent/
│
├── app.py
├── agent.py
├── email_tools.py
├── prompts.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Prerequisites

Install the following before running the project:

1. Python 3.10 or later
2. Ollama
3. Llama 3.2 model
4. Visual Studio Code (recommended)

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd ai-email-assistant-agent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and Run Ollama

Download Ollama from:

https://ollama.com/

Download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running on your computer.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## How to Use

1. Open the AI Email Assistant application.
2. Select an action:
   - Auto Detect
   - Generate Email
   - Suggest Reply
   - Categorize Email
3. Enter an instruction or paste an incoming email.
4. Click **Generate with AI**.
5. Review the AI-generated result.
6. Edit the email if necessary.
7. Click **Save Draft** to save your email.
8. View saved drafts in the Draft History section.

## Architecture

```text
             User
               |
               v
        Streamlit Interface
               |
               v
           AI Agent
               |
               v
        Task Identification
               |
       +-------+-------+
       |       |       |
       v       v       v
    Generate  Reply  Categorize
      Email  Suggest   Email
       |       |       |
       +-------+-------+
               |
               v
        Ollama LLM
          Llama 3.2
               |
               v
        Generated Result
               |
               v
          SQLite Database
```

## Database

The application uses SQLite to store email drafts.

Each saved draft contains:

- Draft ID
- Email Subject
- Email Body
- Category
- Created Date and Time

The database file is automatically created when the application runs.

## Important Note

- AI-generated emails are saved as drafts only.
- The application does not automatically send emails.
- AI processing runs locally through Ollama.
- Ollama and the required model must be available on the computer running the application.

## Future Enhancements

- Gmail integration
- Email sending functionality with user authorization
- More email categories
- Email summarization
- Improved AI response validation
- User authentication

## Author

Developed as an **Agentic AI / Email Productivity** project.

---

**AI Email Assistant Agent** – Making email communication easier with AI.
