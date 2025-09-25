"""
Streamlit Health Prediction System
A web application that predicts potential diseases based on user-selected symptoms.
"""

import streamlit as st
import pandas as pd
import numpy as np
import json
from model_trainer import HealthPredictionModel, train_and_save_model
from disease_data import SYMPTOMS, SYMPTOM_DISPLAY_NAMES
from translations import get_translation, get_symptom_translation
from utils import (
    format_symptom_name, display_medical_disclaimer, display_prediction_results,
    validate_symptoms, display_app_info, display_quick_actions
)
from auth import show_auth_page, require_auth, logout, init_session_state
from health_tracking import show_health_measurements, get_latest_health_data
from prediction_history import show_prediction_history, save_prediction_history
from database import init_database

# Initialize session state first
init_session_state()
if 'language' not in st.session_state:
    st.session_state.language = 'en'

# Page configuration - only set if not already set
if 'page_configured' not in st.session_state:
    st.set_page_config(
        page_title="Smart Health Prediction System",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    st.session_state.page_configured = True

# Initialize database only when needed
@st.cache_resource
def initialize_database():
    """Initialize database tables - cached to avoid repeated calls"""
    try:
        init_database()
        return True
    except Exception as e:
        st.error(f"Database initialization failed: {str(e)}")
        return False

@st.cache_resource
def load_model():
    """Load the trained machine learning model."""
    model = train_and_save_model()
    return model

@require_auth
def main():
    """Main application function."""
    
    # Top navigation
    col1, col2, col3 = st.columns([2, 3, 1])
    
    with col1:
        language = st.selectbox(
            get_translation('language_selector', st.session_state.language),
            options=['en', 'hi'],
            format_func=lambda x: 'English' if x == 'en' else 'हिंदी',
            index=0 if st.session_state.language == 'en' else 1,
            key='language_selector'
        )
        
        # Update session state if language changed
        if language != st.session_state.language:
            st.session_state.language = language
            st.rerun()
    
    with col2:
        st.write(f"Welcome, **{st.session_state.user['full_name']}**!")
    
    with col3:
        if st.button("🚪 Logout"):
            logout()
    
    # Navigation tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "🔮 Disease Prediction", 
        "📊 Health Measurements", 
        "📋 Prediction History",
        "👤 Profile"
    ])
    
    with tab1:
        show_prediction_tab()
    
    with tab2:
        show_health_measurements()
    
    with tab3:
        show_prediction_history()
    
    with tab4:
        show_profile_tab()

def show_prediction_tab():
    """Show the disease prediction interface"""
    
    # Header
    st.title(get_translation('app_title', st.session_state.language))
    st.markdown(get_translation('app_subtitle', st.session_state.language))
    
    # Medical disclaimer (prominent placement)
    display_medical_disclaimer(st.session_state.language)
    
    # Sidebar for information
    with st.sidebar:
        st.header(get_translation('about_system', st.session_state.language))
        st.write(get_translation('about_text', st.session_state.language))
        
        display_app_info(st.session_state.language)
        
        st.markdown("---")
        st.write(get_translation('remember', st.session_state.language))
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header(get_translation('symptom_selection', st.session_state.language))
        st.write(get_translation('symptom_instruction', st.session_state.language))
        
        # Create symptom options with translated display names
        symptom_options = {get_symptom_translation(symptom, st.session_state.language): symptom for symptom in SYMPTOMS}
        
        # Multi-select for symptoms
        selected_display_symptoms = st.multiselect(
            get_translation('choose_symptoms', st.session_state.language),
            options=list(symptom_options.keys()),
            help=get_translation('symptom_help', st.session_state.language)
        )
        
        # Convert display names back to internal names
        selected_symptoms = [symptom_options[display_name] for display_name in selected_display_symptoms]
        
        # Validation
        is_valid, error_message = validate_symptoms(selected_symptoms, st.session_state.language)
        
        if error_message:
            st.warning(error_message)
        
        # Prediction button
        predict_button = st.button(
            get_translation('predict_button', st.session_state.language),
            disabled=not is_valid,
            type="primary"
        )
        
        # Show selected symptoms count
        if selected_symptoms:
            st.info(get_translation('selected_count', st.session_state.language).format(len(selected_symptoms)))
        
        # Prediction logic
        if predict_button and selected_symptoms and is_valid:
            with st.spinner(get_translation('analyzing', st.session_state.language)):
                try:
                    # Load model and make predictions
                    model = load_model()
                    predictions = model.predict(selected_symptoms)
                    
                    # Save to history
                    save_prediction_history(
                        st.session_state.user['id'],
                        selected_display_symptoms,
                        [(disease, float(confidence)) for disease, confidence in predictions[:5]]
                    )
                    
                    # Display results
                    display_prediction_results(predictions, selected_symptoms, st.session_state.language)
                    
                    # Confidence level warnings
                    if predictions:
                        top_confidence = predictions[0][1]
                        if top_confidence > 0.7:
                            st.warning(get_translation('high_confidence', st.session_state.language))
                        elif top_confidence > 0.4:
                            st.info(get_translation('moderate_confidence', st.session_state.language))
                        else:
                            st.success(get_translation('low_confidence', st.session_state.language))
                    
                    # Emergency symptoms warning
                    emergency_symptoms = [
                        'severe_headache', 'chest_pain', 'difficulty_breathing', 
                        'shortness_of_breath', 'high_fever'
                    ]
                    
                    if any(symptom in selected_symptoms for symptom in emergency_symptoms):
                        st.error(get_translation('emergency_warning', st.session_state.language))
                    
                except Exception as e:
                    st.error(get_translation('error_occurred', st.session_state.language).format(str(e)))
                    st.write(get_translation('try_again', st.session_state.language))
    
    with col2:
        st.header("🏥 Health Context")
        
        # Show user's latest health measurements for context
        latest_health = get_latest_health_data(st.session_state.user['id'])
        if latest_health:
            st.subheader("Recent Health Data")
            if latest_health.weight_kg and latest_health.height_cm:
                height_m = latest_health.height_cm / 100
                bmi = latest_health.weight_kg / (height_m ** 2)
                st.metric("BMI", f"{bmi:.1f}")
            
            if latest_health.blood_pressure_systolic and latest_health.blood_pressure_diastolic:
                st.metric("Blood Pressure", f"{latest_health.blood_pressure_systolic}/{latest_health.blood_pressure_diastolic}")
            
            if latest_health.blood_sugar_mg_dl:
                st.metric("Blood Sugar", f"{latest_health.blood_sugar_mg_dl} mg/dL")
            
            st.caption(f"Last updated: {latest_health.measurement_date.strftime('%Y-%m-%d')}")
        else:
            st.info("Add your health measurements for better context!")
        
        display_app_info(st.session_state.language)
        display_quick_actions(st.session_state.language)

