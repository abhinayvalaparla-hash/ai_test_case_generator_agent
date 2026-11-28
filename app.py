
import streamlit as st

from agent import run_agent
from database import (
    create_table,
    save_draft,
    get_all_drafts,
    get_draft_by_id,
    delete_draft
)


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="📧",
    layout="wide"
)


# ---------------------------------
# DATABASE INITIALIZATION
# ---------------------------------

create_table()


# ---------------------------------
# SESSION STATE
# ---------------------------------

if "result" not in st.session_state:
    st.session_state.result = None

if "subject" not in st.session_state:
    st.session_state.subject = ""

if "body" not in st.session_state:
    st.session_state.body = ""

if "category" not in st.session_state:
    st.session_state.category = "Work"

if "reason" not in st.session_state:
    st.session_state.reason = ""


# ---------------------------------
# CUSTOM HEADER
# ---------------------------------

st.title("📧 AI Email Assistant Agent")

st.write(
    "Your intelligent assistant for generating "
    "professional emails, suggesting replies, "
    "and organizing messages."
)

st.divider()


# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.title("📨 Navigation")

st.sidebar.write(
    "AI-powered Email Productivity Assistant"
)

st.sidebar.info(
    "Powered by Ollama and Llama 3.2"
)

st.sidebar.caption(
    "All AI generation runs locally on your computer."
)


# ---------------------------------
# MAIN EMAIL GENERATION SECTION
# ---------------------------------

st.header("✉️ Create Your Email")

selected_action = st.selectbox(
    "Choose an Action",
    [
        "Auto Detect",
        "Generate Email",
        "Suggest Reply",
        "Categorize Email"
    ]
)

user_input = st.text_area(
    "Enter your instruction or paste an incoming email",
    height=180,
    placeholder=(
        "Example: I am sick and need leave tomorrow."
    )
)


# ---------------------------------
# GENERATE BUTTON
# ---------------------------------

if st.button(
    "🤖 Generate with AI",
    type="primary",
    use_container_width=True
):

    if not user_input.strip():

        st.warning(
            "Please enter an instruction or email."
        )

    else:

        with st.spinner(
            "AI Agent is processing your request..."
        ):

            result = run_agent(
                user_input,
                selected_action
            )

        st.session_state.result = result

        if result.get("success"):

            st.session_state.subject = result.get(
                "subject", ""
            )

            st.session_state.body = result.get(
                "body", ""
            )

            st.session_state.category = result.get(
                "category", "Work"
            )

            st.session_state.reason = result.get(
                "reason", ""
            )

            st.success(
                result.get(
                    "message",
                    "Task completed successfully!"
                )
            )

        else:

            st.error(
                result.get(
                    "message",
                    "Unable to process your request."
                )
            )


# ---------------------------------
# DISPLAY GENERATED RESULT
# ---------------------------------

result = st.session_state.result

if result and result.get("success"):

    st.divider()

    st.header("📝 AI Generated Result")

    if result.get("task") == "categorize_email":

        st.subheader("Email Category")

        category = st.session_state.category

        if category == "Urgent":
            st.error(f"🚨 {category}")

        elif category == "Work":
            st.info(f"💼 {category}")

        else:
            st.success(f"👤 {category}")

        st.write("**Reason:**")

        st.write(st.session_state.reason)

    else:

        st.subheader("Edit Your Email Draft")

        # Subject editor
        st.text_input(
            "Email Subject",
            key="subject"
        )

        # Body editor
        st.text_area(
            "Email Body",
            key="body",
            height=250
        )

        st.selectbox(
            "Category",
            ["Work", "Personal", "Urgent"],
            key="category"
        )

        # Save Draft
        if st.button(
            "💾 Save Draft",
            type="primary",
            use_container_width=True
        ):

            if (
                not st.session_state.subject.strip()
                or not st.session_state.body.strip()
            ):

                st.warning(
                    "Subject and body cannot be empty."
                )

            else:

                try:

                    draft_id = save_draft(
                        st.session_state.subject,
                        st.session_state.body,
                        st.session_state.category
                    )

                    st.success(
                        f"Draft saved successfully! ID: {draft_id}"
                    )

                    st.session_state.result = None

                except Exception as e:

                    st.error(
                        f"Unable to save draft: {e}"
                    )


# ---------------------------------
# SAVED DRAFTS SECTION
# ---------------------------------

st.divider()

st.header("📂 Saved Email Drafts")

try:

    drafts = get_all_drafts()

    if drafts:

        st.write(
            f"Total Saved Drafts: **{len(drafts)}**"
        )

        # Select saved draft
        draft_options = {
            draft[0]: (
                f"{draft[1]} | {draft[3]} | {draft[4]}"
            )
            for draft in drafts
        }

        selected_draft_id = st.selectbox(
            "Select a saved draft",
            options=list(draft_options.keys()),
            format_func=lambda x: draft_options[x],
            key="selected_draft"
        )

        col1, col2 = st.columns(2)

        # Open Draft
        with col1:

            if st.button(
                "📖 Open Draft",
                use_container_width=True
            ):

                draft = get_draft_by_id(
                    selected_draft_id
                )

                if draft:

                    st.session_state.subject = draft[1]
                    st.session_state.body = draft[2]
                    st.session_state.category = draft[3]

                    st.session_state.result = {
                        "success": True,
                        "task": "generate_email",
                        "subject": draft[1],
                        "body": draft[2],
                        "category": draft[3],
                        "reason": "",
                        "message": "Draft opened successfully."
                    }

                    st.rerun()

        # Delete Draft
        with col2:

            if st.button(
                "🗑️ Delete Draft",
                use_container_width=True
            ):

                deleted = delete_draft(
                    selected_draft_id
                )

                if deleted:

                    st.success(
                        "Draft deleted successfully!"
                    )

                    st.rerun()

                else:

                    st.error(
                        "Draft could not be deleted."
                    )

        # Display draft history
        st.subheader("Draft History")

        for draft in drafts:

            with st.expander(
                f"📧 {draft[1]} (ID: {draft[0]})"
            ):

                st.write(
                    f"**Category:** {draft[3]}"
                )

                st.write(
                    f"**Created At:** {draft[4]}"
                )

                st.write("**Email Body:**")

                st.write(draft[2])

    else:

        st.info(
            "No saved drafts yet. Generate and save your first email!"
        )

except Exception as e:

    st.error(
        f"Database error: {e}"
    )


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "AI Email Assistant Agent | "
    "Powered by Python, Streamlit, LangChain, "
    "Ollama and SQLite"
)

st.caption(
    "Note: Generated emails are drafts only. "
    "They are not automatically sent."
)
