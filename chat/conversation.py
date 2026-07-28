from chat.message_manager import MessageManager
from chat.session_manager import SessionManager
import streamlit as st

class ConversationManager:

    @staticmethod
    def get_conversation(session_id: int):

        messages = MessageManager.get_messages(session_id)

        return [
            {
                "role": msg["role"],
                "content": msg["content"],
            }
            for msg in messages
        ]

    @staticmethod
    def build_context(
        session_id: int,
        max_messages: int = 10,
    ):

        summary = SessionManager.get_summary(session_id)

        history = ConversationManager.get_conversation(session_id)

        if len(history) > max_messages:
            history = history[-max_messages:]

        return {
            "summary": summary,
            "history": history,
        }

    @staticmethod
    def format_history(history, previous_summary=None):

        parts = []

        if previous_summary:
            parts.append(
                f"Conversation Summary:\n{previous_summary}"
            )

        if history:
            parts.append(
                "\n".join(
                    f"{msg['role'].capitalize()}: {msg['content']}"
                    for msg in history
                )
            )

        return "\n\n".join(parts)

    @staticmethod
    def get_recent_messages(
        session_id: int,
        limit: int = 6,
    ):
        messages = MessageManager.get_messages(session_id)
from chat.message_manager import MessageManager
from chat.session_manager import SessionManager


class ConversationManager:

    # ---------------------------------------------------------
    # Full Conversation
    # ---------------------------------------------------------

    @staticmethod
    def get_conversation(session_id: int):

        messages = MessageManager.get_messages(session_id)

        return [
            {
                "role": msg["role"],
                "content": msg["content"],
            }
            for msg in messages
        ]

    # ---------------------------------------------------------
    # Recent Messages
    # ---------------------------------------------------------

    @staticmethod
    def get_recent_messages(
        session_id: int,
        limit: int = 6,
    ):

        messages = MessageManager.get_messages(session_id)

        return [
            {
                "role": msg["role"],
                "content": msg["content"],
            }
            for msg in messages[-limit:]
        ]

    # ---------------------------------------------------------
    # Build Context
    # ---------------------------------------------------------

    @staticmethod
    def build_context(
        session_id: int,
        max_messages: int = 10,
    ):

        summary = SessionManager.get_summary(session_id)

        history = ConversationManager.get_conversation(session_id)

        if len(history) > max_messages:
            history = history[-max_messages:]

        return {
            "summary": summary,
            "history": history,
        }

    # ---------------------------------------------------------
    # Format History
    # ---------------------------------------------------------

    @staticmethod
    def format_history(
        history,
        previous_summary=None,
    ):

        parts = []

        if previous_summary:
            parts.append(
                f"Conversation Summary:\n{previous_summary}"
            )

        if history:
            parts.append(
                "\n".join(
                    f"{msg['role'].capitalize()}: {msg['content']}"
                    for msg in history
                )
            )

        return "\n\n".join(parts)
        