def show_profile_tab():
    """Show user profile and account information"""
    st.header("👤 User Profile")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Account Information")
        st.write(f"**Full Name:** {st.session_state.user['full_name']}")
        st.write(f"**Username:** {st.session_state.user['username']}")
        st.write(f"**Email:** {st.session_state.user['email']}")
    
    with col2:
        st.subheader("Health Data Summary")
        latest_health = get_latest_health_data(st.session_state.user['id'])
        if latest_health:
            if latest_health.weight_kg:
                st.write(f"**Weight:** {latest_health.weight_kg} kg")
            if latest_health.height_cm:
                st.write(f"**Height:** {latest_health.height_cm} cm")
            if latest_health.weight_kg and latest_health.height_cm:
                height_m = latest_health.height_cm / 100
                bmi = latest_health.weight_kg / (height_m ** 2)
                st.write(f"**BMI:** {bmi:.1f}")
        else:
            st.info("No health data available. Add measurements in the Health Measurements tab.")
    
    # Footer with app information
    st.markdown("---")
    st.subheader("About the System")
    st.write("""
    This Smart Health Prediction System uses machine learning to analyze symptoms and predict potential diseases. 
    It's designed to provide informational insights while emphasizing the importance of professional medical consultation.
    
    **Features:**
    - AI-powered disease prediction
    - Personal health measurements tracking  
    - Prediction history
    - Multi-language support (English/Hindi)
    - Medical safety disclaimers
    """)

def show_footer():
    """Show footer information"""
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write(get_translation('emergency_numbers', st.session_state.language))
        st.write(get_translation('emergency_text', st.session_state.language))
        st.write(get_translation('poison_control', st.session_state.language))
    
    with col2:
        st.write(get_translation('when_seek_help', st.session_state.language))
        for point in get_translation('seek_help_points', st.session_state.language):
            st.write(point)
    
    with col3:
        st.write(get_translation('system_stats', st.session_state.language))
        model = load_model()
        st.write(get_translation('symptoms_analyzed', st.session_state.language).format(len(SYMPTOMS)))
        st.write(get_translation('diseases_covered', st.session_state.language).format(len(set([disease for _, disease in __import__('disease_data').TRAINING_DATA]))))
        st.write(get_translation('ai_powered', st.session_state.language))
    
    # Additional safety reminder
    st.info(get_translation('privacy_notice', st.session_state.language))

def app_main():
    """Main app entry point with authentication check"""
    # Initialize database only when the app actually needs it
    if not initialize_database():
        st.stop()
    
    # Check if user is authenticated
    if not st.session_state.logged_in:
        show_auth_page()
    else:
        main()

if __name__ == "__main__":
    app_main()
