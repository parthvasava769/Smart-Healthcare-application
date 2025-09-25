"""
Optimized Streamlit Health Prediction System
Fast-loading version with efficient database and model initialization
"""

import streamlit as st
import pandas as pd
import numpy as np
import json
import os

# Configure page first, before any other Streamlit calls
st.set_page_config(
    page_title="Smart Health Prediction System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import modules after page config
from model_trainer import HealthPredictionModel, train_and_save_model
from disease_data import SYMPTOMS, SYMPTOM_DISPLAY_NAMES, SYMPTOM_RELATIONSHIPS, MEDICINE_PRESCRIPTIONS
from translations import get_translation, get_symptom_translation
from utils import (
    format_symptom_name, display_medical_disclaimer, display_prediction_results,
    validate_symptoms, display_app_info, display_quick_actions
)
from auth import show_auth_page, logout, init_session_state
from health_tracking import show_health_measurements, get_latest_health_data
from prediction_history import show_prediction_history, save_prediction_history

# Initialize session state immediately
init_session_state()
if 'language' not in st.session_state:
    st.session_state.language = 'en'

@st.cache_resource
def initialize_database():
    """Initialize database tables - cached and only called when needed"""
    try:
        from database import init_database
        init_database()
        return True
    except Exception as e:
        st.error(f"Database connection issue: {str(e)}")
        st.info("Please ensure your DATABASE_URL is correctly configured.")
        return False

@st.cache_resource
def load_model():
    """Load the trained machine learning model - cached for performance"""
    try:
        model = train_and_save_model()
        return model
    except Exception as e:
        st.error(f"Model loading failed: {str(e)}")
        return None

def show_prediction_tab():
    """Show the disease prediction interface"""
    
    # Header
    st.title(get_translation('app_title', st.session_state.language))
    st.markdown(get_translation('app_subtitle', st.session_state.language))
    
    # Medical disclaimer (prominent placement)
    display_medical_disclaimer(st.session_state.language)
    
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
        
        # Show related symptoms when symptoms are selected
        if selected_symptoms:
            st.subheader("💡 Related Symptoms You Might Also Have")
            related_symptoms = set()
            for symptom in selected_symptoms:
                if symptom in SYMPTOM_RELATIONSHIPS:
                    related_symptoms.update(SYMPTOM_RELATIONSHIPS[symptom])
            
            # Remove already selected symptoms
            related_symptoms = related_symptoms - set(selected_symptoms)
            
            if related_symptoms:
                # Convert to display names
                related_display = [SYMPTOM_DISPLAY_NAMES.get(symptom, symptom.replace('_', ' ').title()) for symptom in related_symptoms]
                related_display = sorted(related_display)[:8]  # Show max 8 related symptoms
                
                st.info(f"Based on your selected symptoms, you might also experience: **{', '.join(related_display)}**")
                st.caption("💡 Consider if you have any of these symptoms and add them to your selection for a more accurate prediction.")
            else:
                st.info("No additional related symptoms found for your current selection.")
        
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
                    if model:
                        predictions = model.predict(selected_symptoms)
                        
                        # Save to history
                        save_prediction_history(
                            st.session_state.user['id'],
                            selected_display_symptoms,
                            [(disease, float(confidence)) for disease, confidence in predictions[:5]]
                        )
                        
                        # Display results
                        display_prediction_results(predictions, selected_symptoms, st.session_state.language)
                        
                        # Show comprehensive health measurements alongside prediction conclusion
                        st.divider()
                        st.subheader("📊 Complete Health Assessment")
                        st.write("**Your current health measurements considered with the prediction:**")
                        
                        try:
                            latest_health = get_latest_health_data(st.session_state.user['id'])
                            if latest_health:
                                # Create columns for comprehensive health display
                                health_col1, health_col2, health_col3 = st.columns(3)
                                
                                with health_col1:
                                    st.markdown("**Physical Measurements**")
                                    if latest_health.weight_kg:
                                        st.write(f"• Weight: {latest_health.weight_kg} kg")
                                    if latest_health.height_cm:
                                        st.write(f"• Height: {latest_health.height_cm} cm")
                                    if latest_health.weight_kg and latest_health.height_cm:
                                        height_m = latest_health.height_cm / 100
                                        bmi = latest_health.weight_kg / (height_m ** 2)
                                        bmi_status = "Normal" if 18.5 <= bmi < 25 else ("Underweight" if bmi < 18.5 else ("Overweight" if bmi < 30 else "Obese"))
                                        st.write(f"• BMI: {bmi:.1f} ({bmi_status})")
                                    if latest_health.blood_group:
                                        st.write(f"• Blood Group: {latest_health.blood_group}")
                                
                                with health_col2:
                                    st.markdown("**Vital Signs**")
                                    if latest_health.blood_pressure_systolic and latest_health.blood_pressure_diastolic:
                                        bp_status = "Normal" if latest_health.blood_pressure_systolic < 120 and latest_health.blood_pressure_diastolic < 80 else ("Elevated" if latest_health.blood_pressure_systolic < 140 else "High")
                                        st.write(f"• Blood Pressure: {latest_health.blood_pressure_systolic}/{latest_health.blood_pressure_diastolic} mmHg ({bp_status})")
                                    if latest_health.blood_sugar_mg_dl:
                                        sugar_status = "Normal" if latest_health.blood_sugar_mg_dl < 100 else ("Pre-diabetic" if latest_health.blood_sugar_mg_dl < 126 else "Diabetic range")
                                        st.write(f"• Blood Sugar: {latest_health.blood_sugar_mg_dl} mg/dL ({sugar_status})")
                                
                                with health_col3:
                                    st.markdown("**Health Notes**")
                                    if latest_health.complications:
                                        st.write(f"• Complications: {latest_health.complications}")
                                    st.write(f"• Last Updated: {latest_health.measurement_date.strftime('%Y-%m-%d')}")
                                
                                # Conclusion with health context
                                st.markdown("---")
                                st.subheader("🎯 Prediction Conclusion with Health Context")
                                if predictions:
                                    top_prediction = predictions[0]
                                    conclusion_text = f"**Most likely condition:** {top_prediction[0]} (Confidence: {top_prediction[1]*100:.1f}%)"
                                    st.markdown(conclusion_text)
                                    
                                    # Add health context to conclusion
                                    health_factors = []
                                    if latest_health.weight_kg and latest_health.height_cm:
                                        height_m = latest_health.height_cm / 100
                                        bmi = latest_health.weight_kg / (height_m ** 2)
                                        if bmi >= 30:
                                            health_factors.append("elevated BMI may contribute to health risks")
                                        elif bmi < 18.5:
                                            health_factors.append("low BMI may indicate nutritional concerns")
                                    
                                    if latest_health.blood_pressure_systolic and latest_health.blood_pressure_systolic >= 140:
                                        health_factors.append("high blood pressure needs medical attention")
                                    
                                    if latest_health.blood_sugar_mg_dl and latest_health.blood_sugar_mg_dl >= 126:
                                        health_factors.append("elevated blood sugar requires monitoring")
                                    
                                    if health_factors:
                                        st.info("⚠️ Health considerations: " + ", ".join(health_factors) + ".")
                                
                            else:
                                st.info("💡 Add your health measurements in the Health Measurements tab for a more comprehensive health assessment alongside disease predictions!")
                                
                        except Exception as e:
                            st.info("Health data is being loaded. Please add your measurements for better context!")
                        
                        # Confidence level warnings
                        if predictions:
                            top_confidence = predictions[0][1]
                            if top_confidence > 0.7:
                                st.warning(get_translation('high_confidence', st.session_state.language))
                            elif top_confidence > 0.4:
                                st.info(get_translation('moderate_confidence', st.session_state.language))
                            else:
                                st.success(get_translation('low_confidence', st.session_state.language))
                        
                        # Medicine recommendations for selected symptoms
                        st.divider()
                        st.subheader("💊 Medicine Recommendations for Your Symptoms")
                        st.info("⚠️ This is for informational purposes only. Always consult a healthcare professional before taking any medication.")
                        
                        # Show medicine recommendations for each symptom
                        recommended_medicines = {}
                        prescription_warnings = []
                        emergency_symptoms_found = []
                        
                        for symptom in selected_symptoms:
                            if symptom in MEDICINE_PRESCRIPTIONS:
                                med_info = MEDICINE_PRESCRIPTIONS[symptom]
                                symptom_display = SYMPTOM_DISPLAY_NAMES.get(symptom, symptom.replace('_', ' ').title())
                                
                                if med_info['prescription_required']:
                                    prescription_warnings.append(f"**{symptom_display}**: {med_info['warning']}")
                                    if any(word in med_info['warning'].lower() for word in ['emergency', '🚨']):
                                        emergency_symptoms_found.append(symptom_display)
                                else:
                                    recommended_medicines[symptom_display] = med_info
                        
                        # Show emergency warnings first
                        if emergency_symptoms_found:
                            st.error(f"🚨 **EMERGENCY SYMPTOMS DETECTED**: {', '.join(emergency_symptoms_found)}")
                            st.error("Please seek immediate medical attention or call emergency services!")
                        
                        # Show prescription warnings
                        if prescription_warnings:
                            st.warning("⚠️ **PRESCRIPTION REQUIRED SYMPTOMS**")
                            for warning in prescription_warnings:
                                st.warning(warning)
                        
                        # Show OTC medicine recommendations
                        if recommended_medicines:
                            st.success("🟢 **Over-the-Counter Treatment Options**")
                            
                            for symptom_name, med_info in recommended_medicines.items():
                                with st.expander(f"💊 Treatment for {symptom_name}"):
                                    col1, col2 = st.columns(2)
                                    
                                    with col1:
                                        if med_info['otc_medicines']:
                                            st.markdown("**💊 Medicines (Over-the-Counter):**")
                                            for medicine in med_info['otc_medicines']:
                                                st.write(f"• {medicine}")
                                    
                                    with col2:
                                        if med_info['home_remedies']:
                                            st.markdown("**🏠 Home Remedies:**")
                                            for remedy in med_info['home_remedies']:
                                                st.write(f"• {remedy}")
                                    
                                    if med_info['warning']:
                                        st.info(f"⚠️ **Important:** {med_info['warning']}")
                        
                        # Emergency symptoms warning
                        emergency_symptoms = [
                            'severe_headache', 'chest_pain', 'difficulty_breathing', 
                            'shortness_of_breath', 'high_fever'
                        ]
                        
                        if any(symptom in selected_symptoms for symptom in emergency_symptoms):
                            st.error(get_translation('emergency_warning', st.session_state.language))
                    else:
                        st.error("Unable to load prediction model. Please try again later.")
                    
                except Exception as e:
                    st.error(f"Error during prediction: {str(e)}")
    
    with col2:
        st.header("🏥 Health Context")
        
        # Show user's latest health measurements for context
        try:
            latest_health = get_latest_health_data(st.session_state.user['id'])
            if latest_health:
                st.subheader("Recent Health Data")
                
                # Basic measurements
                col2_1, col2_2 = st.columns(2)
                with col2_1:
                    if latest_health.weight_kg:
                        st.metric("Weight", f"{latest_health.weight_kg} kg")
                    if latest_health.blood_group:
                        st.metric("Blood Group", latest_health.blood_group)
                
                with col2_2:
                    if latest_health.height_cm:
                        st.metric("Height", f"{latest_health.height_cm} cm")
                    if latest_health.weight_kg and latest_health.height_cm:
                        height_m = latest_health.height_cm / 100
                        bmi = latest_health.weight_kg / (height_m ** 2)
                        st.metric("BMI", f"{bmi:.1f}")
                
                # Vital signs
                if hasattr(latest_health, 'blood_pressure_systolic') and latest_health.blood_pressure_systolic:
                    st.metric("Blood Pressure", f"{latest_health.blood_pressure_systolic}/{latest_health.blood_pressure_diastolic} mmHg")
                
                if hasattr(latest_health, 'blood_sugar_mg_dl') and latest_health.blood_sugar_mg_dl:
                    st.metric("Blood Sugar", f"{latest_health.blood_sugar_mg_dl} mg/dL")
                
                # Complications if any
                if latest_health.complications:
                    st.text_area("Recent Complications", value=latest_health.complications[:200] + ("..." if len(latest_health.complications) > 200 else ""), disabled=True, height=80)
                
                st.caption(f"Last updated: {latest_health.measurement_date.strftime('%Y-%m-%d')}")
            else:
                st.info("Add your health measurements for better context!")
        except Exception as e:
            st.info("Health data loading... Add measurements in the Health tab!")
        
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
        try:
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
        except Exception as e:
            st.info("Health data not yet available.")

def main():
    """Main application function - only called after authentication"""
    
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

def app_main():
    """Main app entry point with optimized loading"""
    
    # Check if user is authenticated first (fastest check)
    if not st.session_state.logged_in:
        show_auth_page()
        return
    
    # Only initialize database if user is logged in and needs it
    if not initialize_database():
        st.error("Database connection failed. Please check your configuration.")
        return
    
    # Run main app
    main()

if __name__ == "__main__":
    app_main()