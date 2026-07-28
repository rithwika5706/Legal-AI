from pathlib import Path

import streamlit as st

from chat.database import initialize_database
from chat.session_manager import SessionManager
from chat.message_manager import MessageManager
from chat.conversation import ConversationManager
from chat.ui import sidebar
from chat.summarizer import ConversationSummarizer
from crews.summary_crew import SummaryCrew
from services.document_service import DocumentService
from services.legal_pipeline import LegalPipeline

# ------------------------------------------------------------
# Database Initialization
# ------------------------------------------------------------

initialize_database()

# ------------------------------------------------------------
# Session Initialization
# ------------------------------------------------------------

if "current_session" not in st.session_state:

    st.session_state.current_session = SessionManager.create_session(
        "New Conversation"
    )

if "context" not in st.session_state:
    st.session_state.context = None

# ------------------------------------------------------------
# Streamlit Configuration
# ------------------------------------------------------------

st.set_page_config(
    page_title="Legal AI Assistant",
    page_icon="⚖️",
    layout="wide",
)

# ------------------------------------------------------------
# Sidebar
# ------------------------------------------------------------

sidebar()

# ------------------------------------------------------------
# Header
# ------------------------------------------------------------

st.title("⚖️ Legal AI Assistant")

st.caption(
    "AI-powered Legal Analysis using Multi-Agent Architecture"
)

st.divider()

# ------------------------------------------------------------
# Sidebar Documents
# ------------------------------------------------------------

st.sidebar.subheader("📂 Uploaded Documents")

documents = DocumentService.get_documents(
    st.session_state.current_session
)

if documents:

    for doc in documents:

        st.sidebar.write(f"📄 {doc['filename']}")

else:

    st.sidebar.caption("No documents uploaded.")

# ------------------------------------------------------------
# Upload Documents
# ------------------------------------------------------------

uploaded_files = st.sidebar.file_uploader(
    "Upload Supporting Documents",
    accept_multiple_files=True,
    type=[
        "pdf",
        "docx",
        "txt",
        "png",
        "jpg",
        "jpeg",
    ],
)

# ------------------------------------------------------------
# Previous Chat History
# ------------------------------------------------------------

messages = MessageManager.get_messages(
    st.session_state.current_session
)

for message in messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ------------------------------------------------------------
# Chat Input
# ------------------------------------------------------------

user_prompt = st.chat_input(
    "Describe your legal issue..."
)

