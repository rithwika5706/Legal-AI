import streamlit as st

from chat.session_manager import SessionManager


def sidebar():

    st.sidebar.title("💬 Chats")

    if st.sidebar.button(
        "➕ New Chat",
        use_container_width=True,
    ):

        session_id = SessionManager.create_session(
            "New Conversation"
        )

        st.session_state.current_session = session_id

        st.rerun()

    st.sidebar.divider()

    sessions = SessionManager.get_all_sessions()

    if not sessions:
        st.sidebar.info("No conversations yet.")
        return

    for session in sessions:

        title = session["title"] or "Untitled Chat"

        if st.sidebar.button(
            title,
            key=f"session_{session['id']}",
            use_container_width=True,
        ):

            st.session_state.current_session = session["id"]

            st.rerun()