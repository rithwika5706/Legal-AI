from chat.database import initialize_database
from chat.session_manager import SessionManager

initialize_database()

session_id = SessionManager.create_session(
    "Landlord Dispute"
)

print(session_id)

sessions = SessionManager.get_all_sessions()

for session in sessions:
    print(dict(session))