if user_prompt:

    # Display immediately

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Save user message

    MessageManager.add_message(
        session_id=st.session_state.current_session,
        role="user",
        content=user_prompt,
    )

    # Rename first chat automatically

    messages = MessageManager.get_messages(
        st.session_state.current_session
    )

    if len(messages) == 1:

        SessionManager.rename_session(
            st.session_state.current_session,
            user_prompt[:40]
        )

    # Conversation Memory

    previous_summary = SessionManager.get_summary(
        st.session_state.current_session
    )

    recent_messages = ConversationManager.get_recent_messages(
        st.session_state.current_session,
        limit=6,
    )

    formatted_history = ConversationManager.format_history(
        recent_messages,
        previous_summary
    )

    # Save uploaded files permanently

    if uploaded_files:

        DocumentService.save_documents(
            st.session_state.current_session,
            uploaded_files
        )

    # Load all documents associated with this chat

    documents = DocumentService.load_documents(
        st.session_state.current_session
    )

    metadata = {
        "total_files": len(documents),
        "total_pages": len(documents),
    }

    # Progress UI

    progress = st.progress(0)

    status = st.empty()

    def update_progress(message, value):

        status.info(message)

        progress.progress(value)

    # ------------------------------------------------------------
    # Run Legal AI Pipeline
    # ------------------------------------------------------------

    try:

        with st.status(
            "⚖️ Analyzing your legal case...",
            expanded=True
        ) as pipeline_status:

            pipeline_status.write("📂 Loading uploaded documents...")

            context = LegalPipeline.run(
                prompt=user_prompt,
                documents=documents,
                metadata=metadata,
                history=recent_messages,
                progress_callback=update_progress,
            )

            # ----------------------------------------------------
            # Update Conversation Summary
            # ----------------------------------------------------

            summary_crew = SummaryCrew()

            summary_result = summary_crew.run(
                previous_summary=previous_summary,
                recent_messages=formatted_history,
                final_answer=context.final_response,
            )

            SessionManager.update_summary(
                st.session_state.current_session,
                summary_result.model_dump_json(indent=2),
            )

        # ------------------------------------------------------------
        # Save Assistant Response
        # ------------------------------------------------------------

        if context.final_response:

            MessageManager.add_message(
                session_id=st.session_state.current_session,
                role="assistant",
                content=context.final_response,
            )

        st.session_state.context = context

        # ------------------------------------------------------------
        # Display Assistant Response
        # ------------------------------------------------------------

        with st.chat_message("assistant"):

            if context.final_response:

                st.markdown(context.final_response)

            else:

                st.warning(
                    "No verified response was generated."
                )

        st.divider()

        # ------------------------------------------------------------
        # Detailed Analysis
        # ------------------------------------------------------------

        st.subheader("📚 Detailed Analysis")

        with st.expander(
            "📄 Case Summary",
            expanded=False
        ):

            if getattr(context, "analysis", None):

                if hasattr(context.analysis, "summary"):

                    st.write(context.analysis.summary)

                else:

                    st.write(context.analysis)

        with st.expander(
            "⚖️ Legal Domain"
        ):

            if getattr(context, "classification", None):

                if hasattr(
                    context.classification,
                    "primary_domain"
                ):

                    st.write(
                        context.classification.primary_domain
                    )

                else:

                    st.write(
                        context.classification
                    )

        with st.expander(
            "❓ Missing Information"
        ):

            if getattr(
                context,
                "missing_information",
                None,
            ):

                if hasattr(
                    context.missing_information,
                    "model_dump",
                ):

                    st.json(
                        context.missing_information.model_dump()
                    )

                else:

                    st.write(
                        context.missing_information
                    )

        with st.expander(
            "📚 Legal Research"
        ):

            if getattr(
                context,
                "research_result",
                None,
            ):

                if hasattr(
                    context.research_result,
                    "summary",
                ):

                    st.write(
                        context.research_result.summary
                    )

                else:

                    st.write(
                        context.research_result
                    )

        # ------------------------------------------------------------
        # Relevant Precedents
        # ------------------------------------------------------------

        with st.expander(
            "🏛️ Relevant Precedents"
        ):

            if getattr(
                context,
                "precedent_result",
                None,
            ):

                precedents = getattr(
                    context.precedent_result,
                    "precedents",
                    [],
                )

                if precedents:

                    for precedent in precedents:

                        st.markdown(
                            f"### {precedent.title}"
                        )

                        st.write(
                            f"**Citation:** {precedent.citation}"
                        )

                        st.write(
                            f"**Court:** {precedent.court}"
                        )

                        st.write(
                            f"**Year:** {precedent.year}"
                        )

                        st.write(
                            f"**Legal Principle:** "
                            f"{precedent.legal_principle}"
                        )

                        st.write(
                            f"**Summary:** "
                            f"{precedent.summary}"
                        )

                        st.divider()

                else:

                    st.info(
                        "No relevant precedents found."
                    )

        # ------------------------------------------------------------
        # Legal Reasoning
        # ------------------------------------------------------------

        with st.expander(
            "🧠 Legal Reasoning"
        ):

            if getattr(
                context,
                "reasoning_result",
                None,
            ):

                reasoning = context.reasoning_result

                if hasattr(
                    reasoning,
                    "reasoning",
                ):

                    st.write(
                        reasoning.reasoning
                    )

                else:

                    st.write(reasoning)

        # ------------------------------------------------------------
        # Draft
        # ------------------------------------------------------------

        with st.expander(
            "📝 Draft"
        ):

            if getattr(
                context,
                "draft_result",
                None,
            ):

                draft = context.draft_result

                if hasattr(
                    draft,
                    "draft_text",
                ):

                    st.write(
                        draft.draft_text
                    )

                elif hasattr(
                    draft,
                    "document",
                ):

                    st.write(
                        draft.document
                    )

                else:

                    st.write(draft)

        # ------------------------------------------------------------
        # Verification
        # ------------------------------------------------------------

        with st.expander(
            "✅ Verification"
        ):

            if getattr(
                context,
                "verification_result",
                None,
            ):

                verification = context.verification_result

                if hasattr(
                    verification,
                    "model_dump",
                ):

                    st.json(
                        verification.model_dump()
                    )

                else:

                    st.write(
                        verification
                    )

        with st.expander("⚡ Pipeline Execution Metrics"):

            if context.execution_metrics:

                for metric in context.execution_metrics:

                    col1, col2, col3 = st.columns([3, 2, 1])

                    with col1:
                        st.write(metric.agent)

                    with col2:
                        st.write(f"{metric.duration:.2f} sec")

                    with col3:

                        if metric.success:
                            st.success("✓")
                        else:
                            st.error("✗")

        # ------------------------------------------------------------
        # Download Final Response
        # ------------------------------------------------------------

        if context.final_response:

            st.download_button(
                label="📥 Download Final Response",
                data=context.final_response,
                file_name="legal_response.txt",
                mime="text/plain",
                use_container_width=True,
            )

        progress.empty()
        status.empty()

        if getattr(context, 'research_result', None) and getattr(context.research_result, 'citations', None):

            st.divider()

            st.subheader("📚 Legal References")

            for citation in context.research_result.citations:

                st.markdown(
                    f"""
        **{citation.title}**

        Source: {citation.source}

        Section: {citation.section}

        Page: {citation.page}

        Reason:
        {citation.relevance}
        """
                )

    # ------------------------------------------------------------
    # Error Handling
    # ------------------------------------------------------------

    except Exception as e:

        progress.empty()
        status.empty()

        st.error(
            "An unexpected error occurred while "
            "processing your legal request."
        )

        with st.expander(
            "Show Error Details"
        ):
            st.exception(e)
