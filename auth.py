"""
Authentication module for the Health Prediction System
"""

import streamlit as st
from database import SessionLocal, create_user, authenticate_user, get_user_by_username, get_user_by_email, init_database
import re

def init_session_state():
    """Initialize session state variables"""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'show_register' not in st.session_state:
        st.session_state.show_register = False

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"
    return True, "Password is valid"

def show_login_form():
    """Display login form"""
    st.subheader("🔑 Login to Your Account")
    
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_button = st.form_submit_button("Login")
        
        if login_button:
            if username and password:
                db = SessionLocal()
                try:
                    user = authenticate_user(db, username, password)
                    if user:
                        st.session_state.logged_in = True
                        st.session_state.user = {
                            'id': user.id,
                            'username': user.username,
                            'email': user.email,
                            'full_name': user.full_name
                        }
                        st.success(f"Welcome back, {user.full_name}!")
                        st.rerun()
                    else:
                        st.error("Invalid username or password")
                finally:
                    db.close()
            else:
                st.error("Please fill in all fields")
    
    st.markdown("---")
    if st.button("Don't have an account? Register here"):
        st.session_state.show_register = True
        st.rerun()

def show_register_form():
    """Display registration form"""
    st.subheader("📝 Create New Account")
    
    with st.form("register_form"):
        full_name = st.text_input("Full Name")
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        register_button = st.form_submit_button("Register")
        
        if register_button:
            if all([full_name, username, email, password, confirm_password]):
                # Validate input
                if not validate_email(email):
                    st.error("Please enter a valid email address")
                    return
                
                password_valid, password_msg = validate_password(password)
                if not password_valid:
                    st.error(password_msg)
                    return
                
                if password != confirm_password:
                    st.error("Passwords do not match")
                    return
                
                # Check if user already exists
                db = SessionLocal()
                try:
                    existing_user = get_user_by_username(db, username)
                    if existing_user:
                        st.error("Username already exists")
                        return
                    
                    existing_email = get_user_by_email(db, email)
                    if existing_email:
                        st.error("Email already registered")
                        return
                    
                    # Create new user
                    new_user = create_user(db, username, email, password, full_name)
                    st.success("Account created successfully! Please login.")
                    st.session_state.show_register = False
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error creating account: {str(e)}")
                finally:
                    db.close()
            else:
                st.error("Please fill in all fields")
    
    st.markdown("---")
    if st.button("Already have an account? Login here"):
        st.session_state.show_register = False
        st.rerun()

def show_auth_page():
    """Display authentication page"""
    init_session_state()
    
    st.title("🏥 Smart Health Prediction System")
    st.markdown("*AI-powered disease prediction with personalized health tracking*")
    
    # Medical disclaimer
    st.error("""
    ⚠️ **IMPORTANT MEDICAL DISCLAIMER**
    
    This tool is for informational purposes only and is NOT a substitute for professional medical advice, diagnosis, or treatment.
    Always consult with a healthcare professional for accurate diagnosis and treatment.
    """)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.session_state.show_register:
            show_register_form()
        else:
            show_login_form()

def logout():
    """Logout user"""
    st.session_state.logged_in = False
    st.session_state.user = None
    st.session_state.show_register = False
    st.rerun()

def require_auth(func):
    """Decorator to require authentication"""
    def wrapper(*args, **kwargs):
        init_session_state()
        if not st.session_state.logged_in:
            show_auth_page()
            return
        return func(*args, **kwargs)
    return wrapper