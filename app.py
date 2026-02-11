import streamlit as st
import sqlite3
from database import init_db, DB_NAME
import hashlib

# Page config
st.set_page_config(page_title="AI HR Recruitment System", page_icon="🤖", layout="wide")

# Initialize DB
init_db()

def check_password():
    """Returns `True` if the user had the correct password."""

    def password_entered():
        """Checks whether a password entered by the user is correct."""
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (st.session_state["username"], st.session_state["password"]))
        user = c.fetchone()
        conn.close()
        
        if user:
            st.session_state["password_correct"] = True
            st.session_state["user_role"] = user[3] # role
            del st.session_state["password"]  # don't store password
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        # First run, show input for password.
        st.text_input("Username", key="username")
        st.text_input("Password", type="password", on_change=password_entered, key="password")
        return False
    elif not st.session_state["password_correct"]:
        # Password not correct, show input + error.
        st.text_input("Username", key="username")
        st.text_input("Password", type="password", on_change=password_entered, key="password")
        st.error("😕 User not known or password incorrect")
        return False
    else:
        # Password correct.
        return True

def main():
    st.title("🤖 AI HR Recruitment System")
    
    # Sidebar for navigation/role selection
    with st.sidebar:
        st.header("Role Selection")
        user_type = st.radio("Select User Type", ["Candidate", "HR"])

    if user_type == "HR":
        if check_password():
            # Import here to avoid circular dependencies or unnecessary loads
            from views.hr_dashboard import show_hr_dashboard
            show_hr_dashboard()
            
            if st.sidebar.button("Logout"):
                st.session_state["password_correct"] = False
                st.rerun()
                
    else:
        from views.candidate_dashboard import show_candidate_dashboard
        show_candidate_dashboard()

if __name__ == "__main__":
    main